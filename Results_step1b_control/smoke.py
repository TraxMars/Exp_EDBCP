import csv
from functools import partial
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

import torch

ROOT = Path.cwd()
CONTROL = ROOT / "Results_step1b_control"
DATA = ROOT.parent / "Dataset"
SPECS = {"LA": (8, [112, 112, 80]), "Pancreas": (6, [96, 96, 96])}
environment = dict(os.environ, CUDA_DEVICE_ORDER="PCI_BUS_ID", OMP_NUM_THREADS="4",
                   MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1", PYTHONUNBUFFERED="1")


def available_gpus():
    output = subprocess.check_output(
        ["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
    return sorted([(int(index), int(free)) for index, free in
                   (line.split(",") for line in output.splitlines()) if int(free) >= 9000],
                  key=lambda item: item[1], reverse=True)


def verify(output, expected_patch):
    config = json.loads((output / "config.json").read_text())["args"]
    assert config["device"] == "cuda" and config["train_mode"] == "strong_bcp"
    assert config["patch_size"] == expected_patch and config["warmup_iterations"] == 1
    with (output / "training_metrics.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert [int(row["iteration"]) for row in rows] == [1, 2, 3]
    assert all(math.isfinite(float(row[key])) for row in rows
               for key in ("loss_supervised", "loss_pl", "gradient_norm", "peak_memory_mib"))
    assert [float(row["consistency_weight"]) for row in rows] == [0., .3, .3]
    checkpoint = torch.load(output / "last_checkpoint.pth", map_location="cpu", weights_only=False)
    assert checkpoint["iteration"] == 3 and checkpoint["aug_rng"].numel() > 0 and checkpoint["cuda_rng"]
    for name in ("student", "teacher"):
        assert checkpoint[name] and all(torch.isfinite(value).all() for value in checkpoint[name].values())
    assert any(not torch.equal(value, checkpoint["teacher"][key])
               for key, value in checkpoint["student"].items() if value.is_floating_point())
    peak = max(float(row["peak_memory_mib"]) for row in rows)
    assert peak > 0
    return peak


def main():
    torch.set_num_threads(2)
    logs = Path(tempfile.mkdtemp(prefix="smoke_logs_", dir=CONTROL))
    results = {}
    pending = list(SPECS)
    active = {}
    with tempfile.TemporaryDirectory(prefix="edbcp_gpu_smoke_") as temporary:
        while pending or active:
            for dataset, (process, handle, gpu, output) in list(active.items()):
                code = process.poll()
                if code is None:
                    continue
                handle.close()
                del active[dataset]
                if code != 0:
                    print(f"{dataset} smoke failed on GPU {gpu} with exit code {code}", flush=True)
                    results[dataset] = {"status": "failed", "gpu": gpu, "exit_code": code}
                    continue
                peak = verify(output, SPECS[dataset][1])
                results[dataset] = {"status": "passed", "gpu": gpu, "patch_size": SPECS[dataset][1],
                                    "iterations": 3, "peak_memory_mib": peak, "test_case_limit": 1,
                                    "log": str(logs / f"smoke_{dataset}.log")}
                print(f"{dataset} smoke PASS on GPU {gpu}, peak CUDA allocated {peak:.1f} MiB", flush=True)
            occupied = {job[2] for job in active.values()}
            if pending:
                for gpu, free in available_gpus():
                    if gpu in occupied or not pending:
                        continue
                    dataset = pending.pop(0)
                    output = Path(temporary) / dataset
                    command = [
                        sys.executable, "-B", "-u", str(Path(__file__).resolve()), "--train-smoke", "--dataset", dataset,
                        "--data_root", str(DATA), "--output_dir", str(output), "--labelnum",
                        str(SPECS[dataset][0]), "--device", "cuda", "--train_mode", "strong_bcp",
                        "--warmup_iterations", "1", "--max_iterations", "3", "--val_interval", "0",
                        "--log_interval", "1", "--diag_interval", "1", "--checkpoint_interval", "3",
                    ]
                    handle = (logs / f"smoke_{dataset}.log").open("x")
                    process = subprocess.Popen(command, stdin=subprocess.DEVNULL,
                                               stdout=handle, stderr=subprocess.STDOUT,
                                               env=dict(environment, CUDA_VISIBLE_DEVICES=str(gpu)))
                    active[dataset] = (process, handle, gpu, output)
                    print(f"{dataset} smoke initializing on GPU {gpu} ({free} MiB free), PID {process.pid}", flush=True)
            if pending or active:
                time.sleep(5)
    temporary_metrics = CONTROL / "smoke_metrics.json.tmp"
    temporary_metrics.write_text(json.dumps(results, indent=2) + "\n")
    temporary_metrics.replace(CONTROL / "smoke_metrics.json")
    return 0 if len(results) == 2 and all(item["status"] == "passed" for item in results.values()) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--train-smoke"]:
        sys.argv.pop(1)
        sys.path.insert(0, str(ROOT / "code"))
        import train

        train.evaluate = partial(train.evaluate, case_limit=1)
        train.train(train.arguments())
        raise SystemExit(0)
    raise SystemExit(main())
