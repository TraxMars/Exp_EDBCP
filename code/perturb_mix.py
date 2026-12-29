"""Student-only intensity augmentation and bidirectional 3D copy-paste."""
import torch
import torch.nn.functional as F

from diagnostics import boundary_band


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


def box_sum_3d(volume, lengths):
    """Valid cuboid sums by three finite differences of a double-precision integral image."""
    if volume.ndim != 3 or len(lengths) != 3 or any(
            not 0 <= length <= size for size, length in zip(volume.shape, lengths)):
        raise ValueError("Expected three window lengths within the volume bounds")
    integral = F.pad(volume.double(), (1, 0, 1, 0, 1, 0))
    for axis in range(3):
        integral = integral.cumsum(dim=axis)
    for axis, length in enumerate(lengths):
        count = integral.size(axis) - length
        integral = integral.narrow(axis, length, count) - integral.narrow(axis, 0, count)
    return integral.float()


def _box(starts, lengths):
    return tuple(slice(start, start + length) for start, length in zip(starts, lengths, strict=True))


def _sample_box(valid, lengths, generator):
    positions = valid.nonzero()
    choice = torch.randint(len(positions), (), device=generator.device, generator=generator)
    return _box(positions[choice.item()].tolist(), lengths)


def boxes_from_masks(masks):
    """Random BCP uses the same coordinates on the source and destination."""
    boxes = []
    for mask in masks:
        bounds = []
        for axis in range(3):
            occupied = mask.bool().any(dim=tuple(i for i in range(3) if i != axis))
            start = int(occupied.int().argmax())
            bounds.append(slice(start, start + int(occupied.sum())))
        boxes.extend([tuple(bounds)] * 2)
    return tuple(boxes)


def build_guided_bidirectional_mix(x_l, y_l, x_u_weak, y_u_pseudo, u_voxel_weight, disagreement,
                                   mix_ratio, generator):
    """Paste labeled foreground into uncertain U and reliable pseudo-foreground into L."""
    if x_l.ndim != 5 or x_l.shape[:2] != (2, 1) or x_u_weak.shape != x_l.shape:
        raise ValueError("Guided copy-paste requires matching [2, 1, D, H, W] image batches")
    shape = x_l.shape[2:]
    if any(t.shape != (2, *shape) for t in (y_l, y_u_pseudo, u_voxel_weight, disagreement)):
        raise ValueError("Labels, voxel weights and disagreement must match [2, D, H, W]")
    if not 0 <= mix_ratio <= 1 or min(shape) <= 0:
        raise ValueError("Expected positive spatial dimensions and 0 <= mix_ratio <= 1")
    lengths = [round(size * mix_ratio) for size in shape]
    score_l = (y_l[0] == 1).float() + boundary_band(y_l[:1], radius=2)[0].float()
    labeled = box_sum_3d(score_l, lengths)
    uncertain = box_sum_3d(disagreement[0], lengths)
    # Nonnegative scores make every origin eligible when the maximum is zero.
    l_src = _sample_box(labeled >= 0.90 * labeled.max(), lengths, generator)
    u_dst = _sample_box(uncertain >= 0.90 * uncertain.max(), lengths, generator)

    foreground = box_sum_3d(y_u_pseudo[1] == 1, lengths)
    jsd = box_sum_3d(disagreement[1], lengths)
    eligible = foreground >= 0.50 * foreground.max()
    lo, hi = torch.aminmax(jsd[eligible])
    u_src = _sample_box(eligible & (jsd <= lo + 0.10 * (hi - lo) + 1e-12), lengths, generator)
    starts = [torch.randint(size - length + 1, (), generator=generator, device=generator.device)
              for size, length in zip(shape, lengths)]
    l_dst = _box(torch.stack(starts).tolist(), lengths)

    images = torch.stack((x_u_weak[0], x_l[1]))
    labels = torch.stack((y_u_pseudo[0], y_l[1])).long()
    weights = torch.stack((u_voxel_weight[0], torch.ones_like(u_voxel_weight[1]))).float()
    images[0, 0][u_dst] = x_l[0, 0][l_src]
    labels[0][u_dst] = y_l[0][l_src]
    weights[0][u_dst] = 1.0
    images[1, 0][l_dst] = x_u_weak[1, 0][u_src]
    labels[1][l_dst] = y_u_pseudo[1][u_src]
    weights[1][l_dst] = u_voxel_weight[1][u_src]
    return images, labels, weights, (l_src, u_dst, u_src, l_dst)


@torch.no_grad()
def mix_box_stats(y_l, y_u_pseudo, disagreement, boxes):
    """Compute coverage and relative JSD, with NaN for undefined ratios."""
    l_src, u_dst, u_src, _ = boxes
    labeled_fg = y_l[0] == 1
    pseudo_fg = y_u_pseudo[1] == 1
    return dict(guided_l_fg_cov=labeled_fg[l_src].sum() / labeled_fg.sum(),
                guided_u_dst_jsd_ratio=disagreement[0][u_dst].mean() / disagreement[0].mean(),
                guided_u_src_fg_cov=pseudo_fg[u_src].sum() / pseudo_fg.sum(),
                guided_u_src_jsd_ratio=disagreement[1][u_src].mean() / disagreement[1].mean())


def mix_soft_targets(y_l, p_u_bar, masks):
    """Keep exact labels on labeled regions and detached consensus elsewhere."""
    use_labeled = _labeled_regions(masks)
    y_l_onehot = F.one_hot(y_l.long(), num_classes=p_u_bar.shape[1]).movedim(-1, 1).float()
    return torch.where(use_labeled[:, None], y_l_onehot, p_u_bar.detach().float())
