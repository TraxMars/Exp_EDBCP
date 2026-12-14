"""Dispatch the four predeclared Step 1B runs and report a verified complete matrix."""
import csv
from datetime import datetime
import fcntl
import json
import math
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CONTROL = ROOT / "Results_step1b_control"
STATE = CONTROL / "status.json"
DATA = ROOT.parent / "Dataset"
MODES = ("strong_only", "strong_bcp")
DATASETS = {"LA": 8, "Pancreas": 6}
MEMORY_MIB = 0
METRICS = ("dice", "hd95", "asd", "nsd_2")
ENDPOINTS = {"best Student": "test_metrics.json",
             "final Student": "final_student_test_metrics.json",
             "final Teacher": "final_teacher_test_metrics.json"}
DIAGNOSTICS = ("teacher_err_gt_band", "conf_wrong_095", "band_iou")
RESUMED_CHILDREN = {}
TRAIN_ARGS = {
    "device": "cuda", "max_iterations": 15000, "warmup_iterations": 2000,
    "consistency": 0.3, "base_lr": 0.01, "ema_decay": 0.99, "batch_size": 4,
    "labeled_bs": 2, "u_mix_weight": 0.5, "mix_ratio": 0.6666667,
}


def timestamp():
    return datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def save_state(commit, jobs, phase, memory=None):
    tmp = STATE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(dict(updated_at=timestamp(), phase=phase, commit=commit,
                                   memory_mib=MEMORY_MIB, free_mib=memory, jobs=jobs), indent=2) + "\n")
    tmp.replace(STATE)


def manifest_for(job):
    matches = []
    for manifest in sorted(Path(job["root"]).glob("launch_logs/*/manifest.json")):
        for row in json.loads(manifest.read_text()):
            if row["output_dir"] == job["output_dir"]:
                matches.append(dict(row, manifest=str(manifest)))
    running = [entry for entry in matches if live(entry)]
    if len(running) > 1:
        raise RuntimeError(f"Duplicate live processes for {job['output_dir']}")
    return running[0] if running else (matches[-1] if matches else None)


def live(job):
    try:
        arguments = Path(f"/proc/{job['pid']}/cmdline").read_bytes().split(b"\0")
    except FileNotFoundError:
        return False
    return os.fsencode(job["output_dir"]) in arguments and os.fsencode(ROOT / "code/train.py") in arguments


def completed(job, commit):
    output = Path(job["output_dir"])
    try:
        with (output / "training_metrics.csv").open(newline="") as stream:
            last = list(csv.DictReader(stream))[-1]
        config = json.loads((output / "config.json").read_text())
        expected = dict(TRAIN_ARGS, train_mode=job["mode"], dataset=job["dataset"], labelnum=job["labels"], seed=42)
        if any(config["args"][key] != value for key, value in expected.items()) or config["git_commit"] != commit:
            return False
        if int(last["iteration"]) != 15000 or "finished at iteration 15000," not in (output / "log.txt").read_text():
            return False
        for filename in ENDPOINTS.values():
            data = json.loads((output / filename).read_text())
            for table in (data["nms0"] if filename != "test_metrics.json" else data, data["nms1"]):
                if not table["cases"] or not all(math.isfinite(table[key]) for key in METRICS):
                    return False
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        return False
    return True


def gpu_memory():
    text = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free",
                                    "--format=csv,noheader,nounits"], text=True)
    return {int(gpu): int(free) for gpu, free in (line.split(",") for line in text.splitlines())}


def prepare_resume(job, commit):
    import torch

    output = Path(job["output_dir"])
    checkpoint = output / "last_checkpoint.pth"
    state = torch.load(checkpoint, map_location="cpu", weights_only=False, mmap=True)
    config = json.loads((output / "config.json").read_text())
    step = state["iteration"]
    expected = dict(TRAIN_ARGS, train_mode=job["mode"], dataset=job["dataset"],
                    labelnum=job["labels"], seed=42, output_dir=str(output), data_root=str(DATA))
    if (state["config"] != config or config["git_commit"] != commit or not 0 < step <= 15000
            or any(config["args"].get(key) != value for key, value in expected.items())
            or not state["cuda_rng"] or state["aug_rng"].numel() == 0):
        raise RuntimeError(f"Invalid resume checkpoint: {checkpoint}")

    best_path = output / "best_metrics.json"
    best_step = json.loads(best_path.read_text())["iteration"] if best_path.exists() else None
    if best_step is not None and best_step > step and step >= config["args"]["val_start"]:
        raise RuntimeError(f"Best model is newer than the checkpoint and an earlier best cannot be recovered: {output}")

    backup = CONTROL / "resume_archive" / f"{job['mode']}_{job['dataset']}_{datetime.now():%Y%m%d_%H%M%S_%f}"
    backup.mkdir(parents=True)
    for name in ("training_metrics.csv", "diagnostics.csv", "validation_metrics.jsonl"):
        path = output / name
        if not path.exists():
            continue
        shutil.copy2(path, backup / name)
        temporary = path.with_suffix(path.suffix + ".tmp")
        if path.suffix == ".csv":
            with path.open(newline="") as source, temporary.open("w", newline="") as target:
                reader = csv.DictReader(source)
                writer = csv.DictWriter(target, fieldnames=reader.fieldnames)
                writer.writeheader()
                writer.writerows(row for row in reader if int(row["iteration"]) <= step)
        else:
            temporary.write_text("".join(line for line in path.read_text().splitlines(keepends=True)
                                         if line.strip() and json.loads(line)["iteration"] <= step))
        temporary.replace(path)
    if best_step is not None and best_step > step:
        for name in ("best_metrics.json", "best_model.pth"):
            (output / name).rename(backup / name)
    (backup / "resume.json").write_text(json.dumps(dict(checkpoint=str(checkpoint), iteration=step,
                                                        previous_best_iteration=best_step), indent=2) + "\n")
    return checkpoint, step, backup


