"""Run CPU acceptance first, then --gpu-devices LA_GPU PANCREAS_GPU for the two CUDA checks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import itertools
import math
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import traceback
from unittest import mock

import torch
from torch import nn

import verify_step1 as step1
from verify_step1 import assert_bits_equal, load_checkpoint, make_la, read_json, rows, run_args, training
from verify_step2 import step1_regression

import train
from equivariant import id_teacher_predict
from perturb_mix import box_sum_3d, boxes_from_masks, build_guided_bidirectional_mix, mix_box_stats


PROJECT = step1.PROJECT
REPORT = PROJECT / "tests/outputs/step3_acceptance.txt"
PATCHES = {"LA": (112, 112, 80), "Pancreas": (96, 96, 96)}
FIELDS = ("iteration", "disagreement_mean", "entropy_mean", "band_disagreement_mean", "view0_err_gt_band",
          "guided_l_fg_cov", "guided_u_dst_jsd_ratio", "guided_u_src_fg_cov", "guided_u_src_jsd_ratio")


def teacher_checks(_work):
    class Probe(nn.Module):
        def __init__(self, conflict=False):
            super().__init__()
            self.inputs = []
            self.conflict = conflict

        def forward(self, image, deepsup):
            assert self.training and not deepsup and not torch.is_grad_enabled()
            self.inputs.append(image.clone())
            fg = 0.02 if self.conflict and len(self.inputs) % 2 == 0 else 0.98
            return image.new_tensor([1 - fg, fg]).log().view(1, 2, 1, 1, 1).expand(-1, -1, 3, 5, 7).expand(2, -1, -1, -1, -1)

    image = torch.linspace(-2, 3, 210).reshape(2, 1, 3, 5, 7)
    probe = Probe()
    original = image.clone()
    before = torch.get_rng_state()
    _, _, jsd, _, _ = id_teacher_predict(probe, image, 4, 42, 9)
    assert_bits_equal(before, torch.get_rng_state())
    assert_bits_equal(image, original)
    assert len(probe.inputs) == 4 and not jsd.any()
    assert_bits_equal(probe.inputs[0], original)
    for index, observed in enumerate(probe.inputs[1:], 1):
        digest = hashlib.blake2b(f"edbcp-id:42:9:{index}".encode(), digest_size=8).digest()
        generator = torch.Generator().manual_seed(int.from_bytes(digest, "little") % (2**63 - 1))
        scale, shift, sigma = torch.rand((3, 2, 1, 1, 1, 1), generator=generator)
        expected = original * (1 + (2 * scale - 1) * 0.1) + (2 * shift - 1) * 0.05
        expected += torch.randn(original.shape, generator=generator) * (sigma * 0.03)
        assert_bits_equal(observed, expected)
    _, _, jsd, _, _ = id_teacher_predict(Probe(True), image, 4, 42, 9)
    expected_jsd = 1 + 0.98 * math.log2(0.98) + 0.02 * math.log2(0.02)
    torch.testing.assert_close(jsd, torch.full_like(jsd, expected_jsd), atol=1e-7, rtol=1e-7)

    teacher = train.VNetDS(has_dropout=True).requires_grad_(False)
    reference = copy.deepcopy(teacher)
    volume = torch.randn(2, 1, 16, 16, 16)
    before = torch.get_rng_state()
    multi = id_teacher_predict(teacher, volume, 4, 42, 100)
    assert_bits_equal(before, torch.get_rng_state())
    single = id_teacher_predict(reference, volume, 1, 42, 100)
    assert_bits_equal(before, torch.get_rng_state())
    assert_bits_equal(multi[-1], single[0])
    count = 0
    for left, right in zip(teacher.modules(), reference.modules(), strict=True):
        if isinstance(left, nn.BatchNorm3d):
            count += 1
            for key in ("running_mean", "running_var", "num_batches_tracked"):
                assert_bits_equal(getattr(left, key), getattr(right, key))
            assert left.num_batches_tracked.item() == 1
    assert count == 29
    return (f"Clean View 0 and three intensity-only views matched bitwise. JSD 0 / {expected_jsd:.6f}. "
            "29 BN layers committed once, caller RNG preserved.")


def integral_check(_work):
    volume = torch.rand((11, 13, 9), generator=torch.Generator().manual_seed(12))
    lengths = (5, 6, 4)
    actual = box_sum_3d(volume, lengths)
    assert actual.dtype == torch.float32 and actual.shape == (7, 8, 6)
    brute = torch.empty_like(actual)
    for d, h, w in itertools.product(range(7), range(8), range(6)):
        brute[d, h, w] = volume[d:d + 5, h:h + 6, w:w + 4].double().sum()
    error = float((actual - brute).abs().max())
    assert error < 1e-5
    return f"All {actual.numel()} windows matched brute-force double sums, max absolute error {error:g}."


def guided_check(_work):
    shape = (2, 32, 32, 32)
    x_l = torch.arange(math.prod(shape), dtype=torch.float32).reshape(shape)[:, None]
    x_u = x_l + 100000
    y_l = torch.zeros(shape, dtype=torch.long)
    y_l[0, 1:10, 1:10, 1:10] = 1
    y_l[1, 12:20, 12:20, 12:20] = 1
    pseudo = torch.zeros_like(y_l)
    pseudo[0, 20:27, 22:29, 25:30] = 1
    pseudo[1, 1:10, 1:10, 1:10] = 1
    pseudo[1, 25:31, 25:31, 25:31] = 1
    jsd = torch.full(shape, 0.001)
    jsd[0, 24:, 24:, 24:] = 1
    jsd[1, 22:, 22:, 22:] = 1
    weights = torch.linspace(0, 0.9, math.prod(shape)).reshape(shape)
    inputs = (x_l, y_l, x_u, pseudo, weights, jsd)
    saved = [tensor.clone() for tensor in inputs]
    before = torch.get_rng_state()
    rng = torch.Generator().manual_seed(13)
    images, labels, mixed_w, boxes = build_guided_bidirectional_mix(*inputs, 0.5, rng)
    l_src, u_dst, u_src, l_dst = boxes
    assert l_src != u_dst and u_src != l_dst
    assert all(s.stop - s.start == 16 for box in boxes for s in box)
    expected_x = torch.stack((x_u[0, 0], x_l[1, 0]))
    expected_y = torch.stack((pseudo[0], y_l[1]))
    expected_w = torch.stack((weights[0], torch.ones_like(weights[1])))
    for i, src, dst, image, target, weight in (
            (0, l_src, u_dst, x_l, y_l, torch.ones_like(weights)),
            (1, u_src, l_dst, x_u, pseudo, weights)):
        expected_x[(i,) + dst] = image[(i, 0) + src]
        expected_y[(i,) + dst] = target[(i,) + src]
        expected_w[(i,) + dst] = weight[(i,) + src]
    assert_bits_equal(images, expected_x[:, None])
    assert_bits_equal(labels, expected_y)
    assert_bits_equal(mixed_w, expected_w)
    for original, current in zip(saved, inputs, strict=True):
        assert_bits_equal(original, current)
    stats = mix_box_stats(y_l, pseudo, jsd, boxes)
    assert stats["guided_l_fg_cov"] >= 0.9 and stats["guided_u_dst_jsd_ratio"] > 1.5
    assert stats["guided_u_src_fg_cov"] >= 0.5 and stats["guided_u_src_jsd_ratio"] < 1
    assert jsd[1][u_src].max() < 1
    empty, zero = torch.zeros_like(y_l), torch.zeros_like(jsd)
    _, _, _, fallback = build_guided_bidirectional_mix(x_l, empty, x_u, empty, weights, zero, 0.5, rng)
    assert all(torch.isnan(v) for v in mix_box_stats(empty, empty, zero, fallback).values())
    masks = torch.zeros_like(jsd)
    masks[0][l_src], masks[1][u_src] = 1, 1
    assert boxes_from_masks(masks) == (l_src, l_src, u_src, u_src)
    assert_bits_equal(before, torch.get_rng_state())
    return ("Cross-coordinate images, labels and weights matched bitwise. Empty fallback and RNG passed. "
            + ", ".join(f"{key}={float(value):.4f}" for key, value in stats.items()))


LEGACY_MODES = ("strong_bcp_id4", "strong_edbcp_id4")


def isolation(work, modes=LEGACY_MODES):
    assert len(list(train.VNetDS().parameters())) == 124
    with mock.patch.object(step1, "MODES", modes):
        return step1.hidden_gt_isolation(work)


def resume(work, modes=LEGACY_MODES):
    class Pause(Exception):
        pass

    make_la(work / "data", 16)
    replace = Path.replace
    for mode in modes:
        root = work / mode
        output = root / "seed_42" / "LA_8l"
        path = output / "last_checkpoint.pth"
        count = 0

        def stop_at_two(source, target):
            nonlocal count
            result = replace(source, target)
            if target == path:
                count += 1
                if count == 2:
                    raise Pause
            return result

        options = dict(id_views=4, id_contrast=0.08, id_offset=0.04, id_noise=0.02)
        args = [*run_args(work / "data", output, 16, 4), "--train_mode", mode]
        for key, value in options.items():
            args.extend([f"--{key}", str(value)])
        with mock.patch.object(Path, "replace", stop_at_two):
            try:
                training(args)
            except Pause:
                pass
            else:
                raise AssertionError("Missing step 2 checkpoint")
        checkpoint = load_checkpoint(path)
        assert checkpoint["iteration"] == 2
        saved = checkpoint["aug_rng"]
        del checkpoint
        entry, end = [], []
        method = "build_bidirectional_mix" if mode != "strong_edbcp_id4" else "build_guided_bidirectional_mix"
        mix = getattr(train, method)
        augment = train.strong_intensity_augment

        def record_mix(*args):
            entry.append(args[-1].get_state())
            return mix(*args)

        def record_augment(image, rng):
            result = augment(image, rng)
            end.append(rng.get_state())
            return result

        with mock.patch.object(train, method, record_mix), mock.patch.object(train, "strong_intensity_augment", record_augment):
            training(["--dataset", "LA", "--output_dir", str(output), "--resume", str(path)])
        final = load_checkpoint(path)
        branches = 2 if mode == "strong_bcp_id4_dual" else 1
        assert final["iteration"] == 4 and len(entry) == len(end) == 2 * branches
        assert_bits_equal(entry[0], saved)
        assert_bits_equal(entry[branches], end[branches - 1])
        assert_bits_equal(final["aug_rng"], end[-1])
        assert not torch.equal(saved, end[-1])
        assert all(final["config"]["args"][key] == value for key, value in options.items())
        del final
        for name in ("training_metrics.csv", "diagnostics.csv", "debias_metrics.csv"):
            records = rows(output / name)
            assert [int(row["iteration"]) for row in records] == [1, 2, 3, 4]
        assert tuple(records[0]) == FIELDS
        for name in ("test_metrics.json", "final_student_test_metrics.json", "final_teacher_test_metrics.json"):
            test = read_json(output / name)
            for table in (test.get("nms0", test), test["nms1"]):
                assert all(math.isfinite(table[key]) for key in step1.METRICS)
        report = root / "report.md"
        subprocess.run([sys.executable, "-B", str(PROJECT / "scripts/report.py"), "--root", str(root),
                        "--output", str(report)], check=True, capture_output=True)
        section = report.read_text().split("### LA_8l: debias metrics, median per phase", 1)[1]
        assert all(f"| {key} |" in section for key in FIELDS[1:])
    return "Both modes resumed at 2→4 with bitwise aug_rng restoration, three NSD reports and phase tables each."


def gpu_case(dataset, mode="strong_edbcp_id4", tmp_root="/tmp"):
    class Done(Exception):
        pass

    original = train.VNetDS.forward
    predict, update, replace = train.id_teacher_predict, train.update_ema, Path.replace
    events = []
    start = None
    defined = []

    def forward(model, *args, **kwargs):
        nonlocal start
        if start is None and torch.is_grad_enabled():
            start = torch.cuda.Event(enable_timing=True)
            start.record()
        return original(model, *args, **kwargs)

    def ema(*args):
        nonlocal start
        update(*args)
        end = torch.cuda.Event(enable_timing=True)
        end.record()
        events.append((start, end))
        start = None

    def check_rng(*args):
        cpu, cuda = torch.get_rng_state(), torch.cuda.get_rng_state()
        result = predict(*args)
        assert_bits_equal(cpu, torch.get_rng_state())
        assert_bits_equal(cuda, torch.cuda.get_rng_state())
        return result

    def box_stats(y_l, pseudo, jsd, boxes):
        defined.append((bool(y_l[0].any()), bool(pseudo[1].any()), bool(train.boundary_band(pseudo).any())))
        return mix_box_stats(y_l, pseudo, jsd, boxes)

    with tempfile.TemporaryDirectory(prefix="edbcp_step3_", dir=tmp_root) as tmp:
        output = Path(tmp) / "run"
        checkpoint = output / "last_checkpoint.pth"

        def stop(source, target):
            result = replace(source, target)
            if target == checkpoint and len(events) == 3:
                raise Done
            return result

        args = ["--dataset", dataset, "--device", "cuda", "--output_dir", str(output),
                "--train_mode", mode, "--id_views", "4", "--warmup_iterations", "1",
                "--max_iterations", "3", "--diag_interval", "1", "--log_interval", "1",
                "--val_interval", "0", "--checkpoint_interval", "3"]
        with mock.patch.object(train.VNetDS, "forward", forward), mock.patch.object(Path, "replace", stop), \
                mock.patch.multiple(train, id_teacher_predict=check_rng, update_ema=ema, mix_box_stats=box_stats):
            try:
                training(args)
            except Done:
                pass
            else:
                raise AssertionError("Missing third checkpoint")
        torch.cuda.synchronize()
        seconds = [a.elapsed_time(b) / 1000 for a, b in events]
        assert all(math.isfinite(s) and s > 0 for s in seconds)
        state = load_checkpoint(checkpoint)
        assert state["iteration"] == 3 and state["cuda_rng"] and state["aug_rng"].numel()
        assert tuple(state["config"]["args"]["patch_size"]) == PATCHES[dataset]
        logs = rows(output / "debias_metrics.csv")
        metrics = rows(output / "training_metrics.csv")
        diagnostics = rows(output / "diagnostics.csv")
        assert [float(r["consistency_weight"]) for r in metrics] == [0, 0.3, 0.3]
        for i, (row, metric, diag, valid) in enumerate(zip(logs, metrics, diagnostics, defined, strict=True), 1):
            assert tuple(row) == FIELDS and int(row["iteration"]) == int(metric["iteration"]) == i
            assert all(math.isfinite(float(metric[key])) for key in step1.LOSS_FIELDS)
            has_l, has_u, has_band = valid
            defined_fields = dict(guided_l_fg_cov=has_l, guided_u_src_fg_cov=has_u,
                                  band_disagreement_mean=has_band, view0_err_gt_band=float(diag["gt_band_fraction"]) > 0)
            for key in FIELDS[1:]:
                value = float(row[key])
                if not defined_fields.get(key, True):
                    assert math.isnan(value)
                else:
                    assert math.isfinite(value) and value >= 0 and (key.endswith("_ratio") or value <= 1)
        peak = max(float(row["peak_memory_mib"]) for row in metrics)
        assert peak > 0 and all(float(row["disagreement_mean"]) > 0 for row in logs)
        means = []
        for key in (FIELDS[1], FIELDS[3], *FIELDS[5:]):
            values = [float(row[key]) for row in logs if math.isfinite(float(row[key]))]
            mean = statistics.mean(values) if values else math.nan
            means.append(f"{key}={mean:.6f}" + (f" (n={len(values)})" if len(values) < 3 else ""))
    times = ", ".join(f"{s:.3f}" for s in seconds)
    patch = "×".join(map(str, PATCHES[dataset]))
    return (f"{dataset} {patch}, GPU {os.environ['CUDA_VISIBLE_DEVICES']}: peak {peak:.1f} MiB, "
            f"step times {times} s (labeled forward through EMA).\n" + ", ".join(means))


def gpu_suite(devices):
    cpu = REPORT.read_text().split("\n\n7. ", 1)[0].rstrip()
    if not cpu.endswith("CPU result: 6/6 PASS") or len(set(devices)) != 2:
        raise SystemExit("Require six passing CPU tests and two different GPUs")

    def run(job):
        dataset, device = job
        env = dict(os.environ, CUDA_VISIBLE_DEVICES=device, CUDA_DEVICE_ORDER="PCI_BUS_ID",
                   OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1")
        result = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), "--gpu-case", dataset],
                                env=env, text=True, capture_output=True, cwd=PROJECT)
        detail = result.stdout.strip() if result.returncode == 0 else f"{dataset}: {result.stderr}"
        print(detail, flush=True)
        return result.returncode == 0, detail

    with ThreadPoolExecutor(max_workers=2) as pool:
        outcomes = list(pool.map(run, zip(PATCHES, devices, strict=True)))
    passed = all(ok for ok, _ in outcomes)
    lines = [cpu, "", f"7. {'PASS' if passed else 'FAIL'} Three full-size guided CUDA steps per dataset",
             *(detail for _, detail in outcomes)]
    if passed:
        lines.append("CPU/CUDA RNG, checkpoint, finite losses/gradients and all ID log fields verified.")
    lines += ["", f"Result: {6 + passed}/7 PASS"]
    REPORT.write_text("\n".join(lines) + "\n")
    print(lines[-1])
    return int(not passed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--gpu-devices", nargs=2)
    group.add_argument("--gpu-case", choices=PATCHES, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.gpu_case:
        print(gpu_case(args.gpu_case))
        return 0
    if args.gpu_devices:
        return gpu_suite(args.gpu_devices)
    torch.set_num_threads(2)
    tests = (("Step 1 regression", step1_regression), ("ID views, BN and RNG", teacher_checks),
             ("3D integral sums", integral_check), ("Guided BCP", guided_check),
             ("Hidden GT isolation", isolation), ("CPU resume and reporting", resume))
    lines = ["Exp_EDBCP Step 3 acceptance", f"SSL29 | {sys.executable} | torch {torch.__version__}"]
    failures = 0
    with tempfile.TemporaryDirectory(prefix="edbcp_step3_cpu_") as tmp:
        for index, (name, test) in enumerate(tests, 1):
            try:
                detail = test(Path(tmp) / str(index))
                result = f"{index}. PASS {name}\n{detail}"
            except Exception:
                failures += 1
                result = f"{index}. FAIL {name}\n{traceback.format_exc().rstrip()}"
            print(result, flush=True)
            lines.append(result)
    lines.append(f"CPU result: {6 - failures}/6 PASS")
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text("\n\n".join(lines) + "\n")
    print(lines[-1])
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
