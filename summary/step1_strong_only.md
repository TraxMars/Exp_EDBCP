# Multi-seed summary: `/aita_data/home/aita_duanxuelong/Exp_EDBCP/Results_step1_strong_only`

Dice / JC / NSD@2 in %, HD95 / ASD in voxels. Test metrics follow DuCiSC (an empty prediction scores 0 and
counts in the mean); nms1 = largest connected component. Validation medians use 10000 ≤ iteration ≤
15000; worst-case Dice is the lowest per-case test Dice; sd is the sample standard deviation across seeds.

## LA_8l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 90.08 | 13000 | 89.63 | 89.58 | 8.19 | 2.23 | 90.08 | 82.03 | 6.30 | 1.88 | 86.11 | 0 | 90.13 | 6.38 | 76.20 | 76.45 | 90.05 | 6.24 | 1.89 | 76.18 | 90.09 | 90.19 | 7.02 | 1.99 | 76.92 | 90.27 |
| mean ± sd | | 90.08 (n=1) | 13000 (n=1) | 89.63 (n=1) | 89.58 (n=1) | 8.19 (n=1) | 2.23 (n=1) | 90.08 (n=1) | 82.03 (n=1) | 6.30 (n=1) | 1.88 (n=1) | 86.11 (n=1) | 0 (n=1) | 90.13 (n=1) | 6.38 (n=1) | 76.20 (n=1) | 76.45 (n=1) | 90.05 (n=1) | 6.24 (n=1) | 1.89 (n=1) | 76.18 (n=1) | 90.09 (n=1) | 90.19 (n=1) | 7.02 (n=1) | 1.99 (n=1) | 76.92 (n=1) | 90.27 (n=1) |

### LA_8l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| gnorm_sup_b7 | 0.0505 | 0.0525 | 0.0441 | 0.0424 |
| gnorm_pl_b7 | 0.0221 | 0.0172 | 0.0159 | 0.0163 |
| cos_b7 | 0.2655 | 0.5668 | 0.5004 | 0.5636 |
| cos_pl_true_b7 | 0.4873 | 0.3592 | 0.2430 | 0.2078 |
| cos_sup_true_b7 | 0.1875 | 0.2160 | 0.0174 | 0.0645 |
| frac_ch_pl_true_neg_b7 | 0.2891 | 0.2422 | 0.3281 | 0.3125 |
| frac_ch_pl_sup_neg_b7 | 0.3125 | 0.0938 | 0.1250 | 0.1094 |
| ch_rank_corr_b7 | 0.1285 | 0.2040 | 0.0291 | -0.0109 |
| hit_rate_b7 | 0.3913 | 0.2500 | 0.3739 | 0.2727 |
| gnorm_sup_b3 | 0.1444 | 0.1077 | 0.0935 | 0.0884 |
| gnorm_pl_b3 | 0.1145 | 0.0440 | 0.0403 | 0.0381 |
| cos_b3 | 0.1520 | 0.2267 | 0.1642 | 0.1656 |
| cos_pl_true_b3 | 0.4753 | 0.3200 | 0.2364 | 0.2054 |
| cos_sup_true_b3 | 0.0678 | 0.0894 | -0.0174 | 0.0191 |
| frac_ch_pl_true_neg_b3 | 0.1094 | 0.1641 | 0.2266 | 0.2344 |
| frac_ch_pl_sup_neg_b3 | 0.3672 | 0.2344 | 0.2578 | 0.2500 |
| ch_rank_corr_b3 | 0.0952 | 0.1120 | -0.0072 | 0.0247 |
| hit_rate_b3 | 0.1400 | 0.1333 | 0.2222 | 0.2295 |
| ce_pl_in | 0.2471 | 0.1268 | 0.0909 | 0.0767 |
| ce_gt_in | 0.9667 | 1.1029 | 1.4552 | 1.4192 |
| ce_pl_out | 0.0610 | 0.0099 | 0.0044 | 0.0028 |
| ce_gt_out | 0.0858 | 0.0440 | 0.0434 | 0.0256 |
| band_iou | 0.4476 | 0.5960 | 0.5969 | 0.6198 |
| teacher_conf_gt_band | 0.8979 | 0.9418 | 0.9658 | 0.9723 |
| teacher_conf_pl_band | 0.8738 | 0.9277 | 0.9573 | 0.9671 |
| gt_band_fraction | 0.1010 | 0.1024 | 0.1058 | 0.1028 |
| teacher_err_gt_band | 0.2823 | 0.2139 | 0.2189 | 0.2028 |
| conf_wrong_095 | 0.4141 | 0.5931 | 0.6841 | 0.7245 |
| conf_right_095 | 0.6414 | 0.8059 | 0.8834 | 0.9123 |
| ce_lab_in | 0.4757 | 0.2879 | 0.2143 | 0.1706 |
| ce_lab_out | 0.0275 | 0.0018 | 0.0005 | 0.0001 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.

## Pancreas_6l

