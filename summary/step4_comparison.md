# Step 4 单 seed 42 筛选结果

每个配置和数据集各运行一次。下表记录观测值，供同一 seed 下描述性比较。

Step 4 提交为 `9c574ae83f34f027a4b78c52f1743188e0639d5b`。Step 1B strong_bcp 来自同项目的既有 seed 42 结果。

## LA 8L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | id4_rand | id4_soft | id4_dual_bcp |
|---|---|---|---:|---:|---:|---:|
| best Student | nms0 | Dice (%) | 90.55 | 90.40 | 90.45 | 90.73 |
| best Student | nms0 | HD95 (体素) | 7.24 | 5.92 | 6.31 | 5.91 |
| best Student | nms0 | ASD (体素) | 2.24 | 1.84 | 1.62 | 1.86 |
| best Student | nms0 | NSD@2 (%) | 78.28 | 78.40 | 78.11 | 79.43 |
| best Student | nms1 | Dice (%) | 90.89 | 90.44 | 90.43 | 90.89 |
| best Student | nms1 | HD95 (体素) | 5.57 | 5.99 | 6.80 | 5.45 |
| best Student | nms1 | ASD (体素) | 1.60 | 1.65 | 1.56 | 1.59 |
| best Student | nms1 | NSD@2 (%) | 79.57 | 78.55 | 78.02 | 79.97 |
| final Student | nms0 | Dice (%) | 89.90 | 90.38 | 90.30 | 90.27 |
| final Student | nms0 | HD95 (体素) | 11.97 | 7.25 | 6.30 | 9.69 |
| final Student | nms0 | ASD (体素) | 3.37 | 2.27 | 1.69 | 2.71 |
| final Student | nms0 | NSD@2 (%) | 76.31 | 77.79 | 77.36 | 78.07 |
| final Student | nms1 | Dice (%) | 90.81 | 90.85 | 90.32 | 90.86 |
| final Student | nms1 | HD95 (体素) | 5.83 | 5.45 | 6.58 | 6.23 |
| final Student | nms1 | ASD (体素) | 1.71 | 1.60 | 1.61 | 1.72 |
| final Student | nms1 | NSD@2 (%) | 79.01 | 79.05 | 77.45 | 80.04 |
| final Teacher | nms0 | Dice (%) | 90.15 | 90.26 | 89.88 | 90.31 |
| final Teacher | nms0 | HD95 (体素) | 8.66 | 6.85 | 6.57 | 7.50 |
| final Teacher | nms0 | ASD (体素) | 2.55 | 2.01 | 1.73 | 2.26 |
| final Teacher | nms0 | NSD@2 (%) | 77.36 | 77.62 | 76.55 | 78.32 |
| final Teacher | nms1 | Dice (%) | 90.56 | 90.56 | 89.87 | 90.69 |
| final Teacher | nms1 | HD95 (体素) | 6.66 | 6.18 | 7.10 | 5.95 |
| final Teacher | nms1 | ASD (体素) | 1.86 | 1.60 | 1.68 | 1.71 |
| final Teacher | nms1 | NSD@2 (%) | 78.70 | 78.33 | 76.51 | 79.42 |
| 验证 | — | 末 5 次 Dice (%) | 89.96 | 89.84 | 90.21 | 90.11 |
| 验证 | — | best @iter | 14600 | 13600 | 14600 | 14800 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | id4_rand | id4_soft | id4_dual_bcp |
|---|---:|---:|---:|---:|
| teacher_err_gt_band | 0.1960 | 0.1965 | 0.2033 | 0.1919 |
| view0_err_gt_band | — | 0.1968 | 0.2052 | 0.1932 |
| conf_wrong_095 | 0.5800 | 0.5165 | 0.5489 | 0.5277 |
| band_iou | 0.6428 | 0.6431 | 0.6257 | 0.6490 |
| band_disagreement_mean | — | 0.0238 | 0.0242 | 0.0228 |
| guided_l_fg_cov | — | 0.6227 | 0.6227 | 0.6161 |
| guided_u_dst_jsd_ratio | — | 1.4459 | 1.4666 | 1.3958 |
| guided_u_src_fg_cov | — | 0.5972 | 0.5992 | 0.6058 |
| guided_u_src_jsd_ratio | — | 1.4638 | 1.4657 | 1.4600 |

