"""Step 2A acceptance on CPU and, optionally, two three-step full-size CUDA runs."""
import argparse
import concurrent.futures
import copy
import hashlib
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback
from unittest import mock

import torch
from torch import nn

import verify_step1 as step1
from verify_step1 import assert_bits_equal, load_checkpoint, make_la, read_json, rows, run_args, training

import train
from equivariant import VIEWS, compute_debias_weights, equivariant_teacher_predict
from objectives import weighted_deep_ce_dice, weighted_deep_ce_kl_dice
from perturb_mix import apply_mix_soft_targets, build_bidirectional_mix


PROJECT = step1.PROJECT
REPORT = PROJECT / "tests/outputs/step2_acceptance.txt"
MODES = tuple(train.DEBIAS_MODES)
PATCHES = {"LA": (112, 112, 80), "Pancreas": (96, 96, 96)}


def step1_regression(_work):
    result = subprocess.run([sys.executable, "-B", str(PROJECT / "tests/verify_step1.py")],
                            cwd=PROJECT, text=True, capture_output=True)
    assert result.returncode == 0 and "Result: 6/6 PASS" in result.stdout, result.stdout + result.stderr
    network = "code/networks/vnet_ds.py"
    digest = hashlib.sha256((PROJECT / network).read_bytes()).hexdigest()
    assert digest == read_json(PROJECT / "BASE_SOURCE.json")["sha256"][network]
    return f"Step 1 acceptance 6/6 PASS. VNet SHA256 {digest}."


def flip_alignment(_work):
    class FlipEquivariant(nn.Module):
        def __init__(self):
            super().__init__()
            self.inputs = []

        def forward(self, images, deepsup=False):
            assert self.training and not deepsup and not torch.is_grad_enabled()
            self.inputs.append(images.clone())
            return torch.cat((-images, images), dim=1)

    class ConflictingViews(FlipEquivariant):
        def forward(self, images, deepsup=False):
            logits = super().forward(images, deepsup)
            foreground = 0.98 if len(self.inputs) % 2 == 1 else 0.02
            return torch.cat((torch.full_like(logits[:, :1], math.log(1 - foreground)),
                              torch.full_like(logits[:, :1], math.log(foreground))), dim=1)

    volume = torch.linspace(-2, 3, steps=2 * 3 * 5 * 7).reshape(2, 1, 3, 5, 7).requires_grad_()
    model = FlipEquivariant()
    consensus, hard, disagreement, entropy, view0 = equivariant_teacher_predict(model, volume, 4, 13, 20)
    for tensor, dims in zip(model.inputs, VIEWS, strict=True):
        assert_bits_equal(tensor, volume.flip(dims) if dims else volume)
    expected = torch.cat((-volume, volume), dim=1).softmax(dim=1)
    assert_bits_equal(consensus, expected)
    assert_bits_equal(consensus, view0)
    assert_bits_equal(hard, expected.argmax(dim=1))
    assert not consensus.requires_grad and torch.count_nonzero(disagreement).item() == 0
    assert bool(((entropy >= 0) & (entropy <= 1)).all())

    consensus, _, disagreement, _, view0 = equivariant_teacher_predict(ConflictingViews(), volume, 4, 13, 20)
    torch.testing.assert_close(view0[:, 1], torch.full_like(disagreement, 0.98))
    torch.testing.assert_close(consensus, torch.full_like(consensus, 0.5))
    expected_jsd = 1 + (0.98 * math.log2(0.98) + 0.02 * math.log2(0.02))
    torch.testing.assert_close(disagreement, torch.full_like(disagreement, expected_jsd))
    assert float(disagreement.min()) > 0.5
    return f"All D/H/W coordinates aligned. Exact-equivariant JSD 0, conflicting JSD {expected_jsd:.6f}."


