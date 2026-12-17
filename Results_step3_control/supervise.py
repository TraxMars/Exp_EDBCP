"""Dispatch and verify the four Step 3 runs from their pinned Git checkout."""
import argparse
import csv
from datetime import datetime
import fcntl
import json
import math
import os
from pathlib import Path
import socket
import statistics
import subprocess
import sys
import time
from zoneinfo import ZoneInfo


CONTROL = Path(__file__).resolve().parent
ROOT = CONTROL.parent
CHECKOUT = ROOT
STATUS = CONTROL / "status.json"
SHA = (CONTROL / "commit.txt").read_text().strip()
DATA = ROOT.parent / "Dataset"
MEMORY_MIB = 9000
DATASETS = {"LA": 8, "Pancreas": 6}
MODES = {
    "id4_rand": dict(train_mode="strong_bcp_id4", id_views=4),
    "id4_guided": dict(train_mode="strong_edbcp_id4", id_views=4),
}
DEFAULTS = dict(device="cuda", max_iterations=15000, warmup_iterations=2000, consistency=0.3,
                base_lr=0.01, ema_decay=0.99, batch_size=4, labeled_bs=2, u_mix_weight=0.5,
                mix_ratio=0.6666667, id_contrast=0.1, id_offset=0.05, id_noise=0.03)
ENDPOINTS = {"best Student": "test_metrics.json", "final Student": "final_student_test_metrics.json",
             "final Teacher": "final_teacher_test_metrics.json"}
METRICS = {"Dice (%)": ("dice", 100), "HD95 (体素)": ("hd95", 1),
           "ASD (体素)": ("asd", 1), "NSD@2 (%)": ("nsd_2", 100)}
PROBES = ("teacher_err_gt_band", "view0_err_gt_band", "conf_wrong_095", "band_iou",
          "band_disagreement_mean", "guided_l_fg_cov", "guided_u_dst_jsd_ratio",
          "guided_u_src_fg_cov", "guided_u_src_jsd_ratio")
ORACLE_FIELDS = {"teacher_err_gt_band", "conf_wrong_095", "band_iou"}


def now():
    return datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")


def read_json(path):
    return json.loads(path.read_text())


def write_json(path, value):
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def by_iteration(rows):
    deduplicated = {int(row["iteration"]): row for row in rows}
    return [deduplicated[step] for step in sorted(deduplicated)]


def read_csv(path):
    if not path.is_file():
        return []
    with path.open(newline="") as handle:
        return by_iteration(csv.DictReader(handle))


def preflight():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=CHECKOUT, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=CHECKOUT, text=True)
    if head != SHA or dirty:
        raise RuntimeError(f"Expected a clean checkout at {SHA}, found {head}\n{dirty}")
    if "Result: 7/7 PASS" not in (CHECKOUT / "tests/outputs/step3_acceptance.txt").read_text():
        raise RuntimeError("Pinned checkout is missing the passing acceptance record")


def matrix():
    jobs = []
    for variant in MODES:
        run_root = ROOT / f"Results_step3_{variant}"
        for dataset, labels in DATASETS.items():
            output = run_root / "seed_42" / f"{dataset}_{labels}l"
            jobs.append(dict(variant=variant, dataset=dataset, labels=labels, root=str(run_root),
                             output_dir=str(output), status="queued", iteration=0, attempts=[]))
    return jobs


def expected_args(job):
    return DEFAULTS | MODES[job["variant"]] | dict(
        dataset=job["dataset"], labelnum=job["labels"], seed=42, data_root=str(DATA), output_dir=job["output_dir"])


def checked_config(job, config):
    expected = expected_args(job)
    if config.get("git_commit") != SHA or any(config["args"].get(key) != value for key, value in expected.items()):
        diff = {key: (value, config["args"].get(key)) for key, value in expected.items()
                if config["args"].get(key) != value}
        raise RuntimeError(f"Run configuration does not match pinned matrix: {job['output_dir']} {diff}")


def launcher_args(job, gpu=None):
    command = [sys.executable, "-B", str(CHECKOUT / "scripts/launch.py"), "--datasets", job["dataset"],
               "--seeds", "42", "--output_root", job["root"], "--memory_mib", str(MEMORY_MIB),
               "--max_per_gpu", "1"]
    if gpu is None:
        command.append("--dry_run")
    else:
        command += ["--gpus", str(gpu), "--poll_seconds", "5", "--settle_seconds", "0"]
    command += ["--", "--data_root", str(DATA)]
    for key, value in MODES[job["variant"]].items():
        command += [f"--{key}", str(value)]
    return command


