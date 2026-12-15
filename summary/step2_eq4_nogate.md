# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step2_eq4_nogate`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.54 | 15000 | 89.83 | 89.74 | 7.75 | 1.80 | 90.54 | 82.79 | 6.64 | 1.61 | 85.23 | 0 | 90.54 | 7.00 | 77.86 | 77.89 | 90.54 | 6.64 | 1.61 | 77.86 | 90.54 | 90.02 | 6.89 | 1.78 | 76.93 | 90.04 |
| mean ± sd | | 90.54 (n=1) | 15000 (n=1) | 89.83 (n=1) | 89.74 (n=1) | 7.75 (n=1) | 1.80 (n=1) | 90.54 (n=1) | 82.79 (n=1) | 6.64 (n=1) | 1.61 (n=1) | 85.23 (n=1) | 0 (n=1) | 90.54 (n=1) | 7.00 (n=1) | 77.86 (n=1) | 77.89 (n=1) | 90.54 (n=1) | 6.64 (n=1) | 1.61 (n=1) | 77.86 (n=1) | 90.54 (n=1) | 90.02 (n=1) | 6.89 (n=1) | 1.78 (n=1) | 76.93 (n=1) | 90.04 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4485 | 0.5900 | 0.6045 | 0.6289 |
| teacher_conf_gt_band | 0.8313 | 0.8706 | 0.8783 | 0.8910 |
| teacher_conf_pl_band | 0.7781 | 0.8340 | 0.8500 | 0.8692 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2694 | 0.2163 | 0.2159 | 0.1999 |
| conf_wrong_095 | 0.1853 | 0.2417 | 0.2689 | 0.3183 |
| conf_right_095 | 0.4113 | 0.5542 | 0.5621 | 0.6338 |
| ce_lab_in | 0.4657 | 0.2843 | 0.2185 | 0.1807 |
| ce_lab_out | 0.0130 | 0.0028 | 0.0010 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.3370 | 0.1417 | 0.1048 | 0.0891 |
| soft_kl | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| r_soft_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| disagreement_mean | 0.0752 | 0.0614 | 0.0568 | 0.0534 |
| entropy_mean | 0.2050 | 0.1318 | 0.1075 | 0.0929 |
| zone1_frac | 0.7774 | 0.8383 | 0.8560 | 0.8700 |
| zone2_frac | 0.2226 | 0.1616 | 0.1440 | 0.1300 |
| zone3_frac | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| view0_err_gt_band | 0.2819 | 0.2184 | 0.2138 | 0.1996 |
| fg_r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| band_r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| band_r_soft_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| band_disagreement_mean | 0.2335 | 0.2078 | 0.2055 | 0.2162 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 71.05 | 1600 | 7.81 | 11.63 | 49.97 | 2.89 | 71.05 | 57.66 | 15.73 | 3.73 | 19.10 | 0 | 70.35 | 17.31 | 65.09 | 64.21 | 11.42 | 44.80 | 2.72 | 13.30 | 10.98 | 18.39 | 67.59 | 7.78 | 19.68 | 17.76 |
| mean ± sd | | 71.05 (n=1) | 1600 (n=1) | 7.81 (n=1) | 11.63 (n=1) | 49.97 (n=1) | 2.89 (n=1) | 71.05 (n=1) | 57.66 (n=1) | 15.73 (n=1) | 3.73 (n=1) | 19.10 (n=1) | 0 (n=1) | 70.35 (n=1) | 17.31 (n=1) | 65.09 (n=1) | 64.21 (n=1) | 11.42 (n=1) | 44.80 (n=1) | 2.72 (n=1) | 13.30 (n=1) | 10.98 (n=1) | 18.39 (n=1) | 67.59 (n=1) | 7.78 (n=1) | 19.68 (n=1) | 17.76 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.0460 | 0.0391 | 0.0000 | 0.0000 |
| teacher_conf_gt_band | 0.8293 | 0.8966 | 0.9627 | 0.9916 |
| teacher_conf_pl_band | 0.6199 | 0.6664 | 0.6632 | 0.7293 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.4229 | 0.4219 | 0.4323 | 0.4353 |
| conf_wrong_095 | 0.1349 | 0.3914 | 0.7519 | 0.9323 |
| conf_right_095 | 0.4837 | 0.7965 | 0.9274 | 0.9788 |
| ce_lab_in | 0.6860 | 0.4781 | 0.4436 | 0.4143 |
| ce_lab_out | 0.0142 | 0.0021 | 0.0008 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.1162 | 0.0695 | 0.0529 | 0.0445 |
| soft_kl | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| r_soft_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| disagreement_mean | 0.0463 | 0.0320 | 0.0131 | 0.0048 |
| entropy_mean | 0.1407 | 0.0512 | 0.0183 | 0.0070 |
| zone1_frac | 0.8380 | 0.9453 | 0.9795 | 0.9918 |
| zone2_frac | 0.1620 | 0.0547 | 0.0205 | 0.0082 |
| zone3_frac | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| view0_err_gt_band | 0.3547 | 0.2777 | 0.3740 | 0.4205 |
| fg_r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| band_r_hard_mean | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| band_r_soft_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| band_disagreement_mean | 0.5077 | 0.5363 | 0.6180 | 0.6145 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