def launch_resume(job, gpu, commit):
    if live(job):
        raise RuntimeError(f"Training is already running: {job['output_dir']}")
    checkpoint, step, backup = prepare_resume(job, commit)
    log_dir = Path(job["root"]) / "launch_logs" / f"{datetime.now():%Y%m%d_%H%M%S_%f}_resume"
    log_dir.mkdir(parents=True)
    log = log_dir / f"seed_42_{job['dataset']}.log"
    command = [sys.executable, "-u", str(ROOT / "code/train.py"), "--dataset", job["dataset"],
               "--output_dir", job["output_dir"], "--resume", str(checkpoint)]
    environment = dict(os.environ, CUDA_VISIBLE_DEVICES=str(gpu), CUDA_DEVICE_ORDER="PCI_BUS_ID",
                       OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1",
                       PYTHONUNBUFFERED="1")
    with log.open("x") as handle:
        child = subprocess.Popen(command, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=handle,
                                 stderr=subprocess.STDOUT, start_new_session=True, env=environment)
    RESUMED_CHILDREN[child.pid] = child
    manifest = log_dir / "manifest.json"
    entry = dict(dataset=job["dataset"], seed=42, output_dir=job["output_dir"], command=command,
                 gpu=gpu, pid=child.pid, log=str(log), started_at=timestamp(), resume_step=step,
                 resume_archive=str(backup), previous_manifest=job["manifest"])
    temporary = manifest.with_suffix(".json.tmp")
    temporary.write_text(json.dumps([entry], indent=2) + "\n")
    temporary.replace(manifest)
    job.update(entry, manifest=str(manifest), status="running")
    print(f"{timestamp()} {job['mode']} {job['dataset']} resumed at {step} on GPU {gpu}, PID {child.pid}",
          flush=True)


def launch(job, gpu):
    run_root = Path(job["root"])
    while (run_root / "launch_logs" / datetime.now().strftime("%Y%m%d_%H%M%S")).exists():
        time.sleep(0.3)
    command = [
        sys.executable, "-u", str(ROOT / "scripts/launch.py"),
        "--datasets", job["dataset"], "--seeds", "42", "--output_root", str(run_root),
        "--gpus", str(gpu), "--memory_mib", str(MEMORY_MIB), "--max_per_gpu", "1",
        "--poll_seconds", "15", "--settle_seconds", "0", "--", "--data_root", str(DATA),
        "--train_mode", job["mode"],
    ]
    for key, value in TRAIN_ARGS.items():
        command.extend((f"--{key}", str(value)))
    subprocess.run(command, cwd=ROOT, check=True)
    entry = manifest_for(job)
    if entry is None:
        raise RuntimeError(f"Launcher did not record {job['output_dir']}")
    job.update(entry, status="running")
    print(f"{timestamp()} {job['mode']} {job['dataset']} GPU {job['gpu']} PID {job['pid']}", flush=True)


