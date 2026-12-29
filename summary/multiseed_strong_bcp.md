# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step1_strong_bcp`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.55 | 14600 | 89.96 | 89.86 | 8.52 | 2.33 | 90.55 | 82.79 | 7.24 | 2.24 | 86.94 | 0 | 90.89 | 5.57 | 78.28 | 79.57 | 89.90 | 11.97 | 3.37 | 76.31 | 90.81 | 90.15 | 8.66 | 2.55 | 77.36 | 90.56 |
| 500 | 15000 | 90.30 | 14600 | 89.47 | 89.15 | 10.23 | 2.76 | 90.30 | 82.42 | 6.85 | 1.99 | 83.76 | 0 | 90.49 | 6.36 | 78.45 | 78.90 | 89.63 | 10.21 | 2.82 | 77.20 | 90.09 | 90.06 | 8.89 | 2.27 | 77.76 | 90.39 |
| 1337 | 15000 | 89.92 | 15000 | 89.36 | 88.93 | 9.10 | 2.51 | 89.92 | 81.80 | 7.85 | 2.24 | 82.33 | 0 | 90.18 | 6.89 | 77.89 | 78.83 | 89.92 | 7.85 | 2.24 | 77.89 | 90.18 | 89.84 | 7.05 | 2.12 | 77.42 | 90.12 |
| mean ± sd | | 90.26 ± 0.32 | 14733.33 ± 230.94 | 89.60 ± 0.32 | 89.31 ± 0.49 | 9.28 ± 0.87 | 2.53 ± 0.22 | 90.26 ± 0.32 | 82.34 ± 0.50 | 7.32 ± 0.50 | 2.16 ± 0.14 | 84.34 ± 2.36 | 0.00 ± 0.00 | 90.52 ± 0.36 | 6.27 ± 0.66 | 78.21 ± 0.29 | 79.10 ± 0.41 | 89.81 ± 0.16 | 10.01 ± 2.07 | 2.81 ± 0.57 | 77.13 ± 0.79 | 90.36 ± 0.39 | 90.02 ± 0.16 | 8.20 ± 1.00 | 2.31 ± 0.22 | 77.51 ± 0.21 | 90.36 ± 0.22 |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4522 | 0.5810 | 0.6124 | 0.6273 |
| teacher_conf_gt_band | 0.9027 | 0.9272 | 0.9446 | 0.9537 |
| teacher_conf_pl_band | 0.8716 | 0.9070 | 0.9319 | 0.9419 |
| gt_band_fraction | 0.1032 | 0.1037 | 0.1058 | 0.1046 |
| teacher_err_gt_band | 0.2806 | 0.2199 | 0.2058 | 0.2006 |
| conf_wrong_095 | 0.4108 | 0.4609 | 0.5298 | 0.5805 |
| conf_right_095 | 0.6519 | 0.7584 | 0.8179 | 0.8479 |
| ce_lab_in | 0.4798 | 0.2956 | 0.2145 | 0.1717 |
| ce_lab_out | 0.0128 | 0.0021 | 0.0006 | 0.0003 |

900 diagnostic rows from 3 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.78 | 11200 | 81.83 | 81.89 | 7.34 | 2.47 | 82.78 | 70.90 | 5.06 | 1.48 | 73.83 | 0 | 82.23 | 6.71 | 81.03 | 80.65 | 82.29 | 6.16 | 2.02 | 80.93 | 82.75 | 82.50 | 6.40 | 2.60 | 81.35 | 83.14 |
| 500 | 15000 | 82.35 | 14800 | 81.86 | 81.06 | 7.61 | 2.59 | 82.35 | 70.28 | 5.63 | 1.99 | 69.48 | 0 | 82.71 | 5.03 | 79.93 | 80.73 | 81.42 | 5.92 | 1.65 | 79.16 | 81.67 | 82.38 | 5.64 | 1.93 | 80.73 | 82.73 |
| 1337 | 15000 | 82.14 | 13200 | 80.96 | 81.35 | 8.64 | 2.85 | 82.14 | 69.91 | 6.93 | 2.83 | 73.49 | 0 | 82.82 | 4.76 | 80.22 | 81.58 | 82.01 | 5.36 | 1.48 | 80.20 | 82.16 | 82.38 | 5.60 | 1.73 | 80.67 | 82.53 |
| mean ± sd | | 82.42 ± 0.33 | 13066.67 ± 1803.70 | 81.55 ± 0.51 | 81.43 ± 0.42 | 7.87 ± 0.69 | 2.64 ± 0.20 | 82.42 ± 0.33 | 70.36 ± 0.50 | 5.87 ± 0.96 | 2.10 ± 0.68 | 72.27 ± 2.42 | 0.00 ± 0.00 | 82.59 ± 0.31 | 5.50 ± 1.06 | 80.39 ± 0.57 | 80.99 ± 0.52 | 81.90 ± 0.44 | 5.81 ± 0.41 | 1.72 ± 0.28 | 80.10 ± 0.89 | 82.20 ± 0.54 | 82.42 ± 0.07 | 5.88 ± 0.45 | 2.09 ± 0.46 | 80.92 ± 0.38 | 82.80 ± 0.31 |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.2632 | 0.5638 | 0.6089 | 0.6247 |
| teacher_conf_gt_band | 0.9197 | 0.9470 | 0.9525 | 0.9638 |
| teacher_conf_pl_band | 0.8955 | 0.9271 | 0.9399 | 0.9523 |
| gt_band_fraction | 0.0551 | 0.0585 | 0.0559 | 0.0597 |
| teacher_err_gt_band | 0.3412 | 0.2213 | 0.1987 | 0.1945 |
| conf_wrong_095 | 0.3897 | 0.5559 | 0.5602 | 0.6648 |
| conf_right_095 | 0.7149 | 0.8151 | 0.8234 | 0.8935 |
| ce_lab_in | 0.6894 | 0.5325 | 0.4359 | 0.3941 |
| ce_lab_out | 0.0136 | 0.0021 | 0.0006 | 0.0003 |

900 diagnostic rows from 3 seed(s); phases are (start, end] iterations.
