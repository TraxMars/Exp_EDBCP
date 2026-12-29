"""Mean Teacher with four-scale deep supervision and optional Student-only perturbations.

After warmup, the unlabeled objective uses Teacher pseudo-labels with weak Student inputs,
strong Student inputs, or strongly augmented bidirectional copy-paste.

The GPU is chosen by the caller through CUDA_VISIBLE_DEVICES (scripts/launch.py sets it).
"""
import argparse
from contextlib import nullcontext
import copy
import csv
import json
import logging
import math
from pathlib import Path
import random
import subprocess
import sys
import time

import numpy as np
import torch
from torch.utils.data import DataLoader

from data import SPECS, VolumeDataset, TwoStreamBatchSampler
from diagnostics import boundary_band, boundary_diagnostics, gradient_diagnostics, labeled_band_ce, masked_mean
from equivariant import compute_debias_weights, equivariant_teacher_predict, id_teacher_predict
from evaluate import ducisc_line, evaluate
from networks import VNetDS
from objectives import (pseudo_label_consistency, supervised_loss, update_ema, weighted_deep_ce_dice,
                        weighted_deep_ce_kl_dice, weighted_deep_soft_ce_dice)
from perturb_mix import (DEFAULT_MIX_RATIO, mix_soft_targets, apply_mix_soft_targets, boxes_from_masks, build_bidirectional_mix,
                         build_guided_bidirectional_mix, mix_box_stats, strong_intensity_augment)


PROJECT = Path(__file__).resolve().parents[1]
DEBIAS_MODES = {"strong_bcp_eq": "dual_gate", "strong_bcp_ent": "entropy"}
ID_MODES = ("strong_bcp_id4", "strong_edbcp_id4", "strong_bcp_id4_soft", "strong_bcp_id4_dual")
ID_DEFAULTS = dict(id_views=4, id_contrast=0.1, id_offset=0.05, id_noise=0.03)
ID_FIELDS = ("iteration", "disagreement_mean", "entropy_mean", "band_disagreement_mean", "view0_err_gt_band",
             "guided_l_fg_cov", "guided_u_dst_jsd_ratio", "guided_u_src_fg_cov", "guided_u_src_jsd_ratio")
BCP_MODES = ("strong_bcp", *DEBIAS_MODES, *ID_MODES)
DEBIAS_DEFAULTS = dict(eq_views=4, conf_thresh=0.85, disagree_gamma=10.0, entropy_gamma=2.0)
BASE_DEBIAS_FIELDS = ("iteration", "hard_ce", "soft_kl", "r_hard_mean", "r_soft_mean", "disagreement_mean",
                      "entropy_mean", "zone1_frac", "zone2_frac", "zone3_frac", "view0_err_gt_band")