def bn_and_rng(_work):
    teacher = train.VNetDS(has_dropout=True).requires_grad_(False)
    single_view = copy.deepcopy(teacher)
    images = torch.randn(2, 1, 16, 16, 16, generator=torch.Generator().manual_seed(41))
    rng = torch.get_rng_state()
    equivariant = equivariant_teacher_predict(teacher, images, 4, 42, 99)
    assert_bits_equal(torch.get_rng_state(), rng)
    single = equivariant_teacher_predict(single_view, images, 1, 42, 99)
    assert_bits_equal(torch.get_rng_state(), rng)
    assert_bits_equal(equivariant[-1], single[-1])
    assert_bits_equal(single[0], single[-1])
    assert torch.count_nonzero(single[2]).item() == 0
    count = 0
    for multi, one in zip(teacher.modules(), single_view.modules(), strict=True):
        if isinstance(multi, nn.BatchNorm3d):
            count += 1
            for name in ("running_mean", "running_var", "num_batches_tracked"):
                assert_bits_equal(getattr(multi, name), getattr(one, name))
            assert multi.num_batches_tracked.item() == 1
    assert count > 0
    return f"{count} BN3d layers committed once. View 0 and caller CPU RNG matched bit-for-bit."


def check_cli(work):
    base = ["train.py", "--dataset", "LA", "--output_dir", str(work)]
    for mode, expected in (("strong_bcp_eq", 4), ("strong_bcp_ent", 1)):
        with mock.patch.object(sys, "argv", [*base, "--train_mode", mode]):
            assert train.arguments().eq_views == expected
    with mock.patch.object(sys, "argv", [*base, "--train_mode", "strong_bcp_ent", "--eq_views", "4"]):
        with mock.patch.object(sys, "stderr"):
            try:
                train.arguments()
            except SystemExit as error:
                assert error.code == 2
            else:
                raise AssertionError("Entropy control incorrectly accepted four views")


