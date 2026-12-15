# Step 2B 单 seed 42 筛选结果

每个配置和数据集各运行一次。下表记录观测值，供同一 seed 下描述性比较。

Step 2B 提交为 `2cd5938a61407b326a13533cb33e10fa774a622f`。Step 1B strong_bcp 来自同项目的既有 seed 42 结果。

## LA 8L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | eq4_nogate | eq | ent |
|---|---|---|---:|---:|---:|---:|
| best Student | nms0 | Dice (%) | 90.55 | 90.54 | 90.15 | 90.43 |
| best Student | nms0 | HD95 (体素) | 7.24 | 6.64 | 7.31 | 6.36 |
| best Student | nms0 | ASD (体素) | 2.24 | 1.61 | 1.64 | 1.76 |
| best Student | nms0 | NSD@2 (%) | 78.28 | 77.86 | 76.91 | 77.89 |
| best Student | nms1 | Dice (%) | 90.89 | 90.54 | 90.14 | 90.46 |
| best Student | nms1 | HD95 (体素) | 5.57 | 7.00 | 7.84 | 6.65 |
| best Student | nms1 | ASD (体素) | 1.60 | 1.50 | 1.57 | 1.56 |
| best Student | nms1 | NSD@2 (%) | 79.57 | 77.89 | 76.88 | 77.94 |
| final Student | nms0 | Dice (%) | 89.90 | 90.54 | 89.79 | 90.43 |
| final Student | nms0 | HD95 (体素) | 11.97 | 6.64 | 8.55 | 6.36 |
| final Student | nms0 | ASD (体素) | 3.37 | 1.61 | 1.88 | 1.76 |
| final Student | nms0 | NSD@2 (%) | 76.31 | 77.86 | 75.53 | 77.89 |
| final Student | nms1 | Dice (%) | 90.81 | 90.54 | 89.83 | 90.46 |
| final Student | nms1 | HD95 (体素) | 5.83 | 7.00 | 8.49 | 6.65 |
| final Student | nms1 | ASD (体素) | 1.71 | 1.50 | 1.54 | 1.56 |
| final Student | nms1 | NSD@2 (%) | 79.01 | 77.89 | 75.64 | 77.94 |
| final Teacher | nms0 | Dice (%) | 90.15 | 90.02 | 89.57 | 89.88 |
| final Teacher | nms0 | HD95 (体素) | 8.66 | 6.89 | 9.31 | 6.65 |
| final Teacher | nms0 | ASD (体素) | 2.55 | 1.78 | 2.13 | 2.00 |
| final Teacher | nms0 | NSD@2 (%) | 77.36 | 76.93 | 75.59 | 76.61 |
| final Teacher | nms1 | Dice (%) | 90.56 | 90.04 | 89.70 | 89.92 |
| final Teacher | nms1 | HD95 (体素) | 6.66 | 7.13 | 7.55 | 6.89 |
| final Teacher | nms1 | ASD (体素) | 1.86 | 1.63 | 1.65 | 1.68 |
| final Teacher | nms1 | NSD@2 (%) | 78.70 | 77.04 | 75.91 | 76.75 |
| 验证 | — | 末 5 次 Dice (%) | 89.96 | 89.83 | 89.82 | 90.24 |
| 验证 | — | best @iter | 14600 | 15000 | 14600 | 15000 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | eq4_nogate | eq | ent |
|---|---:|---:|---:|---:|
| teacher_err_gt_band | 0.1960 | 0.1999 | 0.2038 | 0.2007 |
| view0_err_gt_band | — | 0.1996 | 0.2011 | 0.2007 |
| conf_wrong_095 | 0.5800 | 0.3183 | 0.3255 | 0.6322 |
| band_iou | 0.6428 | 0.6289 | 0.6157 | 0.6313 |
| hard_ce | — | 0.0891 | 0.0752 | 0.0818 |
| soft_kl | — | 0.0000 | 0.0005 | 0.0008 |
| r_hard_mean | — | 1.0000 | 0.8757 | 0.9699 |
| r_soft_mean | — | 0.0000 | 0.0016 | 0.0025 |
| fg_r_hard_mean | — | 1.0000 | 0.6980 | 0.8945 |
| band_r_hard_mean | — | 1.0000 | 0.4813 | 0.7641 |
| band_r_soft_mean | — | 0.0000 | 0.0143 | 0.0238 |
| band_disagreement_mean | — | 0.2162 | 0.2226 | 0.0000 |
| zone1_frac | — | 0.8700 | 0.8753 | 0.9870 |
| zone2_frac | — | 0.1300 | 0.1241 | 0.0000 |
| zone3_frac | — | 0.0000 | 0.0003 | 0.0130 |

