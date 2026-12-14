"""Student-only intensity augmentation and bidirectional 3D copy-paste."""
import torch


DEFAULT_MIX_RATIO = 0.6666667


def strong_intensity_augment(images, generator):
    """Apply per-image contrast, offset, and optional Gaussian noise to z-scored images."""
    draws = torch.rand((4, images.shape[0], 1, 1, 1, 1), generator=generator, device=images.device)
    contrast, offset, noise_gate, noise_std = draws.to(images.dtype).unbind(0)
    noise = torch.randn(images.shape, dtype=images.dtype, device=images.device, generator=generator)
    noise.mul_(0.1 * noise_std * (noise_gate < 0.5))
    return images * (0.7 + 0.6 * contrast) + (0.4 * offset - 0.2) + noise


def random_bcp_mask(shape, mix_ratio, generator, device):
    """Sample the start coordinates of one cuboid independently and uniformly."""
    if len(shape) != 3 or min(shape) <= 0 or not 0 <= mix_ratio <= 1:
        raise ValueError("Expected a positive (D, H, W) shape and 0 <= mix_ratio <= 1")
    lengths = [round(size * mix_ratio) for size in shape]
    starts = torch.stack([
        torch.randint(size - length + 1, (), generator=generator, device=generator.device)
        for size, length in zip(shape, lengths, strict=True)
    ]).tolist()
    box = tuple(slice(start, start + length) for start, length in zip(starts, lengths, strict=True))
    mask = torch.zeros(shape, dtype=torch.float32, device=device)
    mask[box] = 1.0
    return mask


def _labeled_regions(masks):
    inside = masks.bool()
    return torch.stack((inside[0], ~inside[1]))


def build_bidirectional_mix(x_l, y_l, x_u_weak, y_u_pseudo, u_voxel_weight, mix_ratio, generator):
    """Return mixed images, labels, source weights, and two inside-box masks."""
    if x_l.ndim != 5 or x_l.shape[:2] != (2, 1) or x_u_weak.shape != x_l.shape:
        raise ValueError("Bidirectional copy-paste requires matching [2, 1, D, H, W] image batches")
    target_shape = (2, *x_l.shape[2:])
    if any(tensor.shape != target_shape for tensor in (y_l, y_u_pseudo, u_voxel_weight)):
        raise ValueError("Labels, pseudo-labels and voxel weights must have shape [2, D, H, W]")
    masks = torch.stack([
        random_bcp_mask(x_l.shape[2:], mix_ratio, generator, x_l.device)
        for _ in range(2)
    ])
    use_labeled = _labeled_regions(masks)
    x_mix = torch.where(use_labeled[:, None], x_l, x_u_weak)
    y_mix = torch.where(use_labeled, y_l, y_u_pseudo).long()
    w_mix = torch.where(use_labeled, 1.0, u_voxel_weight.float())
    return x_mix, y_mix, w_mix, masks


def apply_mix_soft_targets(p_u_bar, w_u_soft, masks):
    """Carry U probabilities and weights through the same two copy-paste directions."""
    use_labeled = _labeled_regions(masks)
    weights = w_u_soft.detach().float().masked_fill(use_labeled, 0.0)
    probabilities = p_u_bar.detach().float().masked_fill(use_labeled[:, None], 0.5)
    return probabilities, weights
