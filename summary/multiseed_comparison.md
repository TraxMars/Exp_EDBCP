# 三种子确认

按 42、500、1337 逐项列出，汇总为均值 ± 样本标准差。
seed 42 使用历史结果。根据 Results_step1b_control/status.json，strong_bcp 的 LA 从第 1000 步、Pancreas 从第 1 步断点续训。id4_rand 来自 Step 3。

## LA 8L

|配置|模型|后处理|指标|42|500|1337|均值 ± SD|
|---|---|---|---|---:|---:|---:|---:|
|strong_bcp|best Student|nms0|Dice (%)|90.55|90.30|89.92|90.26 ± 0.32|
|strong_bcp|best Student|nms0|HD95 (体素)|7.24|6.85|7.85|7.32 ± 0.50|
|strong_bcp|best Student|nms0|ASD (体素)|2.24|1.99|2.24|2.16 ± 0.14|
|strong_bcp|best Student|nms0|NSD@2 (%)|78.28|78.45|77.89|78.21 ± 0.29|
|strong_bcp|best Student|nms1|Dice (%)|90.89|90.49|90.18|90.52 ± 0.36|
|strong_bcp|best Student|nms1|HD95 (体素)|5.57|6.36|6.89|6.27 ± 0.66|
|strong_bcp|best Student|nms1|ASD (体素)|1.60|1.67|1.59|1.62 ± 0.05|
|strong_bcp|best Student|nms1|NSD@2 (%)|79.57|78.90|78.83|79.10 ± 0.41|
|strong_bcp|final Student|nms0|Dice (%)|89.90|89.63|89.92|89.81 ± 0.16|
|strong_bcp|final Student|nms0|HD95 (体素)|11.97|10.21|7.85|10.01 ± 2.07|
|strong_bcp|final Student|nms0|ASD (体素)|3.37|2.82|2.24|2.81 ± 0.57|
|strong_bcp|final Student|nms0|NSD@2 (%)|76.31|77.20|77.89|77.13 ± 0.79|
|strong_bcp|final Student|nms1|Dice (%)|90.81|90.09|90.18|90.36 ± 0.39|
|strong_bcp|final Student|nms1|HD95 (体素)|5.83|7.32|6.89|6.68 ± 0.77|
|strong_bcp|final Student|nms1|ASD (体素)|1.71|1.90|1.59|1.73 ± 0.16|
|strong_bcp|final Student|nms1|NSD@2 (%)|79.01|78.18|78.83|78.67 ± 0.44|
|strong_bcp|final Teacher|nms0|Dice (%)|90.15|90.06|89.84|90.02 ± 0.16|
|strong_bcp|final Teacher|nms0|HD95 (体素)|8.66|8.89|7.05|8.20 ± 1.00|
|strong_bcp|final Teacher|nms0|ASD (体素)|2.55|2.27|2.12|2.31 ± 0.22|
|strong_bcp|final Teacher|nms0|NSD@2 (%)|77.36|77.76|77.42|77.51 ± 0.21|
|strong_bcp|final Teacher|nms1|Dice (%)|90.56|90.39|90.12|90.36 ± 0.22|
|strong_bcp|final Teacher|nms1|HD95 (体素)|6.66|6.74|6.38|6.59 ± 0.19|
|strong_bcp|final Teacher|nms1|ASD (体素)|1.86|1.63|1.62|1.70 ± 0.14|
|strong_bcp|final Teacher|nms1|NSD@2 (%)|78.70|78.33|78.38|78.47 ± 0.20|
|strong_bcp|验证|—|末 5 次 Dice (%)|89.96|89.47|89.36|89.60 ± 0.32|
|strong_bcp|验证|—|best @iter|14600.00|14600.00|15000.00|14733.33 ± 230.94|
|strong_bcp|诊断|10k–15k|teacher_err_gt_band|0.1960|0.2109|0.1966|0.2012 ± 0.0084|
|strong_bcp|诊断|10k–15k|conf_wrong_095|0.5800|0.5806|0.5814|0.5807 ± 0.0007|
|strong_bcp|诊断|10k–15k|band_iou|0.6428|0.6066|0.6348|0.6281 ± 0.0190|
|id4_rand|best Student|nms0|Dice (%)|90.40|90.26|90.41|90.36 ± 0.09|
|id4_rand|best Student|nms0|HD95 (体素)|5.92|7.57|6.22|6.57 ± 0.88|
|id4_rand|best Student|nms0|ASD (体素)|1.84|2.14|1.68|1.89 ± 0.24|
|id4_rand|best Student|nms0|NSD@2 (%)|78.40|77.92|78.09|78.14 ± 0.24|
|id4_rand|best Student|nms1|Dice (%)|90.44|90.57|90.41|90.47 ± 0.09|
|id4_rand|best Student|nms1|HD95 (体素)|5.99|6.62|6.83|6.48 ± 0.44|
|id4_rand|best Student|nms1|ASD (体素)|1.65|1.57|1.61|1.61 ± 0.04|
|id4_rand|best Student|nms1|NSD@2 (%)|78.55|78.83|78.01|78.46 ± 0.42|
|id4_rand|final Student|nms0|Dice (%)|90.38|88.65|90.00|89.68 ± 0.91|
|id4_rand|final Student|nms0|HD95 (体素)|7.25|14.50|8.00|9.92 ± 3.99|
|id4_rand|final Student|nms0|ASD (体素)|2.27|3.86|2.20|2.78 ± 0.94|
|id4_rand|final Student|nms0|NSD@2 (%)|77.79|75.00|77.34|76.71 ± 1.50|
|id4_rand|final Student|nms1|Dice (%)|90.85|90.61|90.36|90.61 ± 0.24|
|id4_rand|final Student|nms1|HD95 (体素)|5.45|6.71|6.78|6.31 ± 0.75|
|id4_rand|final Student|nms1|ASD (体素)|1.60|1.63|1.62|1.62 ± 0.02|
|id4_rand|final Student|nms1|NSD@2 (%)|79.05|78.70|78.45|78.73 ± 0.30|
|id4_rand|final Teacher|nms0|Dice (%)|90.26|89.96|90.18|90.13 ± 0.15|
|id4_rand|final Teacher|nms0|HD95 (体素)|6.85|9.35|6.55|7.59 ± 1.54|
|id4_rand|final Teacher|nms0|ASD (体素)|2.01|2.73|1.87|2.20 ± 0.46|
|id4_rand|final Teacher|nms0|NSD@2 (%)|77.62|77.05|77.66|77.44 ± 0.34|
|id4_rand|final Teacher|nms1|Dice (%)|90.56|90.71|90.25|90.51 ± 0.24|
|id4_rand|final Teacher|nms1|HD95 (体素)|6.18|6.32|6.43|6.31 ± 0.13|
|id4_rand|final Teacher|nms1|ASD (体素)|1.60|1.62|1.68|1.63 ± 0.04|
|id4_rand|final Teacher|nms1|NSD@2 (%)|78.33|79.06|77.97|78.46 ± 0.56|
|id4_rand|验证|—|末 5 次 Dice (%)|89.84|89.44|90.06|89.78 ± 0.31|
|id4_rand|验证|—|best @iter|13600.00|13200.00|14600.00|13800.00 ± 721.11|
|id4_rand|诊断|10k–15k|teacher_err_gt_band|0.1965|0.1956|0.1974|0.1965 ± 0.0009|
|id4_rand|诊断|10k–15k|view0_err_gt_band|0.1968|0.1965|0.1989|0.1974 ± 0.0013|
|id4_rand|诊断|10k–15k|conf_wrong_095|0.5165|0.5072|0.5358|0.5198 ± 0.0146|
|id4_rand|诊断|10k–15k|band_iou|0.6431|0.6313|0.6368|0.6371 ± 0.0059|
|id4_rand|诊断|10k–15k|band_disagreement_mean|0.0238|0.0183|0.0185|0.0202 ± 0.0031|
|id4_rand|诊断|10k–15k|guided_l_fg_cov|0.6227|0.6296|0.6183|0.6235 ± 0.0057|
|id4_rand|诊断|10k–15k|guided_u_dst_jsd_ratio|1.4459|1.4027|1.3690|1.4059 ± 0.0385|
|id4_rand|诊断|10k–15k|guided_u_src_fg_cov|0.5972|0.5944|0.5896|0.5937 ± 0.0038|
|id4_rand|诊断|10k–15k|guided_u_src_jsd_ratio|1.4638|1.4178|1.3641|1.4152 ± 0.0499|