def gpu_memory():
    result = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free",
                                      "--format=csv,noheader,nounits"], text=True, timeout=15)
    return {int(gpu): int(memory) for gpu, memory in (line.split(",") for line in result.splitlines())}


def manifests(job):
    for path in sorted(Path(job["root"]).glob("launch_logs/*/manifest.json")):
        for row in read_json(path):
            if row["output_dir"] == job["output_dir"] and "pid" in row:
                yield dict(row, manifest=str(path))


def alive(job, attempt):
    try:
        command = Path(f"/proc/{attempt['pid']}/cmdline").read_bytes().split(b"\0")
    except FileNotFoundError:
        return False
    return (os.fsencode(CHECKOUT / "code/train.py") in command
            and os.fsencode(job["output_dir"]) in command)


def dispatch_new(job, gpu):
    while (Path(job["root"]) / "launch_logs" / datetime.now().strftime("%Y%m%d_%H%M%S")).exists():
        time.sleep(0.2)
    previous = {entry["manifest"] for entry in manifests(job)}
    command = launcher_args(job, gpu)
    # The launcher rechecks memory for the designated GPU immediately before its fork.
    try:
        process = subprocess.run(command, cwd=CHECKOUT, timeout=45, check=False)
    except subprocess.TimeoutExpired:
        process = None
    new = [entry for entry in manifests(job) if entry["manifest"] not in previous]
    if len(new) == 1:
        return new[0]
    if process is None and not new:
        return None
    raise RuntimeError(f"Launcher failed to provide a unique manifest for {job['output_dir']}")


def dispatch_resume(job, gpu):
    import torch

    output = Path(job["output_dir"])
    checkpoint = output / "last_checkpoint.pth"
    state = torch.load(checkpoint, map_location="cpu", weights_only=False)
    checked_config(job, state["config"])
    step = int(state["iteration"])
    del state
    if gpu_memory().get(gpu, 0) < MEMORY_MIB:
        return None
    log = CONTROL / f"{job['variant']}_{job['dataset']}_resume_{len(job['attempts'])}.log"
    command = [sys.executable, "-B", "-u", str(CHECKOUT / "code/train.py"), "--dataset", job["dataset"],
               "--output_dir", str(output), "--resume", str(checkpoint)]
    environment = dict(os.environ, CUDA_VISIBLE_DEVICES=str(gpu), OMP_NUM_THREADS="4", MKL_NUM_THREADS="4",
                       OPENBLAS_NUM_THREADS="1", PYTHONUNBUFFERED="1")
    with log.open("x") as handle:
        process = subprocess.Popen(command, cwd=CHECKOUT, stdin=subprocess.DEVNULL, stdout=handle,
                                   stderr=subprocess.STDOUT, start_new_session=True, env=environment)
    return dict(command=command, gpu=gpu, pid=process.pid, log=str(log), started_at=now(), checkpoint_step=step)


def test_tables(output):
    for model, filename in ENDPOINTS.items():
        data = read_json(output / filename)
        yield model, "nms0", data if model == "best Student" else data["nms0"]
        yield model, "nms1", data["nms1"]


def complete(job):
    output = Path(job["output_dir"])
    try:
        checked_config(job, read_json(output / "config.json"))
        for filename in ("training_metrics.csv", "diagnostics.csv", "debias_metrics.csv"):
            rows = read_csv(output / filename)
            if not rows or int(rows[-1]["iteration"]) != 15000:
                return False
        if "finished at iteration 15000," not in (output / "log.txt").read_text():
            return False
        for _, _, table in test_tables(output):
            if not table["cases"] or len(table["per_case"]) != table["cases"]:
                return False
            if not all(math.isfinite(table[key]) for key, _ in METRICS.values()):
                return False
    except (OSError, ValueError, KeyError, TypeError):
        return False
    return True


