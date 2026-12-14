# Step 1B 强基线对比

四组正式训练均到达 15,000 步。以下为 seed 42 的描述性结果。
Dice 与 NSD@2 为百分数，HD95 与 ASD 为体素。

| 数据集 | 模式 | 模型 | 后处理 | Dice | HD95 | ASD | NSD@2 |
|---|---|---|---|---:|---:|---:|---:|
| LA | strong_bcp | best Student | nms0 | 90.55 | 7.24 | 2.24 | 78.28 |
| LA | strong_bcp | best Student | nms1 | 90.89 | 5.57 | 1.60 | 79.57 |
| LA | strong_bcp | final Student | nms0 | 89.90 | 11.97 | 3.37 | 76.31 |
| LA | strong_bcp | final Student | nms1 | 90.81 | 5.83 | 1.71 | 79.01 |
| LA | strong_bcp | final Teacher | nms0 | 90.15 | 8.66 | 2.55 | 77.36 |
| LA | strong_bcp | final Teacher | nms1 | 90.56 | 6.66 | 1.86 | 78.70 |
| LA | strong_only | best Student | nms0 | 90.08 | 6.30 | 1.88 | 76.20 |
| LA | strong_only | best Student | nms1 | 90.13 | 6.38 | 1.67 | 76.45 |
| LA | strong_only | final Student | nms0 | 90.05 | 6.24 | 1.89 | 76.18 |
| LA | strong_only | final Student | nms1 | 90.09 | 6.34 | 1.69 | 76.46 |
| LA | strong_only | final Teacher | nms0 | 90.19 | 7.02 | 1.99 | 76.92 |
| LA | strong_only | final Teacher | nms1 | 90.27 | 6.22 | 1.61 | 77.20 |
| Pancreas | strong_bcp | best Student | nms0 | 82.78 | 5.06 | 1.48 | 81.03 |
| Pancreas | strong_bcp | best Student | nms1 | 82.23 | 6.71 | 1.12 | 80.65 |
| Pancreas | strong_bcp | final Student | nms0 | 82.29 | 6.16 | 2.02 | 80.93 |
| Pancreas | strong_bcp | final Student | nms1 | 82.75 | 5.08 | 1.30 | 81.69 |
| Pancreas | strong_bcp | final Teacher | nms0 | 82.50 | 6.40 | 2.60 | 81.35 |
| Pancreas | strong_bcp | final Teacher | nms1 | 83.14 | 5.00 | 1.25 | 82.60 |
| Pancreas | strong_only | best Student | nms0 | 81.61 | 5.55 | 1.61 | 78.53 |
| Pancreas | strong_only | best Student | nms1 | 81.22 | 7.52 | 1.41 | 78.23 |
| Pancreas | strong_only | final Student | nms0 | 77.15 | 10.29 | 3.04 | 70.69 |
| Pancreas | strong_only | final Student | nms1 | 77.02 | 9.57 | 2.26 | 70.84 |
| Pancreas | strong_only | final Teacher | nms0 | 80.77 | 6.17 | 1.88 | 77.52 |
| Pancreas | strong_only | final Teacher | nms1 | 80.38 | 7.85 | 1.77 | 77.05 |

末 5 次验证 Dice 为百分数。诊断列汇总 (10,000, 15,000] 步的有限值中位数。

| 数据集 | 模式 | 末 5 次验证 Dice | teacher_err_gt_band | conf_wrong_095 | band_iou |
|---|---|---:|---:|---:|---:|
| LA | strong_bcp | 89.96 | 0.1960 | 0.5800 | 0.6428 |
| LA | strong_only | 89.63 | 0.2028 | 0.7245 | 0.6198 |
| Pancreas | strong_bcp | 81.83 | 0.1947 | 0.7140 | 0.6203 |
| Pancreas | strong_only | 80.11 | 0.2090 | 0.7131 | 0.5844 |

既有 MT_DS_DICE 同 seed 42 对照的 best/末 5 次验证 Dice 分别为 LA 89.20%/88.14%、Pancreas 80.49%/78.12%。详见 [预设计划](../STEP1B_PLAN.md)。
