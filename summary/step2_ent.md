# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step2_ent`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.43 | 15000 | 90.24 | 89.63 | 6.99 | 1.88 | 90.43 | 82.60 | 6.36 | 1.76 | 86.79 | 0 | 90.46 | 6.65 | 77.89 | 77.94 | 90.43 | 6.36 | 1.76 | 77.89 | 90.46 | 89.88 | 6.65 | 2.00 | 76.61 | 89.92 |
| mean ± sd | | 90.43 (n=1) | 15000 (n=1) | 90.24 (n=1) | 89.63 (n=1) | 6.99 (n=1) | 1.88 (n=1) | 90.43 (n=1) | 82.60 (n=1) | 6.36 (n=1) | 1.76 (n=1) | 86.79 (n=1) | 0 (n=1) | 90.46 (n=1) | 6.65 (n=1) | 77.89 (n=1) | 77.94 (n=1) | 90.43 (n=1) | 6.36 (n=1) | 1.76 (n=1) | 77.89 (n=1) | 90.46 (n=1) | 89.88 (n=1) | 6.65 (n=1) | 2.00 (n=1) | 76.61 (n=1) | 89.92 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4393 | 0.5799 | 0.6011 | 0.6313 |
| teacher_conf_gt_band | 0.9103 | 0.9271 | 0.9448 | 0.9608 |
| teacher_conf_pl_band | 0.8860 | 0.9124 | 0.9280 | 0.9504 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2819 | 0.2181 | 0.2123 | 0.2007 |
| conf_wrong_095 | 0.4416 | 0.4626 | 0.5432 | 0.6322 |
| conf_right_095 | 0.6801 | 0.7653 | 0.8160 | 0.8656 |
| ce_lab_in | 0.4657 | 0.2911 | 0.2200 | 0.1834 |
| ce_lab_out | 0.0130 | 0.0026 | 0.0010 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.3003 | 0.1276 | 0.0938 | 0.0818 |
| soft_kl | 0.0058 | 0.0019 | 0.0012 | 0.0008 |
| r_hard_mean | 0.8253 | 0.9235 | 0.9527 | 0.9699 |
| r_soft_mean | 0.0104 | 0.0054 | 0.0037 | 0.0025 |
| disagreement_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| entropy_mean | 0.1235 | 0.0547 | 0.0340 | 0.0221 |
| zone1_frac | 0.9482 | 0.9712 | 0.9807 | 0.9870 |
| zone2_frac | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| zone3_frac | 0.0518 | 0.0288 | 0.0193 | 0.0130 |
| view0_err_gt_band | 0.2819 | 0.2181 | 0.2123 | 0.2007 |
| fg_r_hard_mean | 0.6654 | 0.8326 | 0.8614 | 0.8945 |
| band_r_hard_mean | 0.4698 | 0.6018 | 0.6912 | 0.7641 |
| band_r_soft_mean | 0.0614 | 0.0452 | 0.0332 | 0.0238 |
| band_disagreement_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.18 | 14400 | 81.48 | 81.12 | 6.06 | 1.89 | 82.18 | 70.06 | 5.24 | 1.53 | 72.98 | 0 | 82.10 | 5.62 | 80.68 | 80.75 | 81.75 | 5.96 | 2.39 | 80.14 | 81.88 | 82.27 | 5.77 | 2.17 | 80.91 | 82.44 |
| mean ± sd | | 82.18 (n=1) | 14400 (n=1) | 81.48 (n=1) | 81.12 (n=1) | 6.06 (n=1) | 1.89 (n=1) | 82.18 (n=1) | 70.06 (n=1) | 5.24 (n=1) | 1.53 (n=1) | 72.98 (n=1) | 0 (n=1) | 82.10 (n=1) | 5.62 (n=1) | 80.68 (n=1) | 80.75 (n=1) | 81.75 (n=1) | 5.96 (n=1) | 2.39 (n=1) | 80.14 (n=1) | 81.88 (n=1) | 82.27 (n=1) | 5.77 (n=1) | 2.17 (n=1) | 80.91 (n=1) | 82.44 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.2466 | 0.5478 | 0.5949 | 0.6158 |
| teacher_conf_gt_band | 0.8742 | 0.9443 | 0.9578 | 0.9679 |
| teacher_conf_pl_band | 0.8859 | 0.9193 | 0.9471 | 0.9584 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.3547 | 0.2226 | 0.2005 | 0.1943 |
| conf_wrong_095 | 0.3080 | 0.5965 | 0.6053 | 0.7231 |
| conf_right_095 | 0.6627 | 0.7445 | 0.7400 | 0.9212 |
| ce_lab_in | 0.6860 | 0.5016 | 0.4229 | 0.4060 |
| ce_lab_out | 0.0142 | 0.0022 | 0.0008 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| hard_ce | 0.1142 | 0.0746 | 0.0612 | 0.0548 |
| soft_kl | 0.0051 | 0.0016 | 0.0006 | 0.0004 |
| r_hard_mean | 0.8565 | 0.9663 | 0.9797 | 0.9848 |
| r_soft_mean | 0.0073 | 0.0019 | 0.0009 | 0.0008 |
| disagreement_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| entropy_mean | 0.0953 | 0.0247 | 0.0146 | 0.0106 |
| zone1_frac | 0.9598 | 0.9903 | 0.9952 | 0.9960 |
| zone2_frac | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| zone3_frac | 0.0402 | 0.0097 | 0.0048 | 0.0040 |
| view0_err_gt_band | 0.3547 | 0.2226 | 0.2005 | 0.1943 |
| fg_r_hard_mean | 0.3942 | 0.4465 | 0.6190 | 0.6932 |
| band_r_hard_mean | 0.4893 | 0.6103 | 0.7152 | 0.7605 |
| band_r_soft_mean | 0.0556 | 0.0342 | 0.0189 | 0.0156 |
| band_disagreement_mean | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
