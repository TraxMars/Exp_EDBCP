# Exp_EDBCP 状态

最近核验：2026-12-29（Asia/Shanghai）。本项目当前没有未完成的正式训练矩阵。

## 正式训练状态

| 阶段 | 运行数 | 核验状态 |
|---|---:|---|
| Step 1B | 4/4 | 控制器 `reported`；四组均完成 |
| Step 2B | 6/6 | 控制器 `complete`；均完成 15,000 步 |
| Step 3 | 4/4 | 控制器 `complete`；均完成 15,000 步 |
| Step 4 恢复与扩展矩阵 | 12/12 | 控制器 `complete`；均完成 15,000 步 |

Step 4 的 12 组由以下任务组成：`strong_bcp` 与 `id4_rand` 分别补跑 seed 500、1337，在 LA 和 Pancreas 上各 8 组；`id4_soft` 与 `id4_dual_bcp` 使用 seed 42，在两个数据集上各 4 组。结合 Step 1B/Step 3 已完成的 seed 42，`strong_bcp` 和 `id4_rand` 现在各有三个 seed；`id4_soft` 和 `id4_dual_bcp` 仍是单 seed 描述性比较。

## 产物核验

- 共核对 26 个正式训练输出目录；训练日志与 `training_metrics.csv` 均到达第 15,000 步。
- 每个输出目录都有 `best_metrics.json`、`test_metrics.json`、`final_student_test_metrics.json` 和 `final_teacher_test_metrics.json`，文件均可解析。
- Step 4 控制器记录在 `Results_step4_control/status.json`；多 seed 对照在 `summary/multiseed_comparison.md`、`summary/multiseed_id4_rand.md` 和 `summary/multiseed_strong_bcp.md`。Step 4 单 seed 结果见 `summary/step4_comparison.md`、`summary/step4_id4_soft.md` 和 `summary/step4_id4_dual_bcp.md`。
- 本次进程检查未发现指向 `Exp_EDBCP` 的运行中训练任务。

## 结果解释

best Student、test nms0 Dice 的三 seed 均值为：LA 上 `strong_bcp` 90.26 ± 0.32%、`id4_rand` 90.36 ± 0.09%；Pancreas 上分别为 82.42 ± 0.33% 和 82.62 ± 0.25%。这两个方法的均值差较小，当前报告只支持描述性比较。`id4_soft` 和 `id4_dual_bcp` 的 seed 42 结果不能作为多 seed 方法优势结论。LA/Pancreas 仍沿用 test.list 选模并报告 best 的协议。
