"""Run the six Step 1 acceptance checks on CPU using temporary synthetic LA cases."""
import contextlib
import csv
import hashlib
import io
import json
import logging
import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import traceback
from unittest import mock

import h5py
import numpy as np
import torch


PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "code"))

import train
from data import case_path
from evaluate import METRICS, case_metrics
from objectives import supervised_loss, weighted_deep_ce_dice
from perturb_mix import DEFAULT_MIX_RATIO, build_bidirectional_mix, strong_intensity_augment


MODES = ("strong_only", "strong_bcp")
LOSS_FIELDS = ("loss_supervised", "ce", "dice", "loss_pl", "pl_ce", "pl_dice", "loss_total", "gradient_norm")


def make_la(data_root, size, labeled=4, invert_hidden=False):
    """Write a small dataset in the real LA layout, with one held-out case."""
    root = data_root / "LA"
    rng = np.random.default_rng(617)
    train_ids = [f"train_{index}" for index in range(labeled + 4)]
    for index, case in enumerate([*train_ids, "test_0"]):
        image = rng.normal(size=(size,) * 3).astype(np.float32)
        image = (image - image.mean()) / image.std()
        label = np.zeros_like(image, dtype=np.uint8)
        start = size // 4 + index % 3
        label[start:start + size // 3, size // 4:3 * size // 4, size // 4:3 * size // 4] = 1
        if invert_hidden and labeled <= index < len(train_ids):
            label = 1 - label
        path = case_path(root, "LA", case)
        path.parent.mkdir(parents=True)
        with h5py.File(path, "w") as handle:
            handle["image"], handle["label"] = image, label
    (root / "train.list").write_text("\n".join(train_ids) + "\n")
    (root / "test.list").write_text("test_0\n")


def run_args(data, output, size, steps, warmup=2, labeled=4):
    return ["--dataset", "LA", "--data_root", str(data), "--output_dir", str(output),
            "--device", "cpu", "--cpu_threads", "2", "--num_workers", "0",
            "--labelnum", str(labeled), "--patch_size", *[str(size)] * 3, "--log_interval", "1",
            "--diag_interval", "1", "--warmup_iterations", str(warmup), "--max_iterations", str(steps),
            "--val_start", "2", "--val_interval", "2", "--checkpoint_interval", "2"]


def training(arguments):
    captured = io.StringIO()
    with mock.patch.object(sys, "argv", ["train.py", *arguments]), contextlib.redirect_stdout(captured):
        try:
            train.train(train.arguments())
        finally:
            # Release training logs before deleting temporary directories on NFS.
            root = logging.getLogger()
            for handler in root.handlers[:]:
                if isinstance(handler, logging.FileHandler):
                    root.removeHandler(handler)
                    handler.close()


def rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def read_json(path):
    return json.loads(path.read_text())


def load_checkpoint(path):
    return torch.load(path, map_location="cpu", weights_only=False)


def assert_bits_equal(left, right):
    assert left.dtype == right.dtype and left.shape == right.shape
    left = left.reshape(-1).contiguous().view(torch.uint8)
    right = right.reshape(-1).contiguous().view(torch.uint8)
    assert torch.equal(left, right)


def baseline_regression(work):
    manifest = read_json(PROJECT / "BASE_SOURCE.json")
    baseline = Path(manifest["source"])
    for file, digest in manifest["sha256"].items():
        assert hashlib.sha256((baseline / file).read_bytes()).hexdigest() == digest, file
    network = "code/networks/vnet_ds.py"
    assert hashlib.sha256((PROJECT / network).read_bytes()).hexdigest() == manifest["sha256"][network]
    with mock.patch.object(sys, "argv", ["train.py", "--dataset", "LA", "--output_dir", str(work)]):
        defaults = train.arguments()
    assert defaults.train_mode == "baseline" and defaults.data_root == PROJECT.parent / "Dataset"

    data = work / "data"
    make_la(data, size=16)
    original, candidate = work / "original", work / "candidate"
    for project, output, extra in ((baseline, original, []), (PROJECT, candidate, ["--train_mode", "baseline"])):
        result = subprocess.run(
            [sys.executable, "-B", str(project / "code/train.py"), *run_args(data, output, 16, 5), *extra],
            cwd=PROJECT, capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout + result.stderr

    original_rows, candidate_rows = (rows(path / "training_metrics.csv") for path in (original, candidate))
    assert len(original_rows) == len(candidate_rows) == 5
    assert "aug_rng" not in load_checkpoint(candidate / "last_checkpoint.pth")
    assert (original / "validation_metrics.jsonl").read_bytes() == (candidate / "validation_metrics.jsonl").read_bytes()
    assert read_json(original / "best_metrics.json") == read_json(candidate / "best_metrics.json")
    assert rows(original / "diagnostics.csv") == rows(candidate / "diagnostics.csv")
    return_lines = []
    for iteration, (left, right) in enumerate(zip(original_rows, candidate_rows, strict=True), start=1):
        assert int(left["iteration"]) == int(right["iteration"]) == iteration
        for key in LOSS_FIELDS:
            actual, expected = float(right[key]), float(left[key])
            if key in {"ce", "pl_ce"}:
                np.testing.assert_array_max_ulp(np.float32(actual), np.float32(expected), maxulp=1)
            else:
                assert struct.pack("<f", actual) == struct.pack("<f", expected), (iteration, key, actual, expected)
        return_lines.append(f"iter {iteration}: sup={right['loss_supervised']}, pl={right['loss_pl']}, "
                            f"grad={right['gradient_norm']}")
    return "\n".join(return_lines) + "\nValidation JSONL and diagnostics identical; VNet SHA256 unchanged."


def weighted_objective(_work):
    rng = torch.Generator().manual_seed(18)
    targets = torch.randint(2, (2, 16, 16, 16), generator=rng)
    logits = [torch.randn(2, 2, size, size, size, generator=rng, requires_grad=True) for size in (2, 4, 8, 16)]
    full_weights = torch.ones_like(targets, dtype=torch.float32)
    original = supervised_loss(logits, targets)
    weighted = weighted_deep_ce_dice(logits, targets, full_weights)
    max_difference = max((left - right).abs().item() for left, right in zip(original, weighted, strict=True))
    assert max_difference < 1e-6

    # Include a coarse cell with positive pooled weight and a zero-weight nearest label.
    full_weights[:, :8, :8, :8] = 0
    full_weights[:, 8, 8, 8] = 0
    full_weights[:, 8:, :, :] *= 0.65
    changed = torch.where(full_weights == 0, 1 - targets, targets)
    expected = weighted_deep_ce_dice(logits, targets, full_weights)
    actual = weighted_deep_ce_dice(logits, changed, full_weights)
    for left, right in zip(expected, actual, strict=True):
        assert_bits_equal(left, right)
    expected_gradients = torch.autograd.grad(expected[0], logits)
    actual_gradients = torch.autograd.grad(actual[0], logits)
    for left, right in zip(expected_gradients, actual_gradients, strict=True):
        assert_bits_equal(left, right)
    zero = weighted_deep_ce_dice(logits, targets, torch.zeros_like(full_weights))
    assert all(value.item() == 0 for value in zero)
    assert all(torch.count_nonzero(grad).item() == 0 for grad in torch.autograd.grad(zero[0], logits))
    return f"All-ones max difference {max_difference:.3g}; masked change in loss and gradients 0."


def bidirectional_alignment(_work):
    size = (7, 8, 10)
    x_l = torch.arange(2 * math.prod(size), dtype=torch.float32).reshape(2, 1, *size)
    x_u = x_l + 2048
    y_l = x_l[:, 0].long() % 2
    y_u = 1 - y_l
    u_weight = torch.linspace(0.0, 1.0, steps=y_u.numel()).reshape_as(y_u)
    weak_before = x_u.clone()
    global_before = torch.get_rng_state()
    rng = torch.Generator().manual_seed(123)
    x_mix, y_mix, w_mix, masks = build_bidirectional_mix(x_l, y_l, x_u, y_u, u_weight, DEFAULT_MIX_RATIO, rng)
    assert y_mix.dtype == torch.long and w_mix.dtype == masks.dtype == torch.float32
    lengths = [round(side * DEFAULT_MIX_RATIO) for side in size]
    for i, mask in enumerate(masks.bool()):
        positions = mask.nonzero()
        assert list((positions.amax(dim=0) - positions.amin(dim=0) + 1).tolist()) == lengths
        assert int(mask.sum()) == math.prod(lengths)
        labeled = mask if i == 0 else ~mask
        for use, image, label, weight in ((labeled, x_l, y_l, torch.ones_like(u_weight)),
                                         (~labeled, x_u, y_u, u_weight)):
            assert torch.equal(x_mix[i, 0, use], image[i, 0, use])
            assert torch.equal(y_mix[i, use], label[i, use])
            assert torch.equal(w_mix[i, use], weight[i, use])
    for images in (x_u, x_mix):
        augmented = strong_intensity_augment(images, torch.Generator().manual_seed(123))
        assert not torch.equal(augmented, images) and augmented.max() > 1
    assert_bits_equal(x_u, weak_before)
    assert_bits_equal(torch.get_rng_state(), global_before)
    return f"Both {lengths} cuboids matched image, label and voxel weight sources; weak input and global RNG unchanged."


def hidden_gt_isolation(work):
    size = 16
    for inverted in (False, True):
        make_la(work / f"data_{inverted}", size=size, labeled=2, invert_hidden=inverted)
    for mode in MODES:
        snapshots = []
        ema_update = train.update_ema

        def record_update(student, teacher, decay, iteration):
            snapshots.append({name: (parameter.grad.detach().clone(), parameter.detach().clone())
                              for name, parameter in student.named_parameters()})
            ema_update(student, teacher, decay, iteration)

        losses = []
        for inverted in (False, True):
            output = work / f"{mode}_{inverted}"
            args = run_args(work / f"data_{inverted}", output, size, 1, warmup=0, labeled=2)
            with mock.patch.object(train, "update_ema", record_update):
                training([*args, "--train_mode", mode])
            losses.append(rows(output / "training_metrics.csv")[0])
            assert len(rows(output / "diagnostics.csv")) == 1
        assert len(snapshots) == 2 and snapshots[0].keys() == snapshots[1].keys()
        for name in snapshots[0]:
            for left, right in zip(snapshots[0][name], snapshots[1][name], strict=True):
                assert_bits_equal(left, right)
        for field in LOSS_FIELDS:
            assert struct.pack("<f", float(losses[0][field])) == struct.pack("<f", float(losses[1][field])), field
    return f"Both modes matched losses, gradients and updated weights for all {len(snapshots[0])} parameter tensors."


def surface_metric(_work):
    mask = np.zeros((25,) * 3, dtype=bool)
    mask[6:12, 6:12, 6:12] = True
    empty = np.zeros_like(mask)
    equal, shift1, shift5, empty_pred, empty_gt = [
        case_metrics(pred, mask)["nsd_2"]
        for pred in (mask, np.roll(mask, 1, axis=0), np.roll(mask, 5, axis=0), empty)
    ] + [case_metrics(mask, empty)["nsd_2"]]
    assert equal == shift1 == 1.0 and 0 <= shift5 < 0.75 and empty_pred == empty_gt == 0.0
    return f"Identical {equal:.1f}, shift by 1 {shift1:.1f}, shift by 5 {shift5:.4f}, either surface empty 0.0."


def smoke_and_resume(work):
    size = 32
    data = work / "data"
    make_la(data, size=size)
    details = []
    for mode in MODES:
        output = work / mode
        args = run_args(data, output, size, 4)
        last_path = output / "last_checkpoint.pth"
        replace = Path.replace

        class PauseAfterCheckpoint(Exception):
            pass

        def interrupt_after_step_two(path, target):
            result = replace(path, target)
            if target == last_path and load_checkpoint(last_path)["iteration"] == 2:
                raise PauseAfterCheckpoint
            return result

        with mock.patch.object(Path, "replace", interrupt_after_step_two):
            try:
                training([*args, "--train_mode", mode])
            except PauseAfterCheckpoint:
                pass
            else:
                raise AssertionError("Did not interrupt after checkpoint 2")
        checkpoint = load_checkpoint(last_path)
        assert checkpoint["iteration"] == 2 and not (output / "final_student.pth").exists()
        saved_rng = checkpoint.pop("aug_rng")
        del checkpoint
        entry_states = []
        original_augment = train.strong_intensity_augment
        exit_states = []

        def augment(images, generator):
            result = original_augment(images, generator)
            exit_states.append(generator.get_state())
            return result

        entry_point = "build_bidirectional_mix" if mode == "strong_bcp" else "strong_intensity_augment"
        entry_function = train.build_bidirectional_mix if mode == "strong_bcp" else augment

        def capture_entry(*arguments):
            entry_states.append(arguments[-1].get_state())
            return entry_function(*arguments)

        with mock.patch.object(train, "strong_intensity_augment", augment):
            with mock.patch.object(train, entry_point, capture_entry):
                training(["--dataset", "LA", "--output_dir", str(output), "--resume", str(last_path)])
        final = load_checkpoint(last_path)
        assert final["iteration"] == 4 and len(entry_states) == len(exit_states) == 2
        assert_bits_equal(entry_states[0], saved_rng)
        assert_bits_equal(entry_states[1], exit_states[0])
        assert_bits_equal(final["aug_rng"], exit_states[1])
        assert not torch.equal(saved_rng, final["aug_rng"])

        metrics = rows(output / "training_metrics.csv")
        assert [int(row["iteration"]) for row in metrics] == [1, 2, 3, 4]
        assert [float(row["consistency_weight"]) for row in metrics] == [0, 0, 0.3, 0.3]
        assert all(row["loss_total"] == row["loss_supervised"] for row in metrics[:2])
        diagnostics = rows(output / "diagnostics.csv")
        assert [int(row["iteration"]) for row in diagnostics] == [1, 2, 3, 4]
        assert {"band_iou", "teacher_err_gt_band", "conf_wrong_095", "conf_right_095",
                "teacher_conf_gt_band", "ce_lab_in", "ce_lab_out"}.issubset(diagnostics[0])
        for row in diagnostics:
            if mode == "strong_bcp":
                assert "cos_pl_true_b7" not in row and math.isnan(float(row["ce_gt_in"]))
            else:
                assert "cos_pl_true_b7" in row and math.isfinite(float(row["ce_gt_in"]))

        validation = [json.loads(line) for line in (output / "validation_metrics.jsonl").read_text().splitlines()]
        assert [entry["iteration"] for entry in validation] == [2, 4]
        assert all("nsd_2" not in entry for entry in validation)
        assert (output / "best_model.pth").stat().st_size > 0
        for model in ("student", "teacher"):
            endpoint = torch.load(output / f"final_{model}.pth", map_location="cpu", weights_only=True)
            assert endpoint.keys() == final[model].keys()
            for name, value in endpoint.items():
                assert_bits_equal(value, final[model][name])
        for name in ("test_metrics.json", "final_student_test_metrics.json", "final_teacher_test_metrics.json"):
            test = read_json(output / name)
            for nms_result in (test if name == "test_metrics.json" else test["nms0"], test["nms1"]):
                assert nms_result["cases"] == 1
                assert all(math.isfinite(nms_result[key]) for key in METRICS)
                assert 0.0 <= nms_result["per_case"][0]["nsd_2"] <= 1.0
        details.append(f"{mode}: 4 steps, validation at 2/4, three test reports with NSD, "
                       "endpoint weights match checkpoint and aug_rng resumes bit-for-bit.")
    return "\n".join(details)


def main():
    torch.set_num_threads(2)
    tests = (("Baseline 5-step regression", baseline_regression),
             ("Weighted objective and zero-weight masking", weighted_objective),
             ("Bidirectional alignment and weak input preservation", bidirectional_alignment),
             ("Hidden unlabeled GT isolation", hidden_gt_isolation),
             ("NSD at 2 voxels", surface_metric),
             ("4-step CPU integration and checkpoint resume", smoke_and_resume))
    lines = ["Exp_EDBCP Step 1 acceptance", f"CPU only | {sys.executable} | torch {torch.__version__}"]
    failures = 0
    with tempfile.TemporaryDirectory(prefix="edbcp_step1_") as temporary:
        for index, (name, test) in enumerate(tests, start=1):
            try:
                detail = test(Path(temporary) / str(index))
                result = f"{index}. PASS {name}\n{detail}"
            except Exception:
                failures += 1
                result = f"{index}. FAIL {name}\n{traceback.format_exc().rstrip()}"
            print(result, flush=True)
            lines.append(result)
    output = PROJECT / "tests/outputs/step1_acceptance.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    lines.append(f"Result: {len(tests) - failures}/{len(tests)} PASS")
    output.write_text("\n\n".join(lines) + "\n")
    print(lines[-1], flush=True)
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