— 表示日志中无该字段或该训练阶段无有限值。

## Pancreas 6L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | eq4_nogate | eq | ent |
|---|---|---|---:|---:|---:|---:|
| best Student | nms0 | Dice (%) | 82.78 | 71.05 | 71.05 | 82.18 |
| best Student | nms0 | HD95 (体素) | 5.06 | 15.73 | 15.73 | 5.24 |
| best Student | nms0 | ASD (体素) | 1.48 | 3.73 | 3.73 | 1.53 |
| best Student | nms0 | NSD@2 (%) | 81.03 | 65.09 | 65.09 | 80.68 |
| best Student | nms1 | Dice (%) | 82.23 | 70.35 | 70.35 | 82.10 |
| best Student | nms1 | HD95 (体素) | 6.71 | 17.31 | 17.31 | 5.62 |
| best Student | nms1 | ASD (体素) | 1.12 | 1.85 | 1.85 | 1.26 |
| best Student | nms1 | NSD@2 (%) | 80.65 | 64.21 | 64.21 | 80.75 |
| final Student | nms0 | Dice (%) | 82.29 | 11.42 | 30.26 | 81.75 |
| final Student | nms0 | HD95 (体素) | 6.16 | 44.80 | 42.81 | 5.96 |
| final Student | nms0 | ASD (体素) | 2.02 | 2.72 | 1.46 | 2.39 |
| final Student | nms0 | NSD@2 (%) | 80.93 | 13.30 | 29.63 | 80.14 |
| final Student | nms1 | Dice (%) | 82.75 | 10.98 | 29.28 | 81.88 |
| final Student | nms1 | HD95 (体素) | 5.08 | 56.10 | 59.74 | 5.98 |
| final Student | nms1 | ASD (体素) | 1.30 | 2.66 | 1.42 | 1.17 |
| final Student | nms1 | NSD@2 (%) | 81.69 | 12.30 | 28.06 | 80.66 |
| final Teacher | nms0 | Dice (%) | 82.50 | 18.39 | 40.24 | 82.27 |
| final Teacher | nms0 | HD95 (体素) | 6.40 | 67.59 | 39.70 | 5.77 |
| final Teacher | nms0 | ASD (体素) | 2.60 | 7.78 | 5.06 | 2.17 |
| final Teacher | nms0 | NSD@2 (%) | 81.35 | 19.68 | 39.39 | 80.91 |
| final Teacher | nms1 | Dice (%) | 83.14 | 17.76 | 37.25 | 82.44 |
| final Teacher | nms1 | HD95 (体素) | 5.00 | 84.29 | 69.72 | 5.52 |
| final Teacher | nms1 | ASD (体素) | 1.25 | 7.43 | 4.79 | 1.18 |
| final Teacher | nms1 | NSD@2 (%) | 82.60 | 18.49 | 35.46 | 81.51 |
| 验证 | — | 末 5 次 Dice (%) | 81.83 | 7.81 | 32.84 | 81.48 |
| 验证 | — | best @iter | 11200 | 1600 | 1600 | 14400 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | eq4_nogate | eq | ent |
|---|---:|---:|---:|---:|
| teacher_err_gt_band | 0.1947 | 0.4353 | 0.4341 | 0.1943 |
| view0_err_gt_band | — | 0.4205 | 0.3836 | 0.1943 |
| conf_wrong_095 | 0.7140 | 0.9323 | 0.8189 | 0.7231 |
| band_iou | 0.6203 | 0.0000 | 0.0000 | 0.6158 |
| hard_ce | — | 0.0445 | 0.0423 | 0.0548 |
| soft_kl | — | 0.0000 | 0.0000 | 0.0004 |
| r_hard_mean | — | 1.0000 | 0.9835 | 0.9848 |
| r_soft_mean | — | 0.0000 | 0.0000 | 0.0008 |
| fg_r_hard_mean | — | 1.0000 | 0.0000 | 0.6932 |
| band_r_hard_mean | — | 1.0000 | 0.1381 | 0.7605 |
| band_r_soft_mean | — | 0.0000 | 0.0015 | 0.0156 |
| band_disagreement_mean | — | 0.6145 | 0.6272 | 0.0000 |
| zone1_frac | — | 0.9918 | 0.9853 | 0.9960 |
| zone2_frac | — | 0.0082 | 0.0147 | 0.0000 |
| zone3_frac | — | 0.0000 | 0.0000 | 0.0040 |

— 表示日志中无该字段或该训练阶段无有限值。

