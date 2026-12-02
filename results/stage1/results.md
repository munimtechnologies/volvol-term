# Vol-of-vol term structure from 1 day to 1 year: results

Run 2026-11-28T02:11:21+00:00. Pre-registration: PREREG.md. Verdict (primary sample A_daily): **power law holds down to one day**

## A_daily

888 pairs, 2022-05-16 to 2026-11-25, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2010 | 0.2449 | -0.35 | 0.1849 | 0.1829 | 0.1849 | 0.1199 |
| VIX9D | 9 | 0.0813 | 0.1161 | -0.12 | 0.0847 | 0.0838 | 0.0847 | 0.1060 |
| VIX | 30 | 0.0505 | 0.0754 | -0.09 | 0.0508 | 0.0503 | 0.0508 | 0.0787 |
| VIX3M | 93 | 0.0318 | 0.0474 | -0.09 | 0.0305 | 0.0302 | 0.0305 | 0.0392 |
| VIX6M | 184 | 0.0218 | 0.0337 | -0.11 | 0.0222 | 0.0220 | 0.0222 | 0.0209 |
| VIX1Y | 365 | 0.0151 | 0.0237 | -0.18 | 0.0161 | 0.0159 | 0.0161 | 0.0106 |

Rough H (all tenors) 0.01, SSE 0.0150; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0150; exponential kappa 0.0316/d, SSE 0.7055.

ln(observed / rough extrapolation from the long end): 1 d: 0.094, 9 d: -0.031

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.020 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.538 | 0.666 | 0.789 |
| log_ratio_1d | -0.041 | 0.094 | 0.214 |
| log_ratio_9d | -0.108 | -0.024 | 0.059 |

Share of bootstrap draws with TSPL eps > 0: 0.005

## A_daily_noFOMC

781 pairs, 2022-05-16 to 2026-11-25, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.1862 | 0.2330 | -0.37 | 0.1762 | 0.1757 | 0.1762 | 0.1108 |
| VIX9D | 9 | 0.0773 | 0.1103 | -0.14 | 0.0807 | 0.0805 | 0.0807 | 0.0986 |
| VIX | 30 | 0.0485 | 0.0735 | -0.11 | 0.0484 | 0.0483 | 0.0484 | 0.0743 |
| VIX3M | 93 | 0.0299 | 0.0469 | -0.12 | 0.0290 | 0.0290 | 0.0290 | 0.0380 |
| VIX6M | 184 | 0.0211 | 0.0337 | -0.13 | 0.0212 | 0.0211 | 0.0212 | 0.0204 |
| VIX1Y | 365 | 0.0147 | 0.0235 | -0.21 | 0.0153 | 0.0153 | 0.0153 | 0.0103 |

Rough H (all tenors) 0.01, SSE 0.0077; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0077; exponential kappa 0.0299/d, SSE 0.6918.

ln(observed / rough extrapolation from the long end): 1 d: 0.058, 9 d: -0.040

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.020 |
| rough_H | 0.010 | 0.010 | 0.030 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.539 | 0.663 | 0.784 |
| log_ratio_1d | -0.064 | 0.072 | 0.199 |
| log_ratio_9d | -0.113 | -0.019 | 0.079 |

Share of bootstrap draws with TSPL eps > 0: 0.008

## A_weekly

1093 pairs, 2022-05-13 to 2026-11-25, step 7 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2883 | 0.3300 | -0.36 | 0.2728 | 0.2615 | 0.2728 | 0.2062 |
| VIX9D | 9 | 0.1778 | 0.2117 | -0.25 | 0.1586 | 0.1520 | 0.1586 | 0.1879 |
| VIX | 30 | 0.1077 | 0.1460 | -0.24 | 0.1048 | 0.1005 | 0.1048 | 0.1493 |
| VIX3M | 93 | 0.0666 | 0.0956 | -0.21 | 0.0668 | 0.0640 | 0.0668 | 0.0842 |
| VIX6M | 184 | 0.0468 | 0.0680 | -0.18 | 0.0498 | 0.0478 | 0.0498 | 0.0472 |
| VIX1Y | 365 | 0.0323 | 0.0450 | -0.18 | 0.0367 | 0.0352 | 0.0367 | 0.0241 |