def weights_and_objective(work):
    check_cli(work)
    confidence = torch.tensor([[[[0.98, 0.52, 0.60]]]])
    p = torch.stack((1 - confidence, confidence), dim=1)
    jsd = torch.tensor([[[[0.0, 0.79, 0.0]]]])
    entropy = torch.tensor([[[[0.15, 0.95, 0.85]]]])
    hard, soft, stats = compute_debias_weights(p, jsd, entropy, "dual_gate", 0.5, 0.85, 10, 2)
    torch.testing.assert_close(2 * hard.flatten(), torch.tensor([1.0, 0.0, 0.0]))
    torch.testing.assert_close(2 * soft.flatten(), torch.tensor([0.0, 0.21, 1.0]))
    for key in ("zone1_frac", "zone2_frac", "zone3_frac"):
        assert math.isclose(float(stats[key]), 1 / 3, rel_tol=1e-6)
    hard_ent, soft_ent, _ = compute_debias_weights(p, jsd, entropy, "entropy", 0.5, 0.85, 10, 2)
    expected_hard = torch.tensor([math.exp(-2 * 0.15), 0.0, 0.0])
    torch.testing.assert_close(2 * hard_ent.flatten(), expected_hard)
    torch.testing.assert_close(2 * soft_ent.flatten(), (1 - expected_hard) * (1 - entropy.flatten()))

    rng = torch.Generator().manual_seed(88)
    labels = torch.randint(2, (2, 8, 8, 8), generator=rng)
    logits = [torch.randn(2, 2, n, n, n, generator=rng, requires_grad=True) for n in (1, 2, 4, 8)]
    pseudo = torch.rand((2, 2, 8, 8, 8), generator=rng).softmax(dim=1).requires_grad_()
    hard = torch.rand(labels.shape, generator=rng)
    soft = 1 - hard
    image = torch.zeros_like(labels[:, None], dtype=torch.float32)
    _, _, mixed_hard, masks = build_bidirectional_mix(image, labels, image, 1 - labels, hard, 2 / 3, rng)
    p_mix, w_mix = apply_mix_soft_targets(pseudo, soft, masks)
    use_labeled = torch.stack((masks[0].bool(), ~masks[1].bool()))
    assert torch.all(mixed_hard[use_labeled] == 1) and torch.all(w_mix[use_labeled] == 0)
    assert_bits_equal(w_mix[~use_labeled], soft[~use_labeled])
    assert_bits_equal(p_mix.movedim(1, -1)[~use_labeled], pseudo.movedim(1, -1)[~use_labeled])
    assert not p_mix.requires_grad and p_mix.dtype == w_mix.dtype == torch.float32
    torch.testing.assert_close(p_mix.sum(dim=1), torch.ones_like(soft))

    original = weighted_deep_ce_dice(logits, labels, hard)
    hard_only = weighted_deep_ce_kl_dice(logits, labels, hard, pseudo, torch.zeros_like(soft))
    max_error = max(abs(float(left.detach() - right.detach())) for left, right in zip(original, hard_only[:3]))
    assert max_error < 1e-6
    for optional in ((None, soft), (pseudo, None)):
        fallback = weighted_deep_ce_kl_dice(logits, labels, hard, *optional)
        for left, right in zip(original, fallback[:3], strict=True):
            assert_bits_equal(left, right)
        assert_bits_equal(fallback[3], original[1])
        assert float(fallback[4]) == 0

    # The isolated masked voxel shares a coarse cell with active neighbors.
    hard[:, :4, :4, :4], soft[:, :4, :4, :4] = 0, 0
    hard[:, 4, 4, 4], soft[:, 4, 4, 4] = 0, 0
    masked = (hard == 0) & (soft == 0)
    reference = weighted_deep_ce_kl_dice(logits, labels, hard, pseudo, soft)
    changed = weighted_deep_ce_kl_dice(logits, torch.where(masked, 1 - labels, labels), hard,
                                       torch.where(masked[:, None], pseudo.flip((1,)), pseudo), soft)
    for left, right in zip(reference, changed, strict=True):
        assert_bits_equal(left, right)
    for left, right in zip(torch.autograd.grad(reference[0], logits), torch.autograd.grad(changed[0], logits), strict=True):
        assert_bits_equal(left, right)
    assert not reference[3].requires_grad and not reference[4].requires_grad
    torch.testing.assert_close(reference[1], reference[3] + reference[4])

    toy_logits = torch.tensor([0.75, 0.25]).log().reshape(1, 2, 1, 1, 1).expand(1, 2, 1, 1, 2)
    toy_hard = torch.tensor([[[[1.0, 0.0]]]])
    toy_soft = torch.tensor([[[[0.0, 0.5]]]])
    _, _, _, toy_ce, toy_kl = weighted_deep_ce_kl_dice(
        (toy_logits,) * 4, torch.zeros_like(toy_hard, dtype=torch.long), toy_hard,
        torch.full_like(toy_logits, 0.5), toy_soft)
    assert math.isclose(float(toy_ce), -math.log(0.75) / 1.5, rel_tol=1e-6)
    assert math.isclose(float(toy_kl), 0.5 * (0.5 * math.log(0.5 / 0.75) + 0.5 * math.log(0.5 / 0.25)) / 1.5,
                        rel_tol=1e-6)
    return f"Three zones, entropy control, L masking and shared normalization passed. Zero-soft error {max_error:g}; masked loss and gradient error 0."


def gt_isolation(work):
    assert len(list(train.VNetDS().parameters())) == 124
    with mock.patch.object(step1, "MODES", MODES):
        return step1.hidden_gt_isolation(work)


