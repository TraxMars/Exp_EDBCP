# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step2_eq`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.15 | 14600 | 89.82 | 89.15 | 8.04 | 1.82 | 90.15 | 82.17 | 7.31 | 1.64 | 83.80 | 0 | 90.14 | 7.84 | 76.91 | 76.88 | 89.79 | 8.55 | 1.88 | 75.53 | 89.83 | 89.57 | 9.31 | 2.13 | 75.59 | 89.70 |
| mean ± sd | | 90.15 (n=1) | 14600 (n=1) | 89.82 (n=1) | 89.15 (n=1) | 8.04 (n=1) | 1.82 (n=1) | 90.15 (n=1) | 82.17 (n=1) | 7.31 (n=1) | 1.64 (n=1) | 83.80 (n=1) | 0 (n=1) | 90.14 (n=1) | 7.84 (n=1) | 76.91 (n=1) | 76.88 (n=1) | 89.79 (n=1) | 8.55 (n=1) | 1.88 (n=1) | 75.53 (n=1) | 89.83 (n=1) | 89.57 (n=1) | 9.31 (n=1) | 2.13 (n=1) | 75.59 (n=1) | 89.70 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4485 | 0.5822 | 0.5937 | 0.6157 |
| teacher_conf_gt_band | 0.8313 | 0.8718 | 0.8807 | 0.8944 |
| teacher_conf_pl_band | 0.7781 | 0.8336 | 0.8480 | 0.8673 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2694 | 0.2201 | 0.2205 | 0.2038 |
| conf_wrong_095 | 0.1853 | 0.2506 | 0.2930 | 0.3255 |
| conf_right_095 | 0.4113 | 0.5603 | 0.5751 | 0.6506 |
| ce_lab_in | 0.4657 | 0.2893 | 0.2196 | 0.1807 |
| ce_lab_out | 0.0130 | 0.0026 | 0.0009 | 0.0002 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.2703 | 0.1187 | 0.0896 | 0.0752 |
| soft_kl | 0.0045 | 0.0018 | 0.0010 | 0.0005 |
| r_hard_mean | 0.7360 | 0.8304 | 0.8569 | 0.8757 |
| r_soft_mean | 0.0080 | 0.0051 | 0.0031 | 0.0016 |
| disagreement_mean | 0.0752 | 0.0585 | 0.0525 | 0.0511 |
| entropy_mean | 0.2050 | 0.1246 | 0.1021 | 0.0903 |
| zone1_frac | 0.7663 | 0.8436 | 0.8614 | 0.8753 |
| zone2_frac | 0.2226 | 0.1553 | 0.1381 | 0.1241 |
| zone3_frac | 0.0022 | 0.0011 | 0.0005 | 0.0003 |
| view0_err_gt_band | 0.2819 | 0.2219 | 0.2165 | 0.2011 |
| fg_r_hard_mean | 0.3693 | 0.5721 | 0.6739 | 0.6980 |
| band_r_hard_mean | 0.2382 | 0.3736 | 0.4365 | 0.4813 |
| band_r_soft_mean | 0.0646 | 0.0454 | 0.0273 | 0.0143 |
| band_disagreement_mean | 0.2335 | 0.2148 | 0.2097 | 0.2226 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 71.05 | 1600 | 32.84 | 25.69 | 45.53 | 2.44 | 71.05 | 57.66 | 15.73 | 3.73 | 19.10 | 0 | 70.35 | 17.31 | 65.09 | 64.21 | 30.26 | 42.81 | 1.46 | 29.63 | 29.28 | 40.24 | 39.70 | 5.06 | 39.39 | 37.25 |
| mean ± sd | | 71.05 (n=1) | 1600 (n=1) | 32.84 (n=1) | 25.69 (n=1) | 45.53 (n=1) | 2.44 (n=1) | 71.05 (n=1) | 57.66 (n=1) | 15.73 (n=1) | 3.73 (n=1) | 19.10 (n=1) | 0 (n=1) | 70.35 (n=1) | 17.31 (n=1) | 65.09 (n=1) | 64.21 (n=1) | 30.26 (n=1) | 42.81 (n=1) | 1.46 (n=1) | 29.63 (n=1) | 29.28 (n=1) | 40.24 (n=1) | 39.70 (n=1) | 5.06 (n=1) | 39.39 (n=1) | 37.25 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.0460 | 0.0566 | 0.0013 | 0.0000 |
| teacher_conf_gt_band | 0.8293 | 0.8708 | 0.9349 | 0.9720 |
| teacher_conf_pl_band | 0.6199 | 0.6755 | 0.6542 | 0.7020 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.4229 | 0.4192 | 0.4289 | 0.4341 |
| conf_wrong_095 | 0.1349 | 0.2855 | 0.5618 | 0.8189 |
| conf_right_095 | 0.4837 | 0.7591 | 0.8794 | 0.9488 |
| ce_lab_in | 0.6860 | 0.4833 | 0.4310 | 0.4118 |
| ce_lab_out | 0.0142 | 0.0021 | 0.0008 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.0968 | 0.0580 | 0.0472 | 0.0423 |
| soft_kl | 0.0011 | 0.0001 | 0.0000 | 0.0000 |
| r_hard_mean | 0.7992 | 0.9248 | 0.9675 | 0.9835 |
| r_soft_mean | 0.0021 | 0.0002 | 0.0000 | 0.0000 |
| disagreement_mean | 0.0463 | 0.0361 | 0.0187 | 0.0094 |
| entropy_mean | 0.1407 | 0.0568 | 0.0244 | 0.0124 |
| zone1_frac | 0.8347 | 0.9372 | 0.9713 | 0.9853 |
| zone2_frac | 0.1620 | 0.0628 | 0.0287 | 0.0147 |
| zone3_frac | 0.0001 | 0.0000 | 0.0000 | 0.0000 |
| view0_err_gt_band | 0.3547 | 0.2571 | 0.3021 | 0.3836 |
| fg_r_hard_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| band_r_hard_mean | 0.0440 | 0.1052 | 0.1084 | 0.1381 |
| band_r_soft_mean | 0.0121 | 0.0032 | 0.0018 | 0.0015 |
| band_disagreement_mean | 0.5077 | 0.5740 | 0.6416 | 0.6272 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
