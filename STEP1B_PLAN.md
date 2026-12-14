# Step 1B · 单 seed 强基线建标

本轮使用 SSL29 和 `/aita_data/home/aita_duanxuelong/Dataset`。四组均为 seed 42、15,000 步。组 A 使用 `strong_only`，组 B 使用 `strong_bcp`。

| 组别 | 数据集 | 标注例数 | 输出根目录 |
|---|---|---:|---|
| A | LA | 8 | `Results_step1_strong_only/` |
| A | Pancreas | 6 | `Results_step1_strong_only/` |
| B | LA | 8 | `Results_step1_strong_bcp/` |
| B | Pancreas | 6 | `Results_step1_strong_bcp/` |

共享设置为 `warmup_iterations=2000`、`consistency=0.3`、`base_lr=0.01`、`ema_decay=0.99`、`batch_size=4`、`labeled_bs=2`、`u_mix_weight=0.5`、`mix_ratio=0.6666667`。每张卡最多运行一组本轮任务，派发前要求至少 9,000 MiB 空闲显存。

启动前重跑 Step 1A 的 6 项自检。用 `strong_bcp` 在 LA 默认 112×112×80 和 Pancreas 默认 96×96×96 上分别冒烟 3 步，warmup 为 1 步。记录 CUDA RNG、前向与反向、EMA、checkpoint、有限损失与梯度和峰值显存。冒烟产物与正式输出分开。

## 预设观测

| 同 seed 42 的既有 MT_DS_DICE 对照 | best Dice | 末 5 次验证 Dice |
|---|---:|---:|
| LA | 89.20% | 88.14% |
| Pancreas | 80.49% | 78.12% |

同时比较 `best_model`（验证选出的 Student）、`final_student`（15k 固定终点）、`final_teacher`（15k EMA 终点）的 nms0 和 nms1 Dice、HD95、ASD、NSD@2（容差 2 体素）。额外记录末 5 次验证 Dice，以及 `diagnostics.csv` 内 `teacher_err_gt_band`、`conf_wrong_095`、`band_iou` 的分阶段中位数。按数据集比较 strong_only 和 strong_bcp，并保留单 seed 的描述性口径。

四组均到达 15,000 步，并核验 `test_metrics.json`、`final_student_test_metrics.json`、`final_teacher_test_metrics.json` 后，生成对应 `summary/step1_strong_only.md`、`summary/step1_strong_bcp.md` 和对比表。