def cpu_resume(work):
    data = work / "data"
    make_la(data, size=16)
    replace = Path.replace
    mix = train.build_bidirectional_mix
    augment = train.strong_intensity_augment
    predict = train.equivariant_teacher_predict
    details = []

    class Paused(Exception):
        pass

    for mode, views in zip(MODES, (4, 1), strict=True):
        output = work / mode
        last_path = output / "last_checkpoint.pth"
        saves = 0

        def pause_after_two(path, target):
            nonlocal saves
            result = replace(path, target)
            if target == last_path:
                saves += 1
                if saves == 2:
                    raise Paused
            return result

        args = [*run_args(data, output, 16, 4), "--train_mode", mode, "--eq_views", str(views),
                "--log_interval", "3", "--diag_interval", "2", "--conf_thresh", "0.73",
                "--disagree_gamma", "7.5", "--entropy_gamma", "4.25"]
        with mock.patch.object(Path, "replace", pause_after_two):
            try:
                training(args)
            except Paused:
                pass
            else:
                raise AssertionError("Run did not stop after step 2")
        checkpoint = load_checkpoint(last_path)
        assert checkpoint["iteration"] == 2 and not (output / "final_student.pth").exists()
        saved_rng = checkpoint.pop("aug_rng")
        del checkpoint

        entry, exit_states, teacher_calls = [], [], []

        def capture_mix(*args):
            entry.append(args[-1].get_state())
            return mix(*args)

        def capture_augment(images, rng):
            result = augment(images, rng)
            exit_states.append(rng.get_state())
            return result

        def capture_predict(teacher, images, views, seed, iteration):
            teacher_calls.append((views, seed, iteration))
            return predict(teacher, images, views, seed, iteration)

        with mock.patch.multiple(train, build_bidirectional_mix=capture_mix, strong_intensity_augment=capture_augment,
                                 equivariant_teacher_predict=capture_predict):
            training(["--dataset", "LA", "--output_dir", str(output), "--resume", str(last_path)])
        final = load_checkpoint(last_path)
        assert final["iteration"] == 4 and len(entry) == len(exit_states) == 2
        assert_bits_equal(entry[0], saved_rng)
        assert_bits_equal(entry[1], exit_states[0])
        assert_bits_equal(final["aug_rng"], exit_states[1])
        assert teacher_calls == [(views, 42, 2), (views, 42, 3)]
        expected_config = dict(eq_views=views, conf_thresh=0.73, disagree_gamma=7.5, entropy_gamma=4.25)
        for config in (read_json(output / "config.json"), final["config"]):
            assert all(config["args"][key] == value for key, value in expected_config.items())

        metrics = rows(output / "training_metrics.csv")
        assert [int(row["iteration"]) for row in metrics] == [1, 3, 4]
        assert [float(row["consistency_weight"]) for row in metrics] == [0, .3, .3]
        assert metrics[0]["loss_supervised"] == metrics[0]["loss_total"]
        diagnostics = rows(output / "diagnostics.csv")
        assert [int(row["iteration"]) for row in diagnostics] == [2, 4]
        assert all(math.isnan(float(row["ce_gt_in"])) for row in diagnostics)
        logs = rows(output / "debias_metrics.csv")
        assert [int(row["iteration"]) for row in logs] == [1, 2, 3, 4]
        assert list(logs[0]) == list(train.DEBIAS_FIELDS)
        for row in logs:
            value = float(row["view0_err_gt_band"])
            assert math.isfinite(value) if int(row["iteration"]) % 2 == 0 else math.isnan(value)
        if views == 1:
            assert all(float(row["disagreement_mean"]) == 0.0 for row in logs)
            for row, probe in zip(logs[1::2], diagnostics, strict=True):
                assert row["view0_err_gt_band"] == probe["teacher_err_gt_band"]
        for name in ("test_metrics.json", "final_student_test_metrics.json", "final_teacher_test_metrics.json"):
            test = read_json(output / name)
            for result in (test if name == "test_metrics.json" else test["nms0"], test["nms1"]):
                assert all(math.isfinite(result[key]) for key in step1.METRICS)
        details.append(f"{mode}: checkpoint 2→4, bit-identical aug_rng restoration, three NSD test reports.")
    return "\n".join(details)