DEBIAS_FIELDS = (*BASE_DEBIAS_FIELDS, "fg_r_hard_mean", "band_r_hard_mean", "band_r_soft_mean",
                 "band_disagreement_mean")


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=list(SPECS), required=True)
    parser.add_argument("--data_root", type=Path, default=PROJECT.parent / "Dataset")
    parser.add_argument("--output_dir", type=Path, required=True)
    parser.add_argument("--labelnum", type=int)
    parser.add_argument("--device", choices=["cuda", "cpu"], default="cuda")
    parser.add_argument("--train_mode", choices=("baseline", "strong_only", *BCP_MODES), default="baseline")
    parser.add_argument("--mix_ratio", type=float, default=DEFAULT_MIX_RATIO)
    parser.add_argument("--u_mix_weight", type=float, default=0.5)
    parser.add_argument("--eq_views", type=int, choices=(1, 4))
    parser.add_argument("--id_views", type=int, choices=(1, 4), default=ID_DEFAULTS["id_views"])
    for name in ("id_contrast", "id_offset", "id_noise"):
        parser.add_argument(f"--{name}", type=float, default=ID_DEFAULTS[name])
    for name in ("conf_thresh", "disagree_gamma", "entropy_gamma"):
        parser.add_argument(f"--{name}", type=float, default=DEBIAS_DEFAULTS[name])
    for name, default in (("seed", 42), ("batch_size", 4), ("labeled_bs", 2), ("max_iterations", 15000),
                          ("warmup_iterations", 2000), ("base_lr", 0.01), ("ema_decay", 0.99),
                          ("consistency", 0.3), ("num_workers", 2), ("cpu_threads", 4), ("log_interval", 10),
                          ("val_interval", 200), ("val_start", 800), ("checkpoint_interval", 1000)):
        parser.add_argument(f"--{name}", type=type(default), default=default)
    # Logging-only diagnostics (diagnostics.csv) every N iterations; 0 disables them.
    parser.add_argument("--diag_interval", type=int, default=50)
    # Keep the training volumes in memory (sampling and augmentation are unchanged).
    parser.add_argument("--cache_volumes", action=argparse.BooleanOptionalAction, default=True)
    # Resuming restores the configuration stored in the checkpoint; other arguments are ignored.
    parser.add_argument("--resume", type=Path)
    parser.add_argument("--patch_size", nargs=3, type=int)
    args = parser.parse_args()
    if not 0 < args.labeled_bs < args.batch_size:
        parser.error("Require 0 < labeled_bs < batch_size")
    if args.train_mode in BCP_MODES:
        if (args.batch_size, args.labeled_bs) != (4, 2):
            parser.error(f"{args.train_mode} requires --batch_size 4 --labeled_bs 2")
        if not 0 <= args.mix_ratio <= 1:
            parser.error("Require 0 <= mix_ratio <= 1")
        if not math.isfinite(args.u_mix_weight) or args.u_mix_weight < 0:
            parser.error("Require a finite, nonnegative u_mix_weight")
    if args.eq_views is None:
        args.eq_views = 1 if args.train_mode == "strong_bcp_ent" else DEBIAS_DEFAULTS["eq_views"]
    if args.train_mode in ID_MODES:
        for name, limit in (("id_contrast", 0.3), ("id_offset", 0.2), ("id_noise", 0.1)):
            if not 0 <= getattr(args, name) < limit:
                parser.error(f"Require 0 <= {name} < {limit} for weaker Teacher perturbations")
    if args.train_mode in DEBIAS_MODES:
        if not 0 <= args.conf_thresh <= 1:
            parser.error("Require 0 <= conf_thresh <= 1")
        if not all(math.isfinite(gamma) and gamma >= 0 for gamma in (args.disagree_gamma, args.entropy_gamma)):
            parser.error("Require finite, nonnegative disagree_gamma and entropy_gamma")
    return args


def git_commit():
    result = subprocess.run(["git", "describe", "--always", "--dirty", "--abbrev=40"],
                            cwd=PROJECT, capture_output=True, text=True)
    return result.stdout.strip() or None


def worker_init(worker_id):
    seed = torch.initial_seed() % 2**32
    random.seed(seed)
    np.random.seed(seed)


