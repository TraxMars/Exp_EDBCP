# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step1_strong_bcp`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.55 | 14600 | 89.96 | 89.86 | 8.52 | 2.33 | 90.55 | 82.79 | 7.24 | 2.24 | 86.94 | 0 | 90.89 | 5.57 | 78.28 | 79.57 | 89.90 | 11.97 | 3.37 | 76.31 | 90.81 | 90.15 | 8.66 | 2.55 | 77.36 | 90.56 |
| mean ± sd | | 90.55 (n=1) | 14600 (n=1) | 89.96 (n=1) | 89.86 (n=1) | 8.52 (n=1) | 2.33 (n=1) | 90.55 (n=1) | 82.79 (n=1) | 7.24 (n=1) | 2.24 (n=1) | 86.94 (n=1) | 0 (n=1) | 90.89 (n=1) | 5.57 (n=1) | 78.28 (n=1) | 79.57 (n=1) | 89.90 (n=1) | 11.97 (n=1) | 3.37 (n=1) | 76.31 (n=1) | 90.81 (n=1) | 90.15 (n=1) | 8.66 (n=1) | 2.55 (n=1) | 77.36 (n=1) | 90.56 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4476 | 0.5929 | 0.6054 | 0.6428 |
| teacher_conf_gt_band | 0.8979 | 0.9230 | 0.9461 | 0.9561 |
| teacher_conf_pl_band | 0.8738 | 0.9007 | 0.9348 | 0.9446 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2823 | 0.2115 | 0.2100 | 0.1960 |
| conf_wrong_095 | 0.4141 | 0.4551 | 0.5393 | 0.5800 |
| conf_right_095 | 0.6414 | 0.7383 | 0.8238 | 0.8477 |
| ce_lab_in | 0.4757 | 0.2902 | 0.2157 | 0.1715 |
| ce_lab_out | 0.0275 | 0.0024 | 0.0007 | 0.0002 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.78 | 11200 | 81.83 | 81.89 | 7.34 | 2.47 | 82.78 | 70.90 | 5.06 | 1.48 | 73.83 | 0 | 82.23 | 6.71 | 81.03 | 80.65 | 82.29 | 6.16 | 2.02 | 80.93 | 82.75 | 82.50 | 6.40 | 2.60 | 81.35 | 83.14 |
| mean ± sd | | 82.78 (n=1) | 11200 (n=1) | 81.83 (n=1) | 81.89 (n=1) | 7.34 (n=1) | 2.47 (n=1) | 82.78 (n=1) | 70.90 (n=1) | 5.06 (n=1) | 1.48 (n=1) | 73.83 (n=1) | 0 (n=1) | 82.23 (n=1) | 6.71 (n=1) | 81.03 (n=1) | 80.65 (n=1) | 82.29 (n=1) | 6.16 (n=1) | 2.02 (n=1) | 80.93 (n=1) | 82.75 (n=1) | 82.50 (n=1) | 6.40 (n=1) | 2.60 (n=1) | 81.35 (n=1) | 83.14 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.1965 | 0.6051 | 0.6136 | 0.6203 |
| teacher_conf_gt_band | 0.8601 | 0.9358 | 0.9602 | 0.9657 |
| teacher_conf_pl_band | 0.8875 | 0.9252 | 0.9495 | 0.9555 |
| gt_band_fraction | 0.0574 | 0.0598 | 0.0552 | 0.0594 |
| teacher_err_gt_band | 0.3634 | 0.2060 | 0.1918 | 0.1947 |
| conf_wrong_095 | 0.2052 | 0.5218 | 0.5656 | 0.7140 |
| conf_right_095 | 0.6394 | 0.7012 | 0.7524 | 0.9134 |
| ce_lab_in | 0.6665 | 0.4918 | 0.4423 | 0.4129 |
| ce_lab_out | 0.0218 | 0.0022 | 0.0007 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.
