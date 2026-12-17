"""Flip-aligned Teacher consensus and reliability gates for unlabeled voxels."""
from contextlib import contextmanager
import hashlib
import math

import torch
from torch import nn
import torch.nn.functional as F

from diagnostics import boundary_band


VIEWS = ((), (2,), (3,), (4,))


def normalized_entropy(probabilities):
    entropy = -(probabilities * probabilities.clamp_min(1e-6).log()).sum(dim=1) / math.log(2.0)
    return entropy.clamp(0.0, 1.0)


@contextmanager
def _view_rng(device, family, seed, iteration, index):
    digest = hashlib.blake2b(f"edbcp-{family}:{seed}:{iteration}:{index}".encode(), digest_size=8).digest()
    local_seed = int.from_bytes(digest, "little") % (2**63 - 1)
    with torch.random.fork_rng(devices=[device] if device.type == "cuda" else []):
        # Seed only the generators fork_rng saves. torch.manual_seed also seeds other devices.
        torch.random.default_generator.manual_seed(local_seed)
        if device.type == "cuda":
            with torch.cuda.device(device):
                torch.cuda.manual_seed(local_seed)
        yield


@torch.no_grad()
def equivariant_teacher_predict(teacher, x_u_weak, num_views, seed, iteration):
    """Return consensus, hard labels, flip JSD, entropy, and the original-view probabilities."""
    def predict(index):
        dims = VIEWS[index]
        with _view_rng(x_u_weak.device, "eq", seed, iteration, index):
            if dims:
                logits = teacher(x_u_weak.flip(dims), deepsup=False).flip(dims)
            else:
                logits = teacher(x_u_weak, deepsup=False)
            return F.softmax(logits.float(), dim=1)

    return _consensus(teacher, num_views, predict)


@torch.no_grad()
def id_teacher_predict(teacher, x_u_weak, num_views, seed, iteration, contrast_jitter=0.1,
                       offset_jitter=0.05, noise_std=0.03):
    """Keep spatial coordinates fixed across clean and mildly jittered Teacher views."""
    def predict(index):
        with _view_rng(x_u_weak.device, "id", seed, iteration, index):
            image = x_u_weak
            if index:
                draws = torch.rand((3, image.shape[0], 1, 1, 1, 1), device=image.device, dtype=image.dtype)
                scale = 1 + (2 * draws[0] - 1) * contrast_jitter
                shift = (2 * draws[1] - 1) * offset_jitter
                sigma = draws[2] * noise_std
                image = image * scale + shift + torch.randn_like(image) * sigma
            return F.softmax(teacher(image, deepsup=False).float(), dim=1)

    return _consensus(teacher, num_views, predict)


def _consensus(teacher, num_views, predict):
    """Commit only the clean view's BN statistics and average aligned probability deltas."""
    if num_views not in (1, 4):
        raise ValueError("num_views must be 1 or 4")
    teacher.train()
    view0 = predict(0)
    entropy0 = normalized_entropy(view0)
    if num_views == 1:
        return view0, view0.argmax(dim=1), torch.zeros_like(entropy0), entropy0, view0

    bn_state = [(buffer, buffer.clone())
                for module in teacher.modules() if isinstance(module, nn.BatchNorm3d)
                for buffer in (module.running_mean, module.running_var, module.num_batches_tracked)
                if buffer is not None]

    def restore_bn():
        for buffer, saved in bn_state:
            buffer.copy_(saved)

    # Average differences from View 0 to make identical views yield exactly zero JSD.
    prob_delta, entropy_delta = torch.zeros_like(view0), torch.zeros_like(entropy0)
    try:
        for index in range(1, num_views):
            restore_bn()
            probabilities = predict(index)
            prob_delta.add_(probabilities - view0)
            entropy_delta.add_(normalized_entropy(probabilities) - entropy0)
    finally:
        restore_bn()
    consensus = view0 + prob_delta / num_views
    entropy = normalized_entropy(consensus)
    disagreement = (entropy - (entropy0 + entropy_delta / num_views)).clamp_(0.0, 1.0)
    return consensus, consensus.argmax(dim=1), disagreement, entropy, view0


@torch.no_grad()
def compute_debias_weights(p_bar, disagreement, entropy, mode, u_mix_weight, conf_thresh,
                           disagree_gamma, entropy_gamma):
    confident = p_bar.amax(dim=1) >= conf_thresh
    if mode == "dual_gate":
        uncertainty, gamma = disagreement, disagree_gamma
    elif mode == "entropy":
        uncertainty, gamma = entropy, entropy_gamma
    else:
        raise ValueError(f"Unknown debias weighting mode: {mode}")
    reliability = torch.exp(-gamma * uncertainty)
    r_hard = confident.float() * reliability
    r_soft = (~confident).float() * reliability

    high_disagreement = disagreement > 0.05
    pseudo = p_bar.argmax(dim=1)
    foreground = pseudo == 1
    band = boundary_band(pseudo, radius=2)
    foreground_count, band_count = foreground.sum(), band.sum()
    # Empty masks yield 0/0 (NaN) without synchronizing a CUDA scalar to the host.
    stats = dict(r_hard_mean=r_hard.mean(), r_soft_mean=r_soft.mean(),
                 disagreement_mean=disagreement.mean(), entropy_mean=entropy.mean(),
                 zone1_frac=(confident & ~high_disagreement).float().mean(),
                 zone2_frac=high_disagreement.float().mean(),
                 zone3_frac=(~confident & ~high_disagreement).float().mean(),
                 fg_r_hard_mean=(r_hard * foreground).sum() / foreground_count,
                 band_r_hard_mean=(r_hard * band).sum() / band_count,
                 band_r_soft_mean=(r_soft * band).sum() / band_count,
                 band_disagreement_mean=(disagreement * band).sum() / band_count)
    return u_mix_weight * r_hard, u_mix_weight * r_soft, stats