## Pancreas 6L

|配置|模型|后处理|指标|42|500|1337|均值 ± SD|
|---|---|---|---|---:|---:|---:|---:|
|strong_bcp|best Student|nms0|Dice (%)|82.78|82.35|82.14|82.42 ± 0.33|
|strong_bcp|best Student|nms0|HD95 (体素)|5.06|5.63|6.93|5.87 ± 0.96|
|strong_bcp|best Student|nms0|ASD (体素)|1.48|1.99|2.83|2.10 ± 0.68|
|strong_bcp|best Student|nms0|NSD@2 (%)|81.03|79.93|80.22|80.39 ± 0.57|
|strong_bcp|best Student|nms1|Dice (%)|82.23|82.71|82.82|82.59 ± 0.31|
|strong_bcp|best Student|nms1|HD95 (体素)|6.71|5.03|4.76|5.50 ± 1.06|
|strong_bcp|best Student|nms1|ASD (体素)|1.12|1.37|1.28|1.26 ± 0.13|
|strong_bcp|best Student|nms1|NSD@2 (%)|80.65|80.73|81.58|80.99 ± 0.52|
|strong_bcp|final Student|nms0|Dice (%)|82.29|81.42|82.01|81.90 ± 0.44|
|strong_bcp|final Student|nms0|HD95 (体素)|6.16|5.92|5.36|5.81 ± 0.41|
|strong_bcp|final Student|nms0|ASD (体素)|2.02|1.65|1.48|1.72 ± 0.28|
|strong_bcp|final Student|nms0|NSD@2 (%)|80.93|79.16|80.20|80.10 ± 0.89|
|strong_bcp|final Student|nms1|Dice (%)|82.75|81.67|82.16|82.20 ± 0.54|
|strong_bcp|final Student|nms1|HD95 (体素)|5.08|5.59|5.19|5.29 ± 0.27|
|strong_bcp|final Student|nms1|ASD (体素)|1.30|1.38|1.23|1.30 ± 0.08|
|strong_bcp|final Student|nms1|NSD@2 (%)|81.69|79.60|80.55|80.61 ± 1.05|
|strong_bcp|final Teacher|nms0|Dice (%)|82.50|82.38|82.38|82.42 ± 0.07|
|strong_bcp|final Teacher|nms0|HD95 (体素)|6.40|5.64|5.60|5.88 ± 0.45|
|strong_bcp|final Teacher|nms0|ASD (体素)|2.60|1.93|1.73|2.09 ± 0.46|
|strong_bcp|final Teacher|nms0|NSD@2 (%)|81.35|80.73|80.67|80.92 ± 0.38|
|strong_bcp|final Teacher|nms1|Dice (%)|83.14|82.73|82.53|82.80 ± 0.31|
|strong_bcp|final Teacher|nms1|HD95 (体素)|5.00|4.96|5.39|5.12 ± 0.24|
|strong_bcp|final Teacher|nms1|ASD (体素)|1.25|1.20|1.40|1.28 ± 0.11|
|strong_bcp|final Teacher|nms1|NSD@2 (%)|82.60|81.45|81.01|81.69 ± 0.82|
|strong_bcp|验证|—|末 5 次 Dice (%)|81.83|81.86|80.96|81.55 ± 0.51|
|strong_bcp|验证|—|best @iter|11200.00|14800.00|13200.00|13066.67 ± 1803.70|
|strong_bcp|诊断|10k–15k|teacher_err_gt_band|0.1947|0.1966|0.1897|0.1937 ± 0.0036|
|strong_bcp|诊断|10k–15k|conf_wrong_095|0.7140|0.5924|0.6552|0.6539 ± 0.0608|
|strong_bcp|诊断|10k–15k|band_iou|0.6203|0.6069|0.6310|0.6194 ± 0.0121|
|id4_rand|best Student|nms0|Dice (%)|82.91|82.46|82.50|82.62 ± 0.25|
|id4_rand|best Student|nms0|HD95 (体素)|4.93|6.73|5.75|5.80 ± 0.90|
|id4_rand|best Student|nms0|ASD (体素)|1.63|2.02|1.93|1.86 ± 0.21|
|id4_rand|best Student|nms0|NSD@2 (%)|81.48|81.02|81.35|81.28 ± 0.24|
|id4_rand|best Student|nms1|Dice (%)|83.14|82.79|82.84|82.92 ± 0.19|
|id4_rand|best Student|nms1|HD95 (体素)|4.56|4.94|4.89|4.80 ± 0.20|
|id4_rand|best Student|nms1|ASD (体素)|1.22|1.41|1.24|1.29 ± 0.11|
|id4_rand|best Student|nms1|NSD@2 (%)|82.05|81.74|82.07|81.95 ± 0.19|
|id4_rand|final Student|nms0|Dice (%)|82.91|81.89|81.49|82.09 ± 0.73|
|id4_rand|final Student|nms0|HD95 (体素)|4.93|8.97|7.55|7.15 ± 2.05|
|id4_rand|final Student|nms0|ASD (体素)|1.63|2.88|2.89|2.47 ± 0.73|
|id4_rand|final Student|nms0|NSD@2 (%)|81.48|79.89|79.60|80.32 ± 1.01|
|id4_rand|final Student|nms1|Dice (%)|83.14|82.38|82.04|82.52 ± 0.56|
|id4_rand|final Student|nms1|HD95 (体素)|4.56|5.79|5.83|5.39 ± 0.72|
|id4_rand|final Student|nms1|ASD (体素)|1.22|1.68|1.68|1.53 ± 0.27|
|id4_rand|final Student|nms1|NSD@2 (%)|82.05|80.90|80.69|81.22 ± 0.73|
|id4_rand|final Teacher|nms0|Dice (%)|82.77|82.15|81.66|82.19 ± 0.56|
|id4_rand|final Teacher|nms0|HD95 (体素)|5.67|7.19|7.27|6.71 ± 0.90|
|id4_rand|final Teacher|nms0|ASD (体素)|2.23|2.21|2.69|2.38 ± 0.27|
|id4_rand|final Teacher|nms0|NSD@2 (%)|81.50|80.61|79.93|80.68 ± 0.79|
|id4_rand|final Teacher|nms1|Dice (%)|83.22|82.48|82.15|82.62 ± 0.55|
|id4_rand|final Teacher|nms1|HD95 (体素)|4.61|5.57|5.83|5.34 ± 0.64|
|id4_rand|final Teacher|nms1|ASD (体素)|1.22|1.54|1.65|1.47 ± 0.22|
|id4_rand|final Teacher|nms1|NSD@2 (%)|82.58|81.34|80.90|81.61 ± 0.87|
|id4_rand|验证|—|末 5 次 Dice (%)|82.23|81.01|81.86|81.70 ± 0.63|
|id4_rand|验证|—|best @iter|15000.00|12000.00|14400.00|13800.00 ± 1587.45|
|id4_rand|诊断|10k–15k|teacher_err_gt_band|0.1910|0.1952|0.1905|0.1922 ± 0.0026|
|id4_rand|诊断|10k–15k|view0_err_gt_band|0.1922|0.1968|0.1927|0.1939 ± 0.0025|
|id4_rand|诊断|10k–15k|conf_wrong_095|0.6814|0.5459|0.5898|0.6057 ± 0.0691|
|id4_rand|诊断|10k–15k|band_iou|0.6369|0.6257|0.6368|0.6331 ± 0.0064|
|id4_rand|诊断|10k–15k|band_disagreement_mean|0.0242|0.0416|0.0276|0.0311 ± 0.0092|
|id4_rand|诊断|10k–15k|guided_l_fg_cov|0.3118|0.2821|0.2922|0.2954 ± 0.0151|
|id4_rand|诊断|10k–15k|guided_u_dst_jsd_ratio|1.1920|1.0282|1.0975|1.1059 ± 0.0822|
|id4_rand|诊断|10k–15k|guided_u_src_fg_cov|0.3645|0.3159|0.3529|0.3444 ± 0.0254|
|id4_rand|诊断|10k–15k|guided_u_src_jsd_ratio|1.1281|1.0412|1.1259|1.0984 ± 0.0495|

## Summary

For best Student test nms0 Dice, `id4_rand` is descriptively higher than `strong_bcp` by 0.10 pp on LA (90.36 ± 0.09% vs. 90.26 ± 0.32%) and 0.20 pp on Pancreas (82.62 ± 0.25% vs. 82.42 ± 0.33%). With three seeds, these small differences do not establish a reliable method advantage. The seed-42 `id4_soft` and `id4_dual_bcp` results are reported separately and remain single-seed comparisons. LA/Pancreas use `test.list` for both checkpoint selection and reporting, so these values are internal development comparisons rather than independent final-test estimates.