— 表示日志中无该字段或该训练阶段无有限值。

## Pancreas 6L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | id4_rand | id4_soft | id4_dual_bcp |
|---|---|---|---:|---:|---:|---:|
| best Student | nms0 | Dice (%) | 82.78 | 82.91 | 82.77 | 83.22 |
| best Student | nms0 | HD95 (体素) | 5.06 | 4.93 | 4.99 | 5.52 |
| best Student | nms0 | ASD (体素) | 1.48 | 1.63 | 1.48 | 1.82 |
| best Student | nms0 | NSD@2 (%) | 81.03 | 81.48 | 81.69 | 81.95 |
| best Student | nms1 | Dice (%) | 82.23 | 83.14 | 82.94 | 83.34 |
| best Student | nms1 | HD95 (体素) | 6.71 | 4.56 | 4.76 | 4.91 |
| best Student | nms1 | ASD (体素) | 1.12 | 1.22 | 1.22 | 1.34 |
| best Student | nms1 | NSD@2 (%) | 80.65 | 82.05 | 82.11 | 82.27 |
| final Student | nms0 | Dice (%) | 82.29 | 82.91 | 82.59 | 83.03 |
| final Student | nms0 | HD95 (体素) | 6.16 | 4.93 | 4.84 | 6.81 |
| final Student | nms0 | ASD (体素) | 2.02 | 1.63 | 1.47 | 2.79 |
| final Student | nms0 | NSD@2 (%) | 80.93 | 81.48 | 81.24 | 81.53 |
| final Student | nms1 | Dice (%) | 82.75 | 83.14 | 82.71 | 83.45 |
| final Student | nms1 | HD95 (体素) | 5.08 | 4.56 | 4.71 | 4.75 |
| final Student | nms1 | ASD (体素) | 1.30 | 1.22 | 1.22 | 1.37 |
| final Student | nms1 | NSD@2 (%) | 81.69 | 82.05 | 81.57 | 82.51 |
| final Teacher | nms0 | Dice (%) | 82.50 | 82.77 | 82.91 | 83.17 |
| final Teacher | nms0 | HD95 (体素) | 6.40 | 5.67 | 5.16 | 6.28 |
| final Teacher | nms0 | ASD (体素) | 2.60 | 2.23 | 1.92 | 2.27 |
| final Teacher | nms0 | NSD@2 (%) | 81.35 | 81.50 | 81.51 | 82.27 |
| final Teacher | nms1 | Dice (%) | 83.14 | 83.22 | 83.22 | 83.50 |
| final Teacher | nms1 | HD95 (体素) | 5.00 | 4.61 | 4.52 | 4.71 |
| final Teacher | nms1 | ASD (体素) | 1.25 | 1.22 | 1.25 | 1.42 |
| final Teacher | nms1 | NSD@2 (%) | 82.60 | 82.58 | 82.27 | 82.99 |
| 验证 | — | 末 5 次 Dice (%) | 81.83 | 82.23 | 82.38 | 82.68 |
| 验证 | — | best @iter | 11200 | 15000 | 14000 | 12600 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | id4_rand | id4_soft | id4_dual_bcp |
|---|---:|---:|---:|---:|
| teacher_err_gt_band | 0.1947 | 0.1910 | 0.1930 | 0.1911 |
| view0_err_gt_band | — | 0.1922 | 0.1953 | 0.1917 |
| conf_wrong_095 | 0.7140 | 0.6814 | 0.5079 | 0.6076 |
| band_iou | 0.6203 | 0.6369 | 0.6349 | 0.6406 |
| band_disagreement_mean | — | 0.0242 | 0.0291 | 0.0267 |
| guided_l_fg_cov | — | 0.3118 | 0.3118 | 0.2705 |
| guided_u_dst_jsd_ratio | — | 1.1920 | 1.1563 | 1.0977 |
| guided_u_src_fg_cov | — | 0.3645 | 0.3630 | 0.3578 |
| guided_u_src_jsd_ratio | — | 1.1281 | 1.1709 | 1.0781 |

— 表示日志中无该字段或该训练阶段无有限值。