| seed | iters | best val Dice | @iter | last-5 val Dice | val Dice med 10k-15k | val HD95 med | val ASD med | test Dice | test JC | test HD95 | test ASD | worst-case Dice | empty pred. | nms1 Dice | nms1 HD95 | test NSD@2 | nms1 NSD@2 | final student nms0 Dice | final student nms0 HD95 | final student nms0 ASD | final student nms0 NSD@2 | final student nms1 Dice | final teacher nms0 Dice | final teacher nms0 HD95 | final teacher nms0 ASD | final teacher nms0 NSD@2 | final teacher nms1 Dice |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 15000 | 81.61 | 10600 | 80.11 | 80.96 | 7.75 | 2.14 | 81.61 | 69.30 | 5.55 | 1.61 | 72.01 | 0 | 81.22 | 7.52 | 78.53 | 78.23 | 77.15 | 10.29 | 3.04 | 70.69 | 77.02 | 80.77 | 6.17 | 1.88 | 77.52 | 80.38 |
| mean ± sd | | 81.61 (n=1) | 10600 (n=1) | 80.11 (n=1) | 80.96 (n=1) | 7.75 (n=1) | 2.14 (n=1) | 81.61 (n=1) | 69.30 (n=1) | 5.55 (n=1) | 1.61 (n=1) | 72.01 (n=1) | 0 (n=1) | 81.22 (n=1) | 7.52 (n=1) | 78.53 (n=1) | 78.23 (n=1) | 77.15 (n=1) | 10.29 (n=1) | 3.04 (n=1) | 70.69 (n=1) | 77.02 (n=1) | 80.77 (n=1) | 6.17 (n=1) | 1.88 (n=1) | 77.52 (n=1) | 80.38 (n=1) |

### Pancreas_6l: diagnostics, median per phase

| diagnostic | 0k–2k | 2k–6k | 6k–10k | 10k–15k |
|---|---|---|---|---|
| gnorm_sup_b7 | 0.0866 | 0.0547 | 0.0475 | 0.0450 |
| gnorm_pl_b7 | 0.0338 | 0.0287 | 0.0287 | 0.0251 |
| cos_b7 | 0.1522 | 0.1782 | 0.2430 | 0.1323 |
| cos_pl_true_b7 | 0.4683 | 0.3815 | 0.2275 | 0.0698 |
| cos_sup_true_b7 | 0.2935 | 0.0547 | 0.0197 | 0.0556 |
| frac_ch_pl_true_neg_b7 | 0.0781 | 0.1484 | 0.2266 | 0.3906 |
| frac_ch_pl_sup_neg_b7 | 0.2422 | 0.2812 | 0.2578 | 0.3516 |
| ch_rank_corr_b7 | 0.1770 | 0.0922 | -0.0083 | 0.0248 |
| hit_rate_b7 | 0.0833 | 0.1429 | 0.1475 | 0.3653 |
| gnorm_sup_b3 | 0.1893 | 0.0840 | 0.0720 | 0.0809 |
| gnorm_pl_b3 | 0.1677 | 0.0583 | 0.0434 | 0.0367 |
| cos_b3 | 0.0924 | 0.0573 | 0.0608 | 0.0357 |
| cos_pl_true_b3 | 0.6813 | 0.4000 | 0.2490 | 0.0983 |
| cos_sup_true_b3 | 0.0661 | 0.0287 | 0.0074 | 0.0157 |
| frac_ch_pl_true_neg_b3 | 0.0078 | 0.0703 | 0.1719 | 0.3203 |
| frac_ch_pl_sup_neg_b3 | 0.3516 | 0.3984 | 0.3828 | 0.4219 |
| ch_rank_corr_b3 | 0.0905 | 0.0261 | 0.0241 | 0.0087 |
| hit_rate_b3 | 0.0000 | 0.0877 | 0.1583 | 0.3009 |
| ce_pl_in | 0.5364 | 0.2203 | 0.1306 | 0.1068 |
| ce_gt_in | 1.3078 | 1.2070 | 1.1869 | 1.3011 |
| ce_pl_out | 0.0529 | 0.0105 | 0.0041 | 0.0028 |
| ce_gt_out | 0.0533 | 0.0181 | 0.0100 | 0.0110 |
| band_iou | 0.2784 | 0.5420 | 0.6098 | 0.5844 |
| teacher_conf_gt_band | 0.9192 | 0.9496 | 0.9656 | 0.9723 |
| teacher_conf_pl_band | 0.9031 | 0.9339 | 0.9556 | 0.9613 |
| gt_band_fraction | 0.0559 | 0.0546 | 0.0550 | 0.0510 |
| teacher_err_gt_band | 0.3334 | 0.2284 | 0.2034 | 0.2090 |
| conf_wrong_095 | 0.4335 | 0.5970 | 0.6783 | 0.7131 |
| conf_right_095 | 0.7312 | 0.8298 | 0.8991 | 0.9104 |
| ce_lab_in | 0.7544 | 0.5298 | 0.4864 | 0.4550 |
| ce_lab_out | 0.0191 | 0.0022 | 0.0008 | 0.0002 |

300 diagnostic rows from 1 seed(s); phases are (start, end] iterations.