def write_reports(jobs):
    summary = ROOT / "summary"
    for mode in MODES:
        subprocess.run([sys.executable, str(ROOT / "scripts/report.py"),
                        "--root", f"Results_step1_{mode}", "--output", f"summary/step1_{mode}.md"],
                       cwd=ROOT, check=True)
    lines = ["# Step 1B 强基线对比", "", "四组正式训练均到达 15,000 步。以下为 seed 42 的描述性结果。",
             "Dice 与 NSD@2 为百分数，HD95 与 ASD 为体素。", "",
             "| 数据集 | 模式 | 模型 | 后处理 | Dice | HD95 | ASD | NSD@2 |",
             "|---|---|---|---|---:|---:|---:|---:|"]
    diagnostic_lines = ["", "末 5 次验证 Dice 为百分数。诊断列汇总 (10,000, 15,000] 步的有限值中位数。", "",
                        "| 数据集 | 模式 | 末 5 次验证 Dice | teacher_err_gt_band | conf_wrong_095 | band_iou |",
                        "|---|---|---:|---:|---:|---:|"]
    for job in sorted(jobs, key=lambda item: (item["dataset"], item["mode"])):
        output = Path(job["output_dir"])
        for endpoint, filename in ENDPOINTS.items():
            payload = json.loads((output / filename).read_text())
            nms0 = payload if filename == "test_metrics.json" else payload["nms0"]
            for suffix, values in (("nms0", nms0), ("nms1", payload["nms1"])):
                lines.append(f"| {job['dataset']} | {job['mode']} | {endpoint} | {suffix} | "
                             f"{values['dice'] * 100:.2f} | {values['hd95']:.2f} | {values['asd']:.2f} | "
                             f"{values['nsd_2'] * 100:.2f} |")
        validation = [json.loads(line) for line in (output / "validation_metrics.jsonl").read_text().splitlines()]
        last5 = statistics.mean(record["dice"] for record in validation[-5:]) * 100
        with (output / "diagnostics.csv").open(newline="") as handle:
            late = [row for row in csv.DictReader(handle) if 10000 < int(row["iteration"]) <= 15000]
        cells = []
        for field in DIAGNOSTICS:
            values = [float(row[field]) for row in late if row.get(field)]
            finite = [value for value in values if math.isfinite(value)]
            cells.append(f"{statistics.median(finite):.4f}" if finite else "—")
        diagnostic_lines.append(f"| {job['dataset']} | {job['mode']} | {last5:.2f} | " + " | ".join(cells) + " |")
    lines += diagnostic_lines
    lines += ["", "既有 MT_DS_DICE 同 seed 42 对照的 best/末 5 次验证 Dice 分别为 LA 89.20%/88.14%、"
              "Pancreas 80.49%/78.12%。详见 [预设计划](../STEP1B_PLAN.md)。"]
    temporary = summary / "step1_comparison.md.tmp"
    temporary.write_text("\n".join(lines) + "\n")
    temporary.replace(summary / "step1_comparison.md")


def main():
    lock = (CONTROL / "supervisor.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    smoke = json.loads((CONTROL / "smoke_metrics.json").read_text())
    assert all(smoke[dataset]["status"] == "passed" for dataset in DATASETS)
    assert "Result: 6/6 PASS" in (ROOT / "tests/outputs/step1_acceptance.txt").read_text()
    assert not git("status", "--porcelain")
    commit = git("rev-parse", "HEAD")
    jobs = []
    for mode in MODES:
        run_root = ROOT / f"Results_step1_{mode}"
        for dataset, labels in DATASETS.items():
            output = run_root / f"seed_42/{dataset}_{labels}l"
            job = dict(mode=mode, dataset=dataset, labels=labels, root=str(run_root),
                       output_dir=str(output), status="pending")
            entry = manifest_for(job)
            if entry:
                job.update(entry, status="running")
                if not live(job) and not completed(job, commit) and (output / "last_checkpoint.pth").is_file():
                    job.update(status="pending", resume_requested=True)
            elif output.exists():
                raise RuntimeError(f"Refusing to overwrite an existing run: {output}")
            jobs.append(job)
    save_state(commit, jobs, "dispatching")
    while True:
        for job in jobs:
            if job["status"] == "running" and not live(job):
                job["status"] = "finished" if completed(job, commit) else "failed"
                process = RESUMED_CHILDREN.pop(job["pid"], None)
                if process is not None:
                    job["exit_code"] = process.poll()
                print(f"{timestamp()} {job['mode']} {job['dataset']} {job['status']}", flush=True)
        if all(job["status"] == "finished" for job in jobs):
            save_state(commit, jobs, "reporting")
            write_reports(jobs)
            save_state(commit, jobs, "reported")
            return 0
        pending = [job for job in jobs if job["status"] == "pending"]
        occupied = {job["gpu"] for job in jobs if job["status"] == "running"}
        if not pending and not occupied:
            save_state(commit, jobs, "failed")
            return 1
        free = gpu_memory()
        candidates = sorted((gpu for gpu in free if gpu not in occupied and free[gpu] >= MEMORY_MIB),
                            key=free.get, reverse=True)
        if pending and candidates:
            job = pending[0]
            if job.pop("resume_requested", False):
                launch_resume(job, candidates[0], commit)
            else:
                launch(job, candidates[0])
            save_state(commit, jobs, "dispatching", free)
            continue
        save_state(commit, jobs, "waiting_for_gpu" if pending else "training", free)
        time.sleep(15)


if __name__ == "__main__":
    raise SystemExit(main())