def gpu_case(dataset):
    class ThreeStepsComplete(Exception):
        pass

    original_forward, original_ema = train.VNetDS.forward, train.update_ema
    original_predict, replace = train.equivariant_teacher_predict, Path.replace
    start = None
    timings = []

    def time_forward(model, *args, **kwargs):
        nonlocal start
        if start is None and torch.is_grad_enabled():
            start = torch.cuda.Event(enable_timing=True)
            start.record()
        return original_forward(model, *args, **kwargs)

    def time_ema(*args):
        nonlocal start
        original_ema(*args)
        end = torch.cuda.Event(enable_timing=True)
        end.record()
        timings.append((start, end))
        start = None

    def verify_rng(*args):
        cpu, cuda = torch.get_rng_state(), torch.cuda.get_rng_state()
        result = original_predict(*args)
        assert_bits_equal(torch.get_rng_state(), cpu)
        assert_bits_equal(torch.cuda.get_rng_state(), cuda)
        return result

    with tempfile.TemporaryDirectory(prefix=f"edbcp_step2_{dataset}_", dir="/tmp") as temporary:
        output = Path(temporary) / "run"
        args = ["--dataset", dataset, "--output_dir", str(output), "--device", "cuda",
                "--train_mode", "strong_bcp_eq", "--eq_views", "4", "--warmup_iterations", "1",
                "--max_iterations", "3", "--val_interval", "0", "--diag_interval", "1",
                "--log_interval", "1", "--checkpoint_interval", "3"]

        def stop_after_three(path, target):
            result = replace(path, target)
            if target == output / "last_checkpoint.pth" and len(timings) == 3:
                raise ThreeStepsComplete
            return result

        with mock.patch.object(train.VNetDS, "forward", time_forward), mock.patch.object(Path, "replace", stop_after_three), \
                mock.patch.multiple(train, update_ema=time_ema, equivariant_teacher_predict=verify_rng):
            try:
                training(args)
            except ThreeStepsComplete:
                pass
            else:
                raise AssertionError("CUDA run did not stop at the third checkpoint")
        torch.cuda.synchronize()
        seconds = [first.elapsed_time(last) / 1000 for first, last in timings]
        assert len(seconds) == 3 and all(math.isfinite(value) and value > 0 for value in seconds)
        checkpoint = load_checkpoint(output / "last_checkpoint.pth")
        assert checkpoint["iteration"] == 3 and checkpoint["cuda_rng"]
        initial = torch.Generator(device="cuda").manual_seed(42).get_state()
        assert not torch.equal(initial, checkpoint["aug_rng"])
        assert tuple(checkpoint["config"]["args"]["patch_size"]) == PATCHES[dataset]
        metrics = rows(output / "training_metrics.csv")
        assert [int(row["iteration"]) for row in metrics] == [1, 2, 3]
        assert [float(row["consistency_weight"]) for row in metrics] == [0, .3, .3]
        assert all(math.isfinite(float(row[key])) for row in metrics
                   for key in ("loss_supervised", "loss_pl", "gradient_norm", "peak_memory_mib"))
        diagnostics = rows(output / "diagnostics.csv")
        debias = rows(output / "debias_metrics.csv")
        assert len(debias) == len(diagnostics) == 3
        for row, probe, metric in zip(debias, diagnostics, metrics, strict=True):
            assert all(math.isfinite(float(row[key])) for key in train.DEBIAS_FIELDS[:-1])
            assert all(0 <= float(row[key]) <= 1 for key in train.DEBIAS_FIELDS[3:-1])
            view0_error = float(row["view0_err_gt_band"])
            assert math.isnan(view0_error) if float(probe["gt_band_fraction"]) == 0 else 0 <= view0_error <= 1
            assert math.isclose(sum(float(row[f"zone{i}_frac"]) for i in (1, 2, 3)), 1, rel_tol=1e-6)
            assert min(float(row[key]) for key in ("hard_ce", "soft_kl")) >= 0
            assert math.isclose(float(row["hard_ce"]) + float(row["soft_kl"]), float(metric["pl_ce"]), rel_tol=1e-6)
        assert any(float(row["disagreement_mean"]) > 0 for row in debias)
        peak = max(float(row["peak_memory_mib"]) for row in metrics)
        assert peak > 0
        jsd = ", ".join(f"{float(row['disagreement_mean']):.6f}" for row in debias)
    patch = "×".join(map(str, PATCHES[dataset]))
    time_list = ", ".join(f"{value:.3f}" for value in seconds)
    return (f"{dataset} {patch}, GPU {os.environ.get('CUDA_VISIBLE_DEVICES', '0')}: peak {peak:.1f} MiB, "
            f"step times {time_list} s (labeled forward through EMA), mean JSD by step {jsd}. "
            "CPU/CUDA RNG isolation, checkpoint, finite losses/gradients and debias logs verified.")