Rough H (all tenors) 0.01, SSE 0.0377; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0377; exponential kappa 0.0237/d, SSE 0.3624.

ln(observed / rough extrapolation from the long end): 1 d: 0.097, 9 d: 0.156

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.010 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.214 | 0.322 | 0.413 |
| log_ratio_1d | -0.008 | 0.116 | 0.224 |
| log_ratio_9d | 0.050 | 0.150 | 0.254 |

Share of bootstrap draws with TSPL eps > 0: 0.009

## A_daily_live

703 pairs, 2023-04-24 to 2026-11-25, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2220 | 0.2497 | -0.34 | 0.1896 | 0.1816 | 0.1896 | 0.1354 |
| VIX9D | 9 | 0.0883 | 0.1240 | -0.12 | 0.0869 | 0.0832 | 0.0869 | 0.1171 |
| VIX | 30 | 0.0539 | 0.0803 | -0.08 | 0.0521 | 0.0499 | 0.0521 | 0.0827 |
| VIX3M | 93 | 0.0315 | 0.0496 | -0.07 | 0.0313 | 0.0299 | 0.0313 | 0.0383 |
| VIX6M | 184 | 0.0209 | 0.0348 | -0.08 | 0.0228 | 0.0218 | 0.0228 | 0.0199 |
| VIX1Y | 365 | 0.0145 | 0.0241 | -0.16 | 0.0165 | 0.0158 | 0.0165 | 0.0101 |

Rough H (all tenors) 0.01, SSE 0.0504; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0504; exponential kappa 0.0376/d, SSE 0.6803.

ln(observed / rough extrapolation from the long end): 1 d: 0.201, 9 d: 0.060

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.010 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.455 | 0.626 | 0.782 |
| log_ratio_1d | 0.071 | 0.202 | 0.332 |
| log_ratio_9d | -0.047 | 0.059 | 0.164 |

Share of bootstrap draws with TSPL eps > 0: 0.000

## B_daily_2011

3128 pairs, 2011-01-04 to 2026-11-25, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX9D | 9 | 0.0876 | 0.1179 | -0.09 | 0.0897 | 0.0902 | 0.0897 | 0.0726 |
| VIX | 30 | 0.0560 | 0.0755 | -0.07 | 0.0538 | 0.0541 | 0.0538 | 0.0620 |
| VIX3M | 93 | 0.0338 | 0.0469 | -0.08 | 0.0323 | 0.0325 | 0.0323 | 0.0408 |
| VIX6M | 184 | 0.0229 | 0.0334 | -0.07 | 0.0235 | 0.0236 | 0.0235 | 0.0253 |
| VIX1Y | 365 | 0.0164 | 0.0242 | -0.12 | 0.0170 | 0.0171 | 0.0170 | 0.0134 |

Rough H (all tenors) 0.01, SSE 0.0060; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0060; exponential kappa 0.0158/d, SSE 0.1322.

ln(observed / rough extrapolation from the long end): 9 d: -0.029

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.020 |
| tspl_eps | 0.000 | 0.000 | 0.250 |
| sse_exp_minus_rough | 0.106 | 0.129 | 0.152 |
| log_ratio_9d | -0.069 | -0.029 | 0.016 |

Share of bootstrap draws with TSPL eps > 0: 0.196

## Pre-registered predictions

- P1_robust_sd_strictly_falls_with_tenor: True
- P2_long_H_in_0.02_0.30: False
- P3_1d_below_rough_extrapolation: False
- P4_tspl_eps_positive: False
- P5_rough_beats_exponential: True
- P6_negative_lag1_VIX1D_VIX9D: True
- P7_B_rough_H_within_0.10_of_A_long_H: True
- P8_same_side_noFOMC_and_weekly: True