def extend_debias_csv(path):
    if not path.is_file():
        return
    temporary = path.with_suffix(".csv.tmp")
    with path.open(newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != list(BASE_DEBIAS_FIELDS):
            return
        with temporary.open("w", newline="") as destination:
            writer = csv.DictWriter(destination, fieldnames=DEBIAS_FIELDS)
            writer.writeheader()
            writer.writerows(reader)
    temporary.replace(path)


def train(args):
    checkpoint = None
    if args.resume:
        checkpoint = torch.load(args.resume, map_location="cpu", weights_only=False)
        restored = dict(train_mode="baseline", mix_ratio=DEFAULT_MIX_RATIO, u_mix_weight=0.5,
                        **DEBIAS_DEFAULTS, **ID_DEFAULTS)
        restored.update(checkpoint["config"]["args"], resume=args.resume)
        args = argparse.Namespace(**restored)
        args.data_root, args.output_dir = Path(args.data_root), Path(args.output_dir)
    debias_mode = DEBIAS_MODES.get(args.train_mode)
    use_id = args.train_mode in ID_MODES
    guided = args.train_mode == "strong_edbcp_id4"
    log_consensus = use_id or debias_mode is not None
    use_bcp = args.train_mode in BCP_MODES
    spec = SPECS[args.dataset]
    args.data_root = args.data_root.resolve()
    root = args.data_root / spec["directory"]
    args.labelnum = args.labelnum if args.labelnum is not None else spec["labels"]
    args.patch_size = list(args.patch_size or spec["patch"])
    dataset = VolumeDataset(root, args.dataset, args.patch_size, cache=args.cache_volumes)
    if not args.labeled_bs <= args.labelnum <= len(dataset) - (args.batch_size - args.labeled_bs):
        raise ValueError("Invalid labeled count for this dataset/batch size")
    sampler = TwoStreamBatchSampler(list(range(args.labelnum)), list(range(args.labelnum, len(dataset))),
                                    args.batch_size, args.labeled_bs)
    torch.set_num_threads(args.cpu_threads)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if args.device == "cuda":
        torch.cuda.manual_seed_all(args.seed)
    aug_rng = None
    if args.train_mode != "baseline":
        aug_rng = torch.Generator(device=args.device).manual_seed(args.seed)

    student = VNetDS(n_channels=1, n_classes=2, has_dropout=True).to(args.device)
    teacher = copy.deepcopy(student).requires_grad_(False)
    optimizer = torch.optim.SGD(student.parameters(), lr=args.base_lr, momentum=0.9, weight_decay=1e-4)
    config = dict(args=dict({key: str(value) if isinstance(value, Path) else value
                             for key, value in vars(args).items()}, resume=None),
                  git_commit=git_commit(), labeled_ids=dataset.ids[:args.labelnum],
                  unlabeled_ids=dataset.ids[args.labelnum:])
    iteration, best_dice = 0, -1.0
    if checkpoint is not None:
        student.load_state_dict(checkpoint["student"])
        teacher.load_state_dict(checkpoint["teacher"])
        optimizer.load_state_dict(checkpoint["optimizer"])
        iteration, best_dice = checkpoint["iteration"], checkpoint["best_dice"]
        if (args.output_dir / "best_metrics.json").is_file():
            # best_model.pth may be newer than the last periodic checkpoint.
            best_dice = max(best_dice, json.loads((args.output_dir / "best_metrics.json").read_text())["dice"])
        random.setstate(checkpoint["python_rng"])
        np.random.set_state(checkpoint["numpy_rng"])
        torch.set_rng_state(checkpoint["torch_rng"])
        if args.device == "cuda" and checkpoint["cuda_rng"] is not None:
            torch.cuda.set_rng_state_all(checkpoint["cuda_rng"])
        if aug_rng is not None:
            aug_rng.set_state(checkpoint["aug_rng"])
    else:
        args.output_dir.mkdir(parents=True, exist_ok=False)
        (args.output_dir / "config.json").write_text(json.dumps(config, indent=2) + "\n")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", force=True,
                        handlers=[logging.FileHandler(args.output_dir / "log.txt"), logging.StreamHandler(sys.stdout)])
    logging.info("config: %s", config)
    loader = DataLoader(dataset, batch_sampler=sampler, num_workers=args.num_workers,
                        pin_memory=args.device == "cuda", worker_init_fn=worker_init)

    def save_checkpoint():
        state = dict(student=student.state_dict(), teacher=teacher.state_dict(),
                     optimizer=optimizer.state_dict(), iteration=iteration, best_dice=best_dice,
                     config=config, python_rng=random.getstate(), numpy_rng=np.random.get_state(),
                     torch_rng=torch.get_rng_state(),
                     cuda_rng=torch.cuda.get_rng_state_all() if args.device == "cuda" else None)
        if aug_rng is not None:
            state["aug_rng"] = aug_rng.get_state()
        temporary = args.output_dir / "last_checkpoint.pth.tmp"
        torch.save(state, temporary)
        temporary.replace(args.output_dir / "last_checkpoint.pth")

    start, data_wait = time.monotonic(), 0.0
    fields = ["iteration", "loss_supervised", "ce", "dice", "loss_pl", "pl_ce", "pl_dice",
              "consistency_weight", "loss_total", "gradient_norm", "lr", "peak_memory_mib", "elapsed_seconds",
              "data_wait_seconds"]
    debias_path = args.output_dir / "debias_metrics.csv"
    if debias_mode and checkpoint is not None:
        extend_debias_csv(debias_path)
    debias_log = debias_path.open("a", newline="", buffering=1) if log_consensus else nullcontext()
    with (args.output_dir / "training_metrics.csv").open("a", newline="", buffering=1) as handle, \
            (args.output_dir / "diagnostics.csv").open("a", newline="", buffering=1) as diagnostics_handle, \
            debias_log as debias_handle:
        metrics, diagnostics = csv.DictWriter(handle, fieldnames=fields), None
        if handle.tell() == 0:
            metrics.writeheader()
        if debias_handle is not None:
            debias_metrics = csv.DictWriter(debias_handle, fieldnames=ID_FIELDS if use_id else DEBIAS_FIELDS)
            if debias_handle.tell() == 0:
                debias_metrics.writeheader()
        while iteration < args.max_iterations:
            student.train()
            teacher.train()
            fetch = time.monotonic()
            for batch in loader:
                data_wait += time.monotonic() - fetch
                images = batch["image"].to(args.device, non_blocking=True)
                # Only labeled GT enters the objective.
                labels = batch["label"][:args.labeled_bs].to(args.device, non_blocking=True)
                x_l, x_u_weak = images[:args.labeled_bs], images[args.labeled_bs:]
                supervised_outputs = student(x_l, deepsup=True)
                if args.train_mode == "baseline":
                    unlabeled_outputs = student(x_u_weak, deepsup=True)
                loss_sup, ce, dice = supervised_loss(supervised_outputs, labels)
                if use_id:
                    p_bar, y_u_pseudo, disagreement, entropy, view0_probs = id_teacher_predict(
                        teacher, x_u_weak, args.id_views, args.seed, iteration,
                        args.id_contrast, args.id_offset, args.id_noise)
                elif debias_mode:
                    p_bar, y_u_pseudo, disagreement, entropy, view0_probs = equivariant_teacher_predict(
                        teacher, x_u_weak, args.eq_views, args.seed, iteration)
                    u_weight, w_soft, debias_stats = compute_debias_weights(
                        p_bar, disagreement, entropy, debias_mode, args.u_mix_weight, args.conf_thresh,
                        args.disagree_gamma, args.entropy_gamma)
                else:
                    with torch.no_grad():
                        teacher_outputs = teacher(x_u_weak, deepsup=True)
                if use_bcp:
                    if not log_consensus:
                        y_u_pseudo = teacher_outputs[-1].detach().argmax(dim=1)
                    if not debias_mode:
                        u_weight = torch.full_like(y_u_pseudo, args.u_mix_weight, dtype=torch.float32)
                    if guided:
                        x_mix, y_mix, w_mix, boxes = build_guided_bidirectional_mix(
                            x_l, labels, x_u_weak, y_u_pseudo, u_weight, disagreement, args.mix_ratio, aug_rng)
                    else:
                        x_mix, y_mix, w_mix, masks = build_bidirectional_mix(
                            x_l, labels, x_u_weak, y_u_pseudo, u_weight, args.mix_ratio, aug_rng)
                    if debias_mode:
                        p_soft_mix, w_soft_mix = apply_mix_soft_targets(p_bar, w_soft, masks)
                    elif args.train_mode == "strong_bcp_id4_soft":
                        p_mix = mix_soft_targets(labels, p_bar, masks)
                    elif args.train_mode == "strong_bcp_id4_dual":
                        x2, y2, w2, _ = build_bidirectional_mix(
                            x_l, labels, x_u_weak, y_u_pseudo, u_weight, args.mix_ratio, aug_rng)
                    mixed_outputs = student(strong_intensity_augment(x_mix, aug_rng), deepsup=True)
                    if debias_mode:
                        loss_pl, pl_ce, pl_dice, hard_ce, soft_kl = weighted_deep_ce_kl_dice(
                            mixed_outputs, y_mix, w_mix, p_soft_mix, w_soft_mix)
                    elif args.train_mode == "strong_bcp_id4_soft":
                        loss_pl, pl_ce, pl_dice = weighted_deep_soft_ce_dice(mixed_outputs, p_mix, w_mix)
                    elif args.train_mode == "strong_bcp_id4_dual":
                        out2 = student(strong_intensity_augment(x2, aug_rng), deepsup=True)
                        first = weighted_deep_ce_dice(mixed_outputs, y_mix, w_mix)
                        second = weighted_deep_ce_dice(out2, y2, w2)
                        loss_pl, pl_ce, pl_dice = ((a + b) / 2 for a, b in zip(first, second, strict=True))
                    else:
                        loss_pl, pl_ce, pl_dice = weighted_deep_ce_dice(mixed_outputs, y_mix, w_mix)
                else:
                    if args.train_mode == "strong_only":
                        unlabeled_outputs = student(strong_intensity_augment(x_u_weak, aug_rng), deepsup=True)
                    loss_pl, pl_ce, pl_dice = pseudo_label_consistency(unlabeled_outputs, teacher_outputs)
                weight = args.consistency if iteration >= args.warmup_iterations else 0.0
                loss = loss_sup
                if weight > 0:
                    loss = loss + weight * loss_pl
                if not torch.isfinite(torch.stack([loss_sup, loss_pl, loss])).all():
                    raise FloatingPointError("Nonfinite supervised/pseudo-label/total loss")
                optimizer.zero_grad(set_to_none=True)
                diagnostic_step = args.diag_interval and (iteration + 1) % args.diag_interval == 0
                view0_err = math.nan
                if diagnostic_step:
                    # The hidden GT of the unlabeled images is read only here, after the objective is built.
                    hidden = batch["label"][args.labeled_bs:].to(args.device)
                    probe = dict(iteration=iteration + 1)
                    if log_consensus:
                        probe.update(boundary_diagnostics(None, p_bar.clamp_min(1e-6).log(), hidden))
                        if (args.id_views if use_id else args.eq_views) == 1:
                            view0_err = probe["teacher_err_gt_band"]
                        else:
                            view0_err = masked_mean(view0_probs.argmax(dim=1) != hidden, boundary_band(hidden))
                    elif use_bcp:
                        probe.update(boundary_diagnostics(None, teacher_outputs[-1], hidden))
                    else:
                        # The oracle loss is differentiated for logging and then discarded.
                        loss_true = supervised_loss(unlabeled_outputs, hidden)[0]
                        probe.update(gradient_diagnostics(
                            loss_sup, args.consistency * loss_pl,
                            dict(b7=student.block_seven.conv[-3].weight, b3=student.block_three.conv[-3].weight),
                            loss_true))
                        del loss_true
                        probe.update(boundary_diagnostics(unlabeled_outputs[-1], teacher_outputs[-1], hidden))
                    if any(parameter.grad is not None for parameter in student.parameters()):
                        raise RuntimeError("Gradient diagnostics wrote parameter gradients")
                    probe.update(labeled_band_ce(supervised_outputs[-1], labels))
                    if not all(isinstance(value, (int, float)) for value in probe.values()):
                        raise RuntimeError("Diagnostics must return plain numbers")
                    if diagnostics is None:
                        diagnostics = csv.DictWriter(diagnostics_handle, fieldnames=list(probe))
                        if diagnostics_handle.tell() == 0:
                            diagnostics.writeheader()
                    diagnostics.writerow(probe)
                loss.backward()
                gradient_norm = torch.nn.utils.clip_grad_norm_(student.parameters(), float("inf"),
                                                               error_if_nonfinite=True)
                optimizer.step()
                update_ema(student, teacher, args.ema_decay, iteration)
                iteration += 1
                log_step = iteration == 1 or iteration % args.log_interval == 0 or iteration == args.max_iterations
                if log_step:
                    peak = torch.cuda.max_memory_allocated() / 2**20 if args.device == "cuda" else 0
                    row = dict(iteration=iteration, loss_supervised=loss_sup.item(), ce=ce.item(), dice=dice.item(),
                               loss_pl=loss_pl.item(), pl_ce=pl_ce.item(), pl_dice=pl_dice.item(),
                               consistency_weight=weight, loss_total=loss.item(),
                               gradient_norm=gradient_norm.item(), lr=optimizer.param_groups[0]["lr"],
                               peak_memory_mib=peak, elapsed_seconds=time.monotonic() - start,
                               data_wait_seconds=data_wait)
                    metrics.writerow(row)
                    logging.info("iteration %d: sup=%.6f pl=%.6f weight=%.3f grad=%.4f memory=%.0fMiB", iteration,
                                 row["loss_supervised"], row["loss_pl"], weight, row["gradient_norm"], peak)
                if use_id and (log_step or diagnostic_step):
                    if not guided:
                        boxes = boxes_from_masks(masks)
                    stats = mix_box_stats(labels, y_u_pseudo, disagreement, boxes)
                    pseudo_band = boundary_band(y_u_pseudo, radius=2)
                    debias_metrics.writerow(dict(
                        iteration=iteration, disagreement_mean=disagreement.mean().item(),
                        entropy_mean=entropy.mean().item(), band_disagreement_mean=masked_mean(disagreement, pseudo_band),
                        view0_err_gt_band=view0_err, **{key: value.item() for key, value in stats.items()}))
                elif debias_mode and (log_step or diagnostic_step):
                    debias_metrics.writerow(dict(
                        iteration=iteration, hard_ce=hard_ce.item(), soft_kl=soft_kl.item(),
                        view0_err_gt_band=view0_err, **{key: value.item() for key, value in debias_stats.items()}))
                if args.val_interval and iteration >= args.val_start and iteration % args.val_interval == 0:
                    result = dict(evaluate(student, root, args.dataset, args.patch_size, args.device,
                                           include_nsd=False), iteration=iteration)
                    with (args.output_dir / "validation_metrics.jsonl").open("a") as validation_log:
                        validation_log.write(json.dumps(result, allow_nan=False) + "\n")
                    logging.info("validation iteration %d: Dice=%.6f", iteration, result["dice"])
                    if result["dice"] > best_dice:
                        best_dice = result["dice"]
                        torch.save(student.state_dict(), args.output_dir / "best_model.pth")
                        (args.output_dir / "best_metrics.json").write_text(json.dumps(result, indent=2) + "\n")
                if iteration == 1 or iteration % args.checkpoint_interval == 0 or iteration == args.max_iterations:
                    save_checkpoint()
                if iteration >= args.max_iterations:
                    break
                fetch = time.monotonic()
    for name, model in (("final_student", student), ("final_teacher", teacher)):
        torch.save(model.state_dict(), args.output_dir / f"{name}.pth")
    for name, model in (("final_student", student), ("final_teacher", teacher)):
        result = evaluate(model, root, args.dataset, args.patch_size, args.device, split="test", nms1=True)
        nms1 = result.pop("nms1")
        (args.output_dir / f"{name}_test_metrics.json").write_text(
            json.dumps(dict(nms0=result, nms1=nms1), indent=2) + "\n")
        logging.info("%s test nms0: %s | nms1: %s", name, ducisc_line(result), ducisc_line(nms1))
    if (args.output_dir / "best_model.pth").is_file():
        student.load_state_dict(torch.load(args.output_dir / "best_model.pth", map_location=args.device,
                                           weights_only=True))
        # Main result without post-processing (DuCiSC's default nms=0); "nms1" adds getLargestCC.
        result = evaluate(student, root, args.dataset, args.patch_size, args.device, split="test", nms1=True)
        (args.output_dir / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n")
        logging.info("test nms0: %s | nms1: %s", ducisc_line(result), ducisc_line(result["nms1"]))
    logging.info("finished at iteration %d, best validation Dice %.6f", iteration, best_dice)


if __name__ == "__main__":
    train(arguments())