def validation_summary(output):
    validation = by_iteration(json.loads(line) for line in (output / "validation_metrics.jsonl").read_text().splitlines()
                              if line.strip())
    if len(validation) < 5 or int(validation[-1]["iteration"]) != 15000:
        raise ValueError(f"Truncated validation results at {output}")
    best = read_json(output / "best_metrics.json")
    return statistics.mean(row["dice"] for row in validation[-5:]) * 100, int(best["iteration"])


def medians(output):
    selections = []
    for filename in ("diagnostics.csv", "debias_metrics.csv"):
        selections.append([row for row in read_csv(output / filename) if 10000 < int(row["iteration"]) <= 15000])
    results = {}
    for key in PROBES:
        rows = selections[0] if key in ORACLE_FIELDS else selections[1]
        values = [float(row[key]) for row in rows if row.get(key)]
        finite = [value for value in values if math.isfinite(value)]
        results[key] = f"{statistics.median(finite):.4f}" if finite else "—"
    return results


def comparison(jobs):
    lines = ["# Step 3 单 seed 42 筛选结果", "",
             "每个配置和数据集各运行一次。下表记录观测值，供同一 seed 下描述性比较。", "",
             f"Step 3 提交为 `{SHA}`。Step 1B strong_bcp 来自同项目的既有 seed 42 结果。", ""]
    for dataset, labels in DATASETS.items():
        run_name = f"{dataset}_{labels}l"
        outputs = {"Step 1B strong_bcp": ROOT / "Results_step1_strong_bcp" / "seed_42" / run_name}
        names = {"id4_rand": "路线 B id4_rand", "id4_guided": "路线 A id4_guided"}
        outputs.update((names[job["variant"]], Path(job["output_dir"])) for job in jobs if job["dataset"] == dataset)
        parsed = [{(model, nms): table for model, nms, table in test_tables(output)} for output in outputs.values()]
        headings = " | ".join(outputs)
        lines += [f"## {dataset} {labels}L", "", f"| 模型 | 后处理 | 指标 | {headings} |",
                  "|---|---|---|" + "---:|" * len(outputs)]
        for model in ENDPOINTS:
            for nms in ("nms0", "nms1"):
                for label, (metric, scale) in METRICS.items():
                    values = " | ".join(f"{run[model, nms][metric] * scale:.2f}" for run in parsed)
                    lines.append(f"| {model} | {nms} | {label} | {values} |")
        validation = [validation_summary(output) for output in outputs.values()]
        last5 = " | ".join(f"{last:.2f}" for last, _ in validation)
        best_step = " | ".join(str(step) for _, step in validation)
        lines += [f"| 验证 | — | 末 5 次 Dice (%) | {last5} |",
                  f"| 验证 | — | best @iter | {best_step} |", "",
                  "### 机制诊断 (10,000, 15,000] 步中位数", "",
                  f"| 指标 | {headings} |", "|---|" + "---:|" * len(outputs)]
        summaries = [medians(output) for output in outputs.values()]
        for key in PROBES:
            lines.append(f"| {key} | " + " | ".join(run[key] for run in summaries) + " |")
        lines += ["", "— 表示日志中无该字段或该训练阶段无有限值。", ""]
    return "\n".join(lines)


def write_reports(jobs):
    if len(jobs) != 4 or not all(complete(job) for job in jobs):
        raise RuntimeError("All four runs must pass completion checks before writing reports")
    text = comparison(jobs)
    summary = ROOT / "summary"
    summary.mkdir(exist_ok=True)
    for variant in MODES:
        subprocess.run([sys.executable, "-B", str(CHECKOUT / "scripts/report.py"), "--root",
                        str(ROOT / f"Results_step3_{variant}"), "--output", str(summary / f"step3_{variant}.md")],
                       cwd=CHECKOUT, check=True)
    temporary = summary / "step3_comparison.md.tmp"
    temporary.write_text(text + "\n")
    temporary.replace(summary / "step3_comparison.md")


def record(jobs, phase, free=None):
    write_json(STATUS, dict(updated_at=now(), phase=phase, commit=SHA, checkout=str(CHECKOUT),
                            hostname=socket.gethostname(), controller_pid=os.getpid(), memory_mib=MEMORY_MIB,
                            free_mib=free, jobs=jobs))


