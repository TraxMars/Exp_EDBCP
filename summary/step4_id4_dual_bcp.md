# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step4_id4_dual_bcp`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.73 | 14800 | 90.11 | 89.87 | 8.03 | 2.41 | 90.73 | 83.09 | 5.91 | 1.86 | 86.75 | 0 | 90.89 | 5.45 | 79.43 | 79.97 | 90.27 | 9.69 | 2.71 | 78.07 | 90.86 | 90.31 | 7.50 | 2.26 | 78.32 | 90.69 |
| mean ± sd | | 90.73 (n=1) | 14800 (n=1) | 90.11 (n=1) | 89.87 (n=1) | 8.03 (n=1) | 2.41 (n=1) | 90.73 (n=1) | 83.09 (n=1) | 5.91 (n=1) | 1.86 (n=1) | 86.75 (n=1) | 0 (n=1) | 90.89 (n=1) | 5.45 (n=1) | 79.43 (n=1) | 79.97 (n=1) | 90.27 (n=1) | 9.69 (n=1) | 2.71 (n=1) | 78.07 (n=1) | 90.86 (n=1) | 90.31 (n=1) | 7.50 (n=1) | 2.26 (n=1) | 78.32 (n=1) | 90.69 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.4727 | 0.6074 | 0.6156 | 0.6490 |
| teacher_conf_gt_band | 0.8802 | 0.9204 | 0.9400 | 0.9504 |
| teacher_conf_pl_band | 0.8471 | 0.8971 | 0.9244 | 0.9423 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2678 | 0.2070 | 0.2059 | 0.1919 |
| conf_wrong_095 | 0.3148 | 0.3818 | 0.4997 | 0.5277 |
| conf_right_095 | 0.5056 | 0.6937 | 0.7771 | 0.7991 |
| ce_lab_in | 0.4757 | 0.2806 | 0.2074 | 0.1657 |
| ce_lab_out | 0.0275 | 0.0018 | 0.0006 | 0.0002 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### LA_8l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0300 | 0.0117 | 0.0073 | 0.0048 |
| entropy_mean | 0.1450 | 0.0739 | 0.0493 | 0.0360 |
| band_disagreement_mean | 0.0626 | 0.0382 | 0.0262 | 0.0228 |
| view0_err_gt_band | 0.2854 | 0.2129 | 0.2071 | 0.1932 |
| guided_l_fg_cov | 0.6266 | 0.6219 | 0.6161 | 0.6161 |
| guided_u_dst_jsd_ratio | 1.2512 | 1.3676 | 1.4441 | 1.3958 |
| guided_u_src_fg_cov | 0.5899 | 0.5768 | 0.6128 | 0.6058 |
| guided_u_src_jsd_ratio | 1.2267 | 1.3654 | 1.4784 | 1.4600 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 83.22 | 12600 | 82.68 | 82.65 | 5.80 | 2.18 | 83.22 | 71.52 | 5.52 | 1.82 | 74.34 | 0 | 83.34 | 4.91 | 81.95 | 82.27 | 83.03 | 6.81 | 2.79 | 81.53 | 83.45 | 83.17 | 6.28 | 2.27 | 82.27 | 83.50 |
| mean ± sd | | 83.22 (n=1) | 12600 (n=1) | 82.68 (n=1) | 82.65 (n=1) | 5.80 (n=1) | 2.18 (n=1) | 83.22 (n=1) | 71.52 (n=1) | 5.52 (n=1) | 1.82 (n=1) | 74.34 (n=1) | 0 (n=1) | 83.34 (n=1) | 4.91 (n=1) | 81.95 (n=1) | 82.27 (n=1) | 83.03 (n=1) | 6.81 (n=1) | 2.79 (n=1) | 81.53 (n=1) | 83.45 (n=1) | 83.17 (n=1) | 6.28 (n=1) | 2.27 (n=1) | 82.27 (n=1) | 83.50 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| ce_pl_in | — | — | — | — |
| ce_gt_in | — | — | — | — |
| ce_pl_out | — | — | — | — |
| ce_gt_out | — | — | — | — |
| band_iou | 0.3998 | 0.5597 | 0.6312 | 0.6406 |
| teacher_conf_gt_band | 0.8452 | 0.9196 | 0.9445 | 0.9568 |
| teacher_conf_pl_band | 0.7982 | 0.8956 | 0.9329 | 0.9458 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0559 | 0.0528 |
| teacher_err_gt_band | 0.2998 | 0.2159 | 0.1941 | 0.1911 |
| conf_wrong_095 | 0.2898 | 0.4221 | 0.4854 | 0.6076 |
| conf_right_095 | 0.4970 | 0.5932 | 0.7590 | 0.8767 |
| ce_lab_in | 0.7544 | 0.5023 | 0.4170 | 0.3827 |
| ce_lab_out | 0.0191 | 0.0023 | 0.0007 | 0.0002 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

### Pancreas_6l: debias metrics, median per phase

| debias metric | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| disagreement_mean | 0.0236 | 0.0087 | 0.0037 | 0.0021 |
| entropy_mean | 0.0993 | 0.0383 | 0.0226 | 0.0160 |
| band_disagreement_mean | 0.1434 | 0.0703 | 0.0374 | 0.0267 |
| view0_err_gt_band | 0.3305 | 0.2228 | 0.1944 | 0.1917 |
| guided_l_fg_cov | 0.3023 | 0.3221 | 0.2731 | 0.2705 |
| guided_u_dst_jsd_ratio | 1.0677 | 1.0221 | 1.1042 | 1.0977 |
| guided_u_src_fg_cov | 0.2828 | 0.3559 | 0.4017 | 0.3578 |
| guided_u_src_jsd_ratio | 1.0247 | 1.0910 | 1.1436 | 1.0781 |

1501 debias metric rows from 1 seed(s); phases are (start, end] iterations.
