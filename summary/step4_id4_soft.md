# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step4_id4_soft`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.45 | 14600 | 90.21 | 89.72 | 7.08 | 1.88 | 90.45 | 82.64 | 6.31 | 1.62 | 86.14 | 0 | 90.43 | 6.80 | 78.11 | 78.02 | 90.30 | 6.30 | 1.69 | 77.36 | 90.32 | 89.88 | 6.57 | 1.73 | 76.55 | 89.87 |
| mean ± sd | | 90.45 (n=1) | 14600 (n=1) | 90.21 (n=1) | 89.72 (n=1) | 7.08 (n=1) | 1.88 (n=1) | 90.45 (n=1) | 82.64 (n=1) | 6.31 (n=1) | 1.62 (n=1) | 86.14 (n=1) | 0 (n=1) | 90.43 (n=1) | 6.80 (n=1) | 78.11 (n=1) | 78.02 (n=1) | 90.30 (n=1) | 6.30 (n=1) | 1.69 (n=1) | 77.36 (n=1) | 90.32 (n=1) | 89.88 (n=1) | 6.57 (n=1) | 1.73 (n=1) | 76.55 (n=1) | 89.87 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4740 | 0.5929 | 0.5926 | 0.6257 |
| teacher_conf_gt_band | 0.8831 | 0.9015 | 0.9303 | 0.9470 |
| teacher_conf_pl_band | 0.8433 | 0.8767 | 0.9152 | 0.9373 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2657 | 0.2163 | 0.2155 | 0.2033 |
| conf_wrong_095 | 0.3290 | 0.3362 | 0.4545 | 0.5489 |
| conf_right_095 | 0.4967 | 0.6351 | 0.7004 | 0.7431 |
| ce_lab_in | 0.4657 | 0.2831 | 0.2199 | 0.1755 |
| ce_lab_out | 0.0130 | 0.0030 | 0.0012 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0302 | 0.0130 | 0.0084 | 0.0056 |
| entropy_mean | 0.1517 | 0.0899 | 0.0591 | 0.0406 |
| band_disagreement_mean | 0.0639 | 0.0362 | 0.0267 | 0.0242 |
| view0_err_gt_band | 0.2869 | 0.2205 | 0.2165 | 0.2052 |
| guided_l_fg_cov | 0.6265 | 0.6350 | 0.6169 | 0.6227 |
| guided_u_dst_jsd_ratio | 1.2403 | 1.3872 | 1.4892 | 1.4666 |
| guided_u_src_fg_cov | 0.5823 | 0.6014 | 0.6024 | 0.5992 |
| guided_u_src_jsd_ratio | 1.1993 | 1.4157 | 1.4369 | 1.4657 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.77 | 14000 | 82.38 | 81.67 | 5.50 | 1.65 | 82.77 | 70.88 | 4.99 | 1.48 | 74.08 | 0 | 82.94 | 4.76 | 81.69 | 82.11 | 82.59 | 4.84 | 1.47 | 81.24 | 82.71 | 82.91 | 5.16 | 1.92 | 81.51 | 83.22 |
| mean ± sd | | 82.77 (n=1) | 14000 (n=1) | 82.38 (n=1) | 81.67 (n=1) | 5.50 (n=1) | 1.65 (n=1) | 82.77 (n=1) | 70.88 (n=1) | 4.99 (n=1) | 1.48 (n=1) | 74.08 (n=1) | 0 (n=1) | 82.94 (n=1) | 4.76 (n=1) | 81.69 (n=1) | 82.11 (n=1) | 82.59 (n=1) | 4.84 (n=1) | 1.47 (n=1) | 81.24 (n=1) | 82.71 (n=1) | 82.91 (n=1) | 5.16 (n=1) | 1.92 (n=1) | 81.51 (n=1) | 83.22 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.3159 | 0.5630 | 0.6115 | 0.6349 |
| teacher_conf_gt_band | 0.8323 | 0.9123 | 0.9327 | 0.9426 |
| teacher_conf_pl_band | 0.7499 | 0.8827 | 0.9152 | 0.9275 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.3242 | 0.2163 | 0.1972 | 0.1930 |
| conf_wrong_095 | 0.2876 | 0.3322 | 0.3897 | 0.5079 |
| conf_right_095 | 0.4529 | 0.5189 | 0.6654 | 0.8206 |
| ce_lab_in | 0.6860 | 0.4417 | 0.4014 | 0.3770 |
| ce_lab_out | 0.0142 | 0.0024 | 0.0009 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0237 | 0.0062 | 0.0031 | 0.0021 |
| entropy_mean | 0.1265 | 0.0431 | 0.0263 | 0.0201 |
| band_disagreement_mean | 0.1378 | 0.0520 | 0.0364 | 0.0291 |
| view0_err_gt_band | 0.3757 | 0.2218 | 0.2032 | 0.1953 |
| guided_l_fg_cov | 0.3136 | 0.3012 | 0.2834 | 0.3118 |
| guided_u_dst_jsd_ratio | 1.0484 | 1.0901 | 1.0772 | 1.1563 |
| guided_u_src_fg_cov | 0.3356 | 0.3312 | 0.3718 | 0.3630 |
| guided_u_src_jsd_ratio | 1.0395 | 1.0252 | 1.1881 | 1.1709 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