def run_gpu(devices):
    cpu_report = REPORT.read_text().split("\n\n7. ", 1)[0].rstrip()
    if "CPU result: 6/6 PASS" not in cpu_report:
        raise SystemExit("Run the six CPU checks successfully before CUDA smoke")

    def run_one(job):
        dataset, gpu = job
        env = dict(os.environ, CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES=gpu,
                   OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1")
        return subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), "--gpu-case", dataset],
                              cwd=PROJECT, env=env, text=True, capture_output=True)

    outcomes = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(set(devices))) as pool:
        jobs = {pool.submit(run_one, (dataset, gpu)): dataset for dataset, gpu in zip(PATCHES, devices, strict=True)}
        for job in concurrent.futures.as_completed(jobs):
            dataset, outcome = jobs[job], job.result()
            passed = outcome.returncode == 0
            detail = (outcome.stdout.strip() if passed else f"{dataset} failed:\n{outcome.stdout}{outcome.stderr}".rstrip())
            outcomes[dataset] = passed, detail
            print(detail, flush=True)
    passed = all(success for success, _ in outcomes.values())
    details = "\n".join(outcomes[dataset][1] for dataset in PATCHES)
    result = f"7. {'PASS' if passed else 'FAIL'} Three full-size CUDA steps per dataset\n{details}"
    REPORT.write_text(f"{cpu_report}\n\n{result}\n\nResult: {6 + passed}/7 PASS\n")
    print(f"Result: {6 + passed}/7 PASS", flush=True)
    return int(not passed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--gpu-devices", nargs=2, metavar=("LA_GPU", "PANCREAS_GPU"))
    modes.add_argument("--gpu-case", choices=PATCHES, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.gpu_case:
        print(gpu_case(args.gpu_case), flush=True)
        return 0
    if args.gpu_devices:
        return run_gpu(args.gpu_devices)

    torch.set_num_threads(2)
    tests = (("Step 1 regression and backbone digest", step1_regression),
             ("Flip alignment and normalized JSD", flip_alignment),
             ("BN single commit and RNG isolation", bn_and_rng),
             ("Debias gates, soft mixing and joint objective", weights_and_objective),
             ("Hidden unlabeled GT isolation", gt_isolation),
             ("4-step CPU integration and resume", cpu_resume))
    lines = ["Exp_EDBCP Step 2A acceptance", f"SSL29 | {sys.executable} | torch {torch.__version__}"]
    failures = 0
    with tempfile.TemporaryDirectory(prefix="edbcp_step2_cpu_") as temporary:
        for index, (name, test) in enumerate(tests, start=1):
            try:
                detail = test(Path(temporary) / str(index))
                result = f"{index}. PASS {name}\n{detail}"
            except Exception:
                failures += 1
                result = f"{index}. FAIL {name}\n{traceback.format_exc().rstrip()}"
            print(result, flush=True)
            lines.append(result)
    lines.append(f"CPU result: {len(tests) - failures}/6 PASS")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n\n".join(lines) + "\n")
    print(lines[-1], flush=True)
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
