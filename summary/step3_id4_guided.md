# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step3_id4_guided`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 89.64 | 10200 | 89.18 | 88.77 | 8.63 | 2.42 | 89.64 | 81.31 | 7.16 | 1.98 | 85.47 | 0 | 89.72 | 6.98 | 75.47 | 75.74 | 89.07 | 10.68 | 2.90 | 74.28 | 90.08 | 89.29 | 7.31 | 2.00 | 75.66 | 89.53 |
| mean ± sd | | 89.64 (n=1) | 10200 (n=1) | 89.18 (n=1) | 88.77 (n=1) | 8.63 (n=1) | 2.42 (n=1) | 89.64 (n=1) | 81.31 (n=1) | 7.16 (n=1) | 1.98 (n=1) | 85.47 (n=1) | 0 (n=1) | 89.72 (n=1) | 6.98 (n=1) | 75.47 (n=1) | 75.74 (n=1) | 89.07 (n=1) | 10.68 (n=1) | 2.90 (n=1) | 74.28 (n=1) | 90.08 (n=1) | 89.29 (n=1) | 7.31 (n=1) | 2.00 (n=1) | 75.66 (n=1) | 89.53 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4740 | 0.5956 | 0.6033 | 0.6374 |
| teacher_conf_gt_band | 0.8831 | 0.9157 | 0.9378 | 0.9489 |
| teacher_conf_pl_band | 0.8433 | 0.8916 | 0.9187 | 0.9377 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2657 | 0.2119 | 0.2101 | 0.1978 |
| conf_wrong_095 | 0.3290 | 0.3656 | 0.4988 | 0.5325 |
| conf_right_095 | 0.4967 | 0.6669 | 0.7709 | 0.7575 |
| ce_lab_in | 0.4657 | 0.2845 | 0.2088 | 0.1733 |
| ce_lab_out | 0.0130 | 0.0028 | 0.0011 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0302 | 0.0134 | 0.0079 | 0.0056 |
| entropy_mean | 0.1517 | 0.0763 | 0.0528 | 0.0383 |
| band_disagreement_mean | 0.0639 | 0.0381 | 0.0278 | 0.0248 |
| view0_err_gt_band | 0.2869 | 0.2168 | 0.2131 | 0.1979 |
| guided_l_fg_cov | 0.8378 | 0.8245 | 0.8268 | 0.8289 |
| guided_u_dst_jsd_ratio | 1.5896 | 2.0495 | 2.2316 | 2.2572 |
| guided_u_src_fg_cov | 0.4751 | 0.4773 | 0.4818 | 0.4774 |
| guided_u_src_jsd_ratio | 1.0118 | 1.0436 | 0.9689 | 0.9481 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 82.75 | 15000 | 82.34 | 81.64 | 7.07 | 2.37 | 82.75 | 70.82 | 5.65 | 2.05 | 74.44 | 0 | 83.14 | 4.55 | 81.53 | 82.23 | 82.75 | 5.65 | 2.05 | 81.53 | 83.14 | 82.80 | 6.20 | 1.96 | 81.63 | 83.20 |
| mean ± sd | | 82.75 (n=1) | 15000 (n=1) | 82.34 (n=1) | 81.64 (n=1) | 7.07 (n=1) | 2.37 (n=1) | 82.75 (n=1) | 70.82 (n=1) | 5.65 (n=1) | 2.05 (n=1) | 74.44 (n=1) | 0 (n=1) | 83.14 (n=1) | 4.55 (n=1) | 81.53 (n=1) | 82.23 (n=1) | 82.75 (n=1) | 5.65 (n=1) | 2.05 (n=1) | 81.53 (n=1) | 83.14 (n=1) | 82.80 (n=1) | 6.20 (n=1) | 1.96 (n=1) | 81.63 (n=1) | 83.20 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.3159 | 0.5535 | 0.6041 | 0.6266 |
| teacher_conf_gt_band | 0.8323 | 0.9264 | 0.9486 | 0.9602 |
| teacher_conf_pl_band | 0.7499 | 0.8983 | 0.9338 | 0.9485 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.3242 | 0.2207 | 0.1996 | 0.1911 |
| conf_wrong_095 | 0.2876 | 0.3517 | 0.5651 | 0.6759 |
| conf_right_095 | 0.4529 | 0.5357 | 0.8467 | 0.9019 |
| ce_lab_in | 0.6860 | 0.4794 | 0.4187 | 0.4017 |
| ce_lab_out | 0.0142 | 0.0023 | 0.0008 | 0.0003 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0237 | 0.0060 | 0.0026 | 0.0016 |
| entropy_mean | 0.1265 | 0.0383 | 0.0205 | 0.0141 |
| band_disagreement_mean | 0.1378 | 0.0540 | 0.0341 | 0.0255 |
| view0_err_gt_band | 0.3757 | 0.2208 | 0.2025 | 0.1923 |
| guided_l_fg_cov | 0.8507 | 0.8489 | 0.8567 | 0.8599 |
| guided_u_dst_jsd_ratio | 1.5848 | 2.0855 | 2.2893 | 2.4133 |
| guided_u_src_fg_cov | 0.4597 | 0.4673 | 0.4570 | 0.4537 |
| guided_u_src_jsd_ratio | 0.9757 | 1.1733 | 1.1916 | 1.2307 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
