# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step3_id4_rand`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.40 | 13600 | 89.84 | 89.81 | 7.50 | 2.25 | 90.40 | 82.57 | 5.92 | 1.84 | 84.47 | 0 | 90.44 | 5.99 | 78.40 | 78.55 | 90.38 | 7.25 | 2.27 | 77.79 | 90.85 | 90.26 | 6.85 | 2.01 | 77.62 | 90.56 |
| 500 | 15000 | 90.26 | 13200 | 89.44 | 89.53 | 10.59 | 2.86 | 90.26 | 82.32 | 7.57 | 2.14 | 85.15 | 0 | 90.57 | 6.62 | 77.92 | 78.83 | 88.65 | 14.50 | 3.86 | 75.00 | 90.61 | 89.96 | 9.35 | 2.73 | 77.05 | 90.71 |
| 1337 | 15000 | 90.41 | 14600 | 90.06 | 89.75 | 8.03 | 2.09 | 90.41 | 82.57 | 6.22 | 1.68 | 86.73 | 0 | 90.41 | 6.83 | 78.09 | 78.01 | 90.00 | 8.00 | 2.20 | 77.34 | 90.36 | 90.18 | 6.55 | 1.87 | 77.66 | 90.25 |
| mean ± sd | | 90.36 ± 0.09 | 13800.00 ± 721.11 | 89.78 ± 0.31 | 89.70 ± 0.15 | 8.70 ± 1.65 | 2.40 ± 0.41 | 90.36 ± 0.09 | 82.48 ± 0.15 | 6.57 ± 0.88 | 1.89 ± 0.24 | 85.45 ± 1.16 | 0.00 ± 0.00 | 90.47 ± 0.09 | 6.48 ± 0.44 | 78.14 ± 0.24 | 78.46 ± 0.42 | 89.68 ± 0.91 | 9.92 ± 3.99 | 2.78 ± 0.94 | 76.71 ± 1.50 | 90.61 ± 0.24 | 90.13 ± 0.15 | 7.59 ± 1.54 | 2.20 ± 0.46 | 77.44 ± 0.34 | 90.51 ± 0.24 |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4737 | 0.5959 | 0.6210 | 0.6377 |
| teacher_conf_gt_band | 0.8839 | 0.9187 | 0.9387 | 0.9495 |
| teacher_conf_pl_band | 0.8422 | 0.8959 | 0.9234 | 0.9378 |
| gt_band_fraction | 0.1029 | 0.1031 | 0.1037 | 0.1053 |
| teacher_err_gt_band | 0.2725 | 0.2134 | 0.2039 | 0.1962 |
| conf_wrong_095 | 0.3078 | 0.3957 | 0.4775 | 0.5207 |
| conf_right_095 | 0.5262 | 0.6986 | 0.7906 | 0.8217 |
| ce_lab_in | 0.5030 | 0.2957 | 0.2126 | 0.1751 |
| ce_lab_out | 0.0126 | 0.0022 | 0.0008 | 0.0003 |

900 diagnostic rows from 3 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0235 | 0.0096 | 0.0052 | 0.0035 |
| entropy_mean | 0.1432 | 0.0708 | 0.0454 | 0.0348 |
| band_disagreement_mean | 0.0631 | 0.0393 | 0.0244 | 0.0194 |
| view0_err_gt_band | 0.2931 | 0.2185 | 0.2068 | 0.1973 |
| guided_l_fg_cov | 0.6206 | 0.6301 | 0.6194 | 0.6234 |
| guided_u_dst_jsd_ratio | 1.2576 | 1.3782 | 1.4408 | 1.4077 |
| guided_u_src_fg_cov | 0.5849 | 0.6058 | 0.6010 | 0.5943 |
| guided_u_src_jsd_ratio | 1.2509 | 1.4240 | 1.4022 | 1.4220 |

4503 debias metric rows from 3 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.91 | 15000 | 82.23 | 81.74 | 6.36 | 2.27 | 82.91 | 71.06 | 4.93 | 1.63 | 74.16 | 0 | 83.14 | 4.56 | 81.48 | 82.05 | 82.91 | 4.93 | 1.63 | 81.48 | 83.14 | 82.77 | 5.67 | 2.23 | 81.50 | 83.22 |
| 500 | 15000 | 82.46 | 12000 | 81.01 | 81.83 | 6.85 | 2.10 | 82.46 | 70.41 | 6.73 | 2.02 | 72.52 | 0 | 82.79 | 4.94 | 81.02 | 81.74 | 81.89 | 8.97 | 2.88 | 79.89 | 82.38 | 82.15 | 7.19 | 2.21 | 80.61 | 82.48 |
| 1337 | 15000 | 82.50 | 14400 | 81.86 | 81.57 | 6.60 | 2.26 | 82.50 | 70.49 | 5.75 | 1.93 | 73.08 | 0 | 82.84 | 4.89 | 81.35 | 82.07 | 81.49 | 7.55 | 2.89 | 79.60 | 82.04 | 81.66 | 7.27 | 2.69 | 79.93 | 82.15 |
| mean ± sd | | 82.62 ± 0.25 | 13800.00 ± 1587.45 | 81.70 ± 0.63 | 81.71 ± 0.13 | 6.60 ± 0.25 | 2.21 ± 0.10 | 82.62 ± 0.25 | 70.65 ± 0.35 | 5.80 ± 0.90 | 1.86 ± 0.21 | 73.25 ± 0.83 | 0.00 ± 0.00 | 82.92 ± 0.19 | 4.80 ± 0.20 | 81.28 ± 0.24 | 81.95 ± 0.19 | 82.09 ± 0.73 | 7.15 ± 2.05 | 2.47 ± 0.73 | 80.32 ± 1.01 | 82.52 ± 0.56 | 82.19 ± 0.56 | 6.71 ± 0.90 | 2.38 ± 0.27 | 80.68 ± 0.79 | 82.62 ± 0.55 |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.3472 | 0.5737 | 0.6280 | 0.6326 |
| teacher_conf_gt_band | 0.8584 | 0.9203 | 0.9427 | 0.9575 |
| teacher_conf_pl_band | 0.7966 | 0.8939 | 0.9276 | 0.9455 |
| gt_band_fraction | 0.0553 | 0.0553 | 0.0585 | 0.0552 |
| teacher_err_gt_band | 0.3130 | 0.2134 | 0.1924 | 0.1928 |
| conf_wrong_095 | 0.3886 | 0.4459 | 0.5042 | 0.6216 |
| conf_right_095 | 0.5700 | 0.6072 | 0.7294 | 0.8721 |
| ce_lab_in | 0.7136 | 0.5049 | 0.4312 | 0.3981 |
| ce_lab_out | 0.0141 | 0.0023 | 0.0006 | 0.0003 |

900 diagnostic rows from 3 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0199 | 0.0089 | 0.0038 | 0.0022 |
| entropy_mean | 0.0856 | 0.0366 | 0.0228 | 0.0158 |
| band_disagreement_mean | 0.1382 | 0.0723 | 0.0405 | 0.0287 |
| view0_err_gt_band | 0.3397 | 0.2186 | 0.1955 | 0.1933 |
| guided_l_fg_cov | 0.2624 | 0.2797 | 0.2901 | 0.2963 |
| guided_u_dst_jsd_ratio | 1.0421 | 1.0875 | 1.0918 | 1.0896 |
| guided_u_src_fg_cov | 0.3227 | 0.3382 | 0.3503 | 0.3425 |
| guided_u_src_jsd_ratio | 1.0325 | 1.0443 | 1.0906 | 1.0882 |

4503 debias metric rows from 3 seed(s); phases are (start, end] iterations.
