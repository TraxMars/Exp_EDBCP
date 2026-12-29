"""Run CPU checks, then use --gpu INDEX for four sequential CUDA smoke runs."""
import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

import torch
import torch.nn.functional as F

import verify_step3 as prior
from verify_step1 import assert_bits_equal, make_la, run_args, training
from verify_step2 import step1_regression
import train
from objectives import weighted_deep_soft_ce_dice
from perturb_mix import mix_soft_targets

MODES = ("strong_bcp_id4_soft", "strong_bcp_id4_dual")
REPORT = prior.PROJECT / "tests/outputs/step4_acceptance.txt"
CONTROL = prior.PROJECT / "Results_step4_control"


def soft_loss(_):
    fg = torch.tensor([.99, .60, .01])[torch.arange(512).reshape(1, 8, 8, 8) % 3]
    target = torch.stack([1 - fg, fg], 1)
    outputs = [F.avg_pool3d(target, k).log().requires_grad_() for k in (8, 4, 2, 1)]
    weights = torch.ones_like(fg)
    _, ce, dice = weighted_deep_soft_ce_dice(outputs, target, weights)
    maxima = [max(g.abs().max().item() for g in torch.autograd.grad(term, outputs, retain_graph=True))
              for term in (ce, dice)]
    assert abs(dice.item()) < 1e-6 and max(maxima) < 1e-6

    def snapshot(t):
        terms = weighted_deep_soft_ce_dice(outputs, t, weights)
        return (*terms, *torch.autograd.grad(terms[0], outputs))

    weights[..., ::3] = 0
    changed = torch.where(weights[:, None] == 0, target.flip(1), target)
    for a, b in zip(snapshot(target), snapshot(changed), strict=True):
        assert_bits_equal(a, b)
    weights.zero_()
    assert all(not x.count_nonzero() for x in snapshot(target))
    return f"Dice={dice.item():.3g}, max CE/Dice gradients={maxima}, masked change and zero-weight outputs=0."


def alignment(_):
    labels = torch.randint(2, (2, 8, 8, 8))
    probs = torch.randn(2, 2, 8, 8, 8, requires_grad=True).softmax(1)
    masks = torch.zeros_like(labels)
    masks[:, 1:5, 2:6, 3:7] = 1
    mixed = mix_soft_targets(labels, probs, masks)
    assert not mixed.requires_grad
    torch.testing.assert_close(mixed.sum(1), torch.ones_like(labels).float(), atol=1e-7, rtol=1e-7)
    use_l = masks.bool()
    use_l[1].logical_not_()
    got = mixed.movedim(1, -1)
    assert_bits_equal(got[use_l], F.one_hot(labels, 2).float()[use_l])
    assert_bits_equal(got[~use_l], probs.movedim(1, -1)[~use_l])
    return "Exact labeled one-hot and detached Teacher probabilities, normalized channels."


def dual(work):
    make_la(work / "data", 16)
    masks, inputs = [], []
    mix, forward = train.build_bidirectional_mix, train.VNetDS.forward

    def capture(*args):
        result = mix(*args)
        masks.append(result[-1])
        return result

    def observe(model, image, **kw):
        if torch.is_grad_enabled():
            inputs.append(image.clone())
        return forward(model, image, **kw)

    with mock.patch.object(train, "id_teacher_predict", wraps=train.id_teacher_predict) as predict, \
            mock.patch.object(train, "build_bidirectional_mix", capture), \
            mock.patch.object(train.VNetDS, "forward", observe):
        training([*run_args(work / "data", work / "out", 16, 1, warmup=0), "--train_mode", MODES[1]])
    assert predict.call_count == 1 and len(masks) == 2 and not torch.equal(*masks)
    assert [len(x) for x in inputs] == [2, 2, 2] and not torch.equal(*inputs[1:])
    return "One consensus call, distinct masks and strong inputs, Student batch sizes 2/2/2."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpu")
    parser.add_argument("--case", nargs=2, help=argparse.SUPPRESS)
    args = parser.parse_args()
    CONTROL.mkdir(exist_ok=True)
    if args.case:
        mode, dataset = args.case
        minimum = 12000 if mode == MODES[1] else 9500
        while True:
            info = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free",
                                            "--format=csv,noheader,nounits"], text=True)
            cards = [(int(free), index) for index, free in (line.split(",") for line in info.splitlines())
                     if args.gpu in ("auto", index) and int(free) >= minimum]
            if cards:
                break
            time.sleep(20)
        os.environ["CUDA_VISIBLE_DEVICES"] = max(cards)[1]
        print(mode, prior.gpu_case(dataset, mode, CONTROL).splitlines()[0])
        return
    torch.set_num_threads(2)
    torch.manual_seed(42)
    marker = "CPU result: 6/6 PASS"
    if args.gpu is None:
        tests = (step1_regression, soft_loss, alignment, dual,
                 lambda w: prior.isolation(w, MODES), lambda w: prior.resume(w, MODES))
        REPORT.parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=CONTROL) as tmp, REPORT.open("w") as stream:
            print("Exp_EDBCP Step 4 acceptance", file=stream)
            for i, test in enumerate(tests, 1):
                line = f"{i}. PASS {test(Path(tmp) / str(i))}"
                print(line, flush=True)
                print(line, file=stream, flush=True)
            print(marker, file=stream)
        return
    cpu = REPORT.read_text().split(marker)[0] + marker
    assert marker in REPORT.read_text()
    lines = [cpu, "7. PASS Full-size CUDA smoke, warmup=1"]
    for mode in MODES:
        for dataset in prior.PATCHES:
            env = dict(os.environ, CUDA_DEVICE_ORDER="PCI_BUS_ID",
                       OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
            detail = subprocess.check_output([sys.executable, "-B", __file__, "--gpu", args.gpu, "--case", mode, dataset],
                                             text=True, env=env).strip()
            lines.append(detail)
            print(detail, flush=True)
    lines.extend(["Finite losses/gradients, CPU/CUDA RNG isolation and checkpoint verified.", "Result: 7/7 PASS"])
    REPORT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