def recover(job):
    output = Path(job["output_dir"])
    if (output / "last_checkpoint.pth").is_file():
        job["status"] = "queued_resume"
    else:
        if output.exists():
            archive = CONTROL / "interrupted" / job["variant"] / job["dataset"] / str(len(job["attempts"]))
            archive.parent.mkdir(parents=True, exist_ok=True)
            output.rename(archive)
            job["attempts"][-1]["partial_output"] = str(archive)
        job["status"] = "queued"


def refresh(job):
    if job["status"] not in {"running", "testing"}:
        return
    output = Path(job["output_dir"])
    attempt = job["attempts"][-1]
    try:
        rows = read_csv(output / "training_metrics.csv")
    except (OSError, ValueError):
        rows = []
    if rows:
        job["iteration"] = int(rows[-1]["iteration"])
    if alive(job, attempt):
        job["status"] = "testing" if job["iteration"] == 15000 else "running"
        return
    attempt.update(ended_at=now(), last_logged_step=job["iteration"])
    if complete(job):
        job["status"] = "complete"
        return

    log = Path(attempt["log"])
    tail = "\n".join(log.read_text(errors="replace").splitlines()[-18:]) if log.is_file() else ""
    attempt.update(interrupted=True, error_tail=tail)
    if len(job["attempts"]) >= 4 and job["attempts"][-2].get("last_logged_step") == job["iteration"]:
        job["status"] = "needs_attention"
    elif "Traceback (most recent call last)" in tail and not any(
            message in tail.lower() for message in ("out of memory", "killed", "cuda error", "input/output error")):
        job["status"] = "needs_attention"
    else:
        recover(job)


def supervise():
    preflight()
    jobs = matrix()
    if STATUS.is_file():
        last = read_json(STATUS)
        if last["commit"] != SHA:
            raise RuntimeError("Existing Step 3 state points to another commit")
        if last["hostname"] != socket.gethostname():
            raise RuntimeError(f"Step 3 state belongs to a different GPU host: {last['hostname']}")
        saved = {job["output_dir"]: job for job in last["jobs"]}
        for job in jobs:
            live_state = saved[job["output_dir"]]
            job.update(status=live_state["status"], iteration=live_state["iteration"], attempts=live_state["attempts"])
    for job in jobs:
        known_pids = {attempt["pid"] for attempt in job["attempts"]}
        for attempt in manifests(job):
            if attempt["pid"] not in known_pids:
                job["attempts"].append(attempt)
                job["status"] = "running"
        if not job["attempts"] and Path(job["output_dir"]).exists():
            raise RuntimeError(f"No launcher manifest covers existing directory {job['output_dir']}")

    record(jobs, "dispatching")
    while True:
        for job in jobs:
            refresh(job)
        if all(job["status"] == "complete" for job in jobs):
            record(jobs, "writing_reports")
            write_reports(jobs)
            record(jobs, "complete")
            return
        waiting = [job for job in jobs if job["status"] in {"queued", "queued_resume"}]
        busy = {job["attempts"][-1]["gpu"] for job in jobs if job["status"] in {"running", "testing"}}
        if not waiting and not busy:
            record(jobs, "needs_attention")
            return
        try:
            free = gpu_memory()
        except (subprocess.SubprocessError, OSError, ValueError) as error:
            print(f"{now()} GPU query failed, will retry: {error}", flush=True)
            record(jobs, "waiting_for_gpu_query")
            time.sleep(30)
            continue
        choices = sorted((gpu for gpu, memory in free.items() if gpu not in busy and memory >= MEMORY_MIB),
                         key=free.get, reverse=True)
        if waiting and choices:
            job, gpu = waiting[0], choices[0]
            preflight()
            attempt = dispatch_resume(job, gpu) if job["status"] == "queued_resume" else dispatch_new(job, gpu)
            if attempt:
                attempt["free_mib_before_launch"] = free[gpu]
                job["attempts"].append(attempt)
                job["status"] = "running"
                record(jobs, "dispatching", free)
                print(f"{now()} {job['variant']} {job['dataset']} GPU {gpu} PID {attempt['pid']}", flush=True)
                continue
        record(jobs, "waiting_for_gpu" if waiting else "training", free)
        time.sleep(30)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        preflight()
        for job in matrix():
            subprocess.run(launcher_args(job), cwd=CHECKOUT, check=True)
        return
    with (CONTROL / "supervisor.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        supervise()


if __name__ == "__main__":
    main()
