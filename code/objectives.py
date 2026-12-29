"""Deep-supervised CE + Dice for the labeled GT and for the EMA Teacher's pseudo-labels."""
import torch
import torch.nn.functional as F


def deep_ce_dice(outputs, targets):
    """Mean over scales of CE and foreground Dice; targets holds one label map per scale."""
    ce_terms, dice_terms = [], []
    for output, target in zip(outputs, targets, strict=True):
        ce_terms.append(F.cross_entropy(output, target))
        foreground = output.softmax(dim=1)[:, 1]
        intersection = 2 * (foreground * target).sum() + 1e-8
        denominator = foreground.sum() + target.sum() + 1e-8
        dice_terms.append(1 - intersection / denominator)
    ce, dice = torch.stack(ce_terms).mean(), torch.stack(dice_terms).mean()
    return (ce + dice) / 2, ce, dice


def weighted_deep_ce_dice(outputs, full_targets, full_weights):
    """Mean CE and foreground Dice over the deep supervision heads, with voxel weights."""
    weights = full_weights[:, None].float().clamp_min(0)
    # An area-pooled cell can have positive weight even if its nearest label is masked.
    # Replace masked labels before resizing so their values cannot affect any head.
    targets = full_targets[:, None].masked_fill(weights == 0, 0).float()
    ce_terms, dice_terms = [], []
    for output in outputs:
        size = output.shape[2:]
        target = F.interpolate(targets, size=size, mode="nearest")[:, 0].long()
        weight = F.interpolate(weights, size=size, mode="area")[:, 0]
        ce_voxels = F.cross_entropy(output, target, reduction="none")
        ce_terms.append((weight * ce_voxels).sum() / (weight.sum() + 1e-8))
        foreground = output.softmax(dim=1)[:, 1]
        weighted_foreground = weight * foreground
        intersection = 2 * (weighted_foreground * target).sum() + 1e-8
        denominator = weighted_foreground.sum() + (weight * target).sum() + 1e-8
        dice_terms.append(1 - intersection / denominator)
    ce, dice = torch.stack(ce_terms).mean(), torch.stack(dice_terms).mean()
    return (ce + dice) / 2, ce, dice


def weighted_deep_ce_kl_dice(outputs, full_targets, full_hard_weights, full_soft_targets=None,
                             full_soft_weights=None):
    """Pool the weighted targets for each head and share a denominator across CE and KL."""
    if full_soft_targets is None or full_soft_weights is None:
        loss, ce, dice = weighted_deep_ce_dice(outputs, full_targets, full_hard_weights)
        return loss, ce, dice, ce.detach(), torch.zeros_like(ce)

    num_classes = outputs[0].shape[1]
    hard_weights = full_hard_weights[:, None].float().clamp_min(0)
    soft_weights = full_soft_weights[:, None].float().clamp_min(0)
    weighted_hard_targets = F.one_hot(full_targets.long(), num_classes=num_classes).movedim(-1, 1).float()
    weighted_hard_targets = weighted_hard_targets * hard_weights
    weighted_soft_targets = full_soft_targets.detach().float() * soft_weights
    ce_kl_terms, dice_terms, hard_ce_terms, soft_kl_terms = [], [], [], []
    for output in outputs:
        size = output.shape[2:]
        hard_class_w = F.interpolate(weighted_hard_targets, size=size, mode="area")
        hard = hard_class_w.sum(dim=1)
        soft = F.interpolate(soft_weights, size=size, mode="area")[:, 0]
        soft_num = F.interpolate(weighted_soft_targets, size=size, mode="area")
        p_ref = torch.where(soft[:, None] > 0, soft_num / soft[:, None].clamp_min(1e-12),
                            torch.full_like(soft_num, 1.0 / num_classes))
        p_ref = p_ref.clamp_min(1e-6)
        p_ref = p_ref / p_ref.sum(dim=1, keepdim=True)

        log_p_student = F.log_softmax(output.float(), dim=1)
        ce_voxels = -(hard_class_w * log_p_student).sum(dim=1)
        kl_voxels = soft * (p_ref * (p_ref.log() - log_p_student)).sum(dim=1)
        denominator = hard.sum() + soft.sum() + 1e-8
        ce_kl_terms.append((ce_voxels + kl_voxels).sum() / denominator)
        hard_ce_terms.append(ce_voxels.detach().sum() / denominator.detach())
        soft_kl_terms.append((kl_voxels.detach().sum() / denominator.detach()).clamp_min(0.0))

        p_fg = log_p_student[:, 1].exp()
        w_fg = hard_class_w[:, 1]
        intersection = 2.0 * (w_fg * p_fg).sum() + 1e-8
        dice_denominator = (hard * p_fg).sum() + w_fg.sum() + 1e-8
        dice_terms.append(1.0 - intersection / dice_denominator)
    ce_kl, dice = torch.stack(ce_kl_terms).mean(), torch.stack(dice_terms).mean()
    return (ce_kl + dice) / 2, ce_kl, dice, torch.stack(hard_ce_terms).mean(), torch.stack(soft_kl_terms).mean()


def supervised_loss(outputs, labels):
    return deep_ce_dice(outputs, [
        F.interpolate(labels[:, None].float(), size=output.shape[2:], mode="nearest")[:, 0].long()
        for output in outputs])


def pseudo_label_consistency(student_outputs, teacher_outputs):
    """DuCiSC's pseudo-label loss without its dynamic-threshold mask: each scale's own Teacher argmax."""
    return deep_ce_dice(student_outputs, [teacher.detach().argmax(dim=1) for teacher in teacher_outputs])


@torch.no_grad()
def update_ema(student, teacher, decay, global_step):
    decay = min(1 - 1 / (global_step + 1), decay)
    for teacher_parameter, student_parameter in zip(teacher.parameters(), student.parameters()):
        teacher_parameter.mul_(decay).add_(student_parameter, alpha=1 - decay)
    # Teacher BN buffers follow its own train-mode forward (DuCiSC policy); only parameters use EMA.


def weighted_deep_soft_ce_dice(outputs, full_soft_targets, full_weights):
    """Pool weighted probability mass before computing soft CE and squared Dice."""
    weights = full_weights[:, None].float().clamp_min(0)
    weighted_targets = full_soft_targets.detach().float() * weights
    ce_terms, dice_terms = [], []
    for output in outputs:
        size = output.shape[2:]
        weighted_p = F.interpolate(weighted_targets, size=size, mode="area")
        weight = F.interpolate(weights, size=size, mode="area")[:, 0]
        log_p = F.log_softmax(output.float(), dim=1)
        ce_voxels = -(weighted_p * log_p).sum(dim=1)
        ce_terms.append(ce_voxels.sum() / (weight.sum() + 1e-8))
        p_fg = log_p[:, 1].exp()
        t_fg = torch.where(weight > 0, weighted_p[:, 1] / weight.clamp_min(1e-12), torch.zeros_like(weight))
        intersection = 2.0 * (weight * t_fg * p_fg).sum() + 1e-8
        denominator = (weight * (p_fg.square() + t_fg.square())).sum() + 1e-8
        dice_terms.append(1.0 - intersection / denominator)
    ce, dice = torch.stack(ce_terms).mean(), torch.stack(dice_terms).mean()
    return (ce + dice) / 2, ce, dice
