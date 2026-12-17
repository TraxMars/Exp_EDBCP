# Step 3 单 seed 42 筛选结果

每个配置和数据集各运行一次。下表记录观测值，供同一 seed 下描述性比较。

Step 3 提交为 `c9b20fa9415a3dd27bf455af8ad16d4c9787b5ed`。Step 1B strong_bcp 来自同项目的既有 seed 42 结果。

## LA 8L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | 路线 B id4_rand | 路线 A id4_guided |
|---|---|---|---:|---:|---:|
| best Student | nms0 | Dice (%) | 90.55 | 90.40 | 89.64 |
| best Student | nms0 | HD95 (体素) | 7.24 | 5.92 | 7.16 |
| best Student | nms0 | ASD (体素) | 2.24 | 1.84 | 1.98 |
| best Student | nms0 | NSD@2 (%) | 78.28 | 78.40 | 75.47 |
| best Student | nms1 | Dice (%) | 90.89 | 90.44 | 89.72 |
| best Student | nms1 | HD95 (体素) | 5.57 | 5.99 | 6.98 |
| best Student | nms1 | ASD (体素) | 1.60 | 1.65 | 1.67 |
| best Student | nms1 | NSD@2 (%) | 79.57 | 78.55 | 75.74 |
| final Student | nms0 | Dice (%) | 89.90 | 90.38 | 89.07 |
| final Student | nms0 | HD95 (体素) | 11.97 | 7.25 | 10.68 |
| final Student | nms0 | ASD (体素) | 3.37 | 2.27 | 2.90 |
| final Student | nms0 | NSD@2 (%) | 76.31 | 77.79 | 74.28 |
| final Student | nms1 | Dice (%) | 90.81 | 90.85 | 90.08 |
| final Student | nms1 | HD95 (体素) | 5.83 | 5.45 | 6.69 |
| final Student | nms1 | ASD (体素) | 1.71 | 1.60 | 1.65 |
| final Student | nms1 | NSD@2 (%) | 79.01 | 79.05 | 76.68 |
| final Teacher | nms0 | Dice (%) | 90.15 | 90.26 | 89.29 |
| final Teacher | nms0 | HD95 (体素) | 8.66 | 6.85 | 7.31 |
| final Teacher | nms0 | ASD (体素) | 2.55 | 2.01 | 2.00 |
| final Teacher | nms0 | NSD@2 (%) | 77.36 | 77.62 | 75.66 |
| final Teacher | nms1 | Dice (%) | 90.56 | 90.56 | 89.53 |
| final Teacher | nms1 | HD95 (体素) | 6.66 | 6.18 | 6.97 |
| final Teacher | nms1 | ASD (体素) | 1.86 | 1.60 | 1.68 |
| final Teacher | nms1 | NSD@2 (%) | 78.70 | 78.33 | 76.24 |
| 验证 | — | 末 5 次 Dice (%) | 89.96 | 89.84 | 89.18 |
| 验证 | — | best @iter | 14600 | 13600 | 10200 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | 路线 B id4_rand | 路线 A id4_guided |
|---|---:|---:|---:|
| teacher_err_gt_band | 0.1960 | 0.1965 | 0.1978 |
| view0_err_gt_band | — | 0.1968 | 0.1979 |
| conf_wrong_095 | 0.5800 | 0.5165 | 0.5325 |
| band_iou | 0.6428 | 0.6431 | 0.6374 |
| band_disagreement_mean | — | 0.0238 | 0.0248 |
| guided_l_fg_cov | — | 0.6227 | 0.8289 |
| guided_u_dst_jsd_ratio | — | 1.4459 | 2.2572 |
| guided_u_src_fg_cov | — | 0.5972 | 0.4774 |
| guided_u_src_jsd_ratio | — | 1.4638 | 0.9481 |

— 表示日志中无该字段或该训练阶段无有限值。

## Pancreas 6L

| 模型 | 后处理 | 指标 | Step 1B strong_bcp | 路线 B id4_rand | 路线 A id4_guided |
|---|---|---|---:|---:|---:|
| best Student | nms0 | Dice (%) | 82.78 | 82.91 | 82.75 |
| best Student | nms0 | HD95 (体素) | 5.06 | 4.93 | 5.65 |
| best Student | nms0 | ASD (体素) | 1.48 | 1.63 | 2.05 |
| best Student | nms0 | NSD@2 (%) | 81.03 | 81.48 | 81.53 |
| best Student | nms1 | Dice (%) | 82.23 | 83.14 | 83.14 |
| best Student | nms1 | HD95 (体素) | 6.71 | 4.56 | 4.55 |
| best Student | nms1 | ASD (体素) | 1.12 | 1.22 | 1.20 |
| best Student | nms1 | NSD@2 (%) | 80.65 | 82.05 | 82.23 |
| final Student | nms0 | Dice (%) | 82.29 | 82.91 | 82.75 |
| final Student | nms0 | HD95 (体素) | 6.16 | 4.93 | 5.65 |
| final Student | nms0 | ASD (体素) | 2.02 | 1.63 | 2.05 |
| final Student | nms0 | NSD@2 (%) | 80.93 | 81.48 | 81.53 |
| final Student | nms1 | Dice (%) | 82.75 | 83.14 | 83.14 |
| final Student | nms1 | HD95 (体素) | 5.08 | 4.56 | 4.55 |
| final Student | nms1 | ASD (体素) | 1.30 | 1.22 | 1.20 |
| final Student | nms1 | NSD@2 (%) | 81.69 | 82.05 | 82.23 |
| final Teacher | nms0 | Dice (%) | 82.50 | 82.77 | 82.80 |
| final Teacher | nms0 | HD95 (体素) | 6.40 | 5.67 | 6.20 |
| final Teacher | nms0 | ASD (体素) | 2.60 | 2.23 | 1.96 |
| final Teacher | nms0 | NSD@2 (%) | 81.35 | 81.50 | 81.63 |
| final Teacher | nms1 | Dice (%) | 83.14 | 83.22 | 83.20 |
| final Teacher | nms1 | HD95 (体素) | 5.00 | 4.61 | 4.41 |
| final Teacher | nms1 | ASD (体素) | 1.25 | 1.22 | 1.16 |
| final Teacher | nms1 | NSD@2 (%) | 82.60 | 82.58 | 82.42 |
| 验证 | — | 末 5 次 Dice (%) | 81.83 | 82.23 | 82.34 |
| 验证 | — | best @iter | 11200 | 15000 | 15000 |

### 机制诊断 (10,000, 15,000] 步中位数

| 指标 | Step 1B strong_bcp | 路线 B id4_rand | 路线 A id4_guided |
|---|---:|---:|---:|
| teacher_err_gt_band | 0.1947 | 0.1910 | 0.1911 |
| view0_err_gt_band | — | 0.1922 | 0.1923 |
| conf_wrong_095 | 0.7140 | 0.6814 | 0.6759 |
| band_iou | 0.6203 | 0.6369 | 0.6266 |
| band_disagreement_mean | — | 0.0242 | 0.0255 |
| guided_l_fg_cov | — | 0.3118 | 0.8599 |
| guided_u_dst_jsd_ratio | — | 1.1920 | 2.4133 |
| guided_u_src_fg_cov | — | 0.3645 | 0.4537 |
| guided_u_src_jsd_ratio | — | 1.1281 | 1.2307 |

— 表示日志中无该字段或该训练阶段无有限值。

