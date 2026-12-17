# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step3_id4_rand`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.40 | 13600 | 89.84 | 89.81 | 7.50 | 2.25 | 90.40 | 82.57 | 5.92 | 1.84 | 84.47 | 0 | 90.44 | 5.99 | 78.40 | 78.55 | 90.38 | 7.25 | 2.27 | 77.79 | 90.85 | 90.26 | 6.85 | 2.01 | 77.62 | 90.56 |
| mean ± sd | | 90.40 (n=1) | 13600 (n=1) | 89.84 (n=1) | 89.81 (n=1) | 7.50 (n=1) | 2.25 (n=1) | 90.40 (n=1) | 82.57 (n=1) | 5.92 (n=1) | 1.84 (n=1) | 84.47 (n=1) | 0 (n=1) | 90.44 (n=1) | 5.99 (n=1) | 78.40 (n=1) | 78.55 (n=1) | 90.38 (n=1) | 7.25 (n=1) | 2.27 (n=1) | 77.79 (n=1) | 90.85 (n=1) | 90.26 (n=1) | 6.85 (n=1) | 2.01 (n=1) | 77.62 (n=1) | 90.56 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4740 | 0.6033 | 0.6079 | 0.6431 |
| teacher_conf_gt_band | 0.8831 | 0.9172 | 0.9374 | 0.9470 |
| teacher_conf_pl_band | 0.8433 | 0.8921 | 0.9197 | 0.9373 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2657 | 0.2104 | 0.2082 | 0.1965 |
| conf_wrong_095 | 0.3290 | 0.3819 | 0.4950 | 0.5165 |
| conf_right_095 | 0.4967 | 0.6715 | 0.7647 | 0.7515 |
| ce_lab_in | 0.4657 | 0.2891 | 0.2099 | 0.1794 |
| ce_lab_out | 0.0130 | 0.0027 | 0.0011 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0302 | 0.0129 | 0.0080 | 0.0054 |
| entropy_mean | 0.1517 | 0.0754 | 0.0516 | 0.0381 |
| band_disagreement_mean | 0.0639 | 0.0379 | 0.0264 | 0.0238 |
| view0_err_gt_band | 0.2869 | 0.2143 | 0.2104 | 0.1968 |
| guided_l_fg_cov | 0.6265 | 0.6350 | 0.6169 | 0.6227 |
| guided_u_dst_jsd_ratio | 1.2403 | 1.3512 | 1.4785 | 1.4459 |
| guided_u_src_fg_cov | 0.5823 | 0.6025 | 0.6008 | 0.5972 |
| guided_u_src_jsd_ratio | 1.1993 | 1.4101 | 1.4343 | 1.4638 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.91 | 15000 | 82.23 | 81.74 | 6.36 | 2.27 | 82.91 | 71.06 | 4.93 | 1.63 | 74.16 | 0 | 83.14 | 4.56 | 81.48 | 82.05 | 82.91 | 4.93 | 1.63 | 81.48 | 83.14 | 82.77 | 5.67 | 2.23 | 81.50 | 83.22 |
| mean ± sd | | 82.91 (n=1) | 15000 (n=1) | 82.23 (n=1) | 81.74 (n=1) | 6.36 (n=1) | 2.27 (n=1) | 82.91 (n=1) | 71.06 (n=1) | 4.93 (n=1) | 1.63 (n=1) | 74.16 (n=1) | 0 (n=1) | 83.14 (n=1) | 4.56 (n=1) | 81.48 (n=1) | 82.05 (n=1) | 82.91 (n=1) | 4.93 (n=1) | 1.63 (n=1) | 81.48 (n=1) | 83.14 (n=1) | 82.77 (n=1) | 5.67 (n=1) | 2.23 (n=1) | 81.50 (n=1) | 83.22 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.3159 | 0.5720 | 0.6227 | 0.6369 |
| teacher_conf_gt_band | 0.8323 | 0.9269 | 0.9483 | 0.9610 |
| teacher_conf_pl_band | 0.7499 | 0.9012 | 0.9357 | 0.9487 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.3242 | 0.2095 | 0.1943 | 0.1910 |
| conf_wrong_095 | 0.2876 | 0.3542 | 0.5605 | 0.6814 |
| conf_right_095 | 0.4529 | 0.5284 | 0.8481 | 0.9029 |
| ce_lab_in | 0.6860 | 0.4799 | 0.4138 | 0.4008 |
| ce_lab_out | 0.0142 | 0.0022 | 0.0008 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0237 | 0.0060 | 0.0025 | 0.0017 |
| entropy_mean | 0.1265 | 0.0384 | 0.0200 | 0.0141 |
| band_disagreement_mean | 0.1378 | 0.0529 | 0.0330 | 0.0242 |
| view0_err_gt_band | 0.3757 | 0.2116 | 0.1966 | 0.1922 |
| guided_l_fg_cov | 0.3136 | 0.3012 | 0.2834 | 0.3118 |
| guided_u_dst_jsd_ratio | 1.0484 | 1.1030 | 1.0276 | 1.1920 |
| guided_u_src_fg_cov | 0.3356 | 0.3414 | 0.3741 | 0.3645 |
| guided_u_src_jsd_ratio | 1.0395 | 1.0222 | 1.1498 | 1.1281 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
