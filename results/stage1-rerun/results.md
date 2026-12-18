# Vol-of-vol term structure from 1 day to 1 year: results

Run 2026-12-18T04:08:24+00:00. Pre-registration: PREREG.md. Verdict (primary sample A_daily): **power law holds down to one day**

## A_daily

899 pairs, 2022-05-16 to 2026-12-17, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2005 | 0.2439 | -0.35 | 0.1865 | 0.1851 | 0.1865 | 0.1173 |
| VIX9D | 9 | 0.0819 | 0.1165 | -0.13 | 0.0855 | 0.0848 | 0.0855 | 0.1044 |
| VIX | 30 | 0.0512 | 0.0761 | -0.09 | 0.0513 | 0.0509 | 0.0513 | 0.0786 |
| VIX3M | 93 | 0.0323 | 0.0479 | -0.09 | 0.0307 | 0.0305 | 0.0307 | 0.0402 |
| VIX6M | 184 | 0.0223 | 0.0341 | -0.11 | 0.0224 | 0.0222 | 0.0224 | 0.0216 |
| VIX1Y | 365 | 0.0151 | 0.0238 | -0.18 | 0.0162 | 0.0161 | 0.0162 | 0.0109 |

Rough H (all tenors) 0.01, SSE 0.0145; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0145; exponential kappa 0.0299/d, SSE 0.6839.

ln(observed / rough extrapolation from the long end): 1 d: 0.080, 9 d: -0.035

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.020 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.533 | 0.664 | 0.786 |
| log_ratio_1d | -0.044 | 0.095 | 0.216 |
| log_ratio_9d | -0.107 | -0.027 | 0.061 |

Share of bootstrap draws with TSPL eps > 0: 0.003

## A_daily_noFOMC

789 pairs, 2022-05-16 to 2026-12-17, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.1859 | 0.2323 | -0.37 | 0.1779 | 0.1777 | 0.1779 | 0.1118 |
| VIX9D | 9 | 0.0783 | 0.1106 | -0.13 | 0.0815 | 0.0814 | 0.0815 | 0.0995 |
| VIX | 30 | 0.0490 | 0.0739 | -0.11 | 0.0489 | 0.0488 | 0.0489 | 0.0750 |
| VIX3M | 93 | 0.0306 | 0.0472 | -0.11 | 0.0293 | 0.0293 | 0.0293 | 0.0383 |
| VIX6M | 184 | 0.0213 | 0.0339 | -0.13 | 0.0213 | 0.0213 | 0.0213 | 0.0206 |
| VIX1Y | 365 | 0.0148 | 0.0236 | -0.20 | 0.0155 | 0.0154 | 0.0155 | 0.0104 |

Rough H (all tenors) 0.01, SSE 0.0075; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0075; exponential kappa 0.0299/d, SSE 0.6693.

ln(observed / rough extrapolation from the long end): 1 d: 0.045, 9 d: -0.039

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.020 |
| rough_H | 0.010 | 0.010 | 0.030 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.540 | 0.662 | 0.793 |
| log_ratio_1d | -0.063 | 0.066 | 0.210 |
| log_ratio_9d | -0.112 | -0.022 | 0.081 |

Share of bootstrap draws with TSPL eps > 0: 0.006

## A_weekly

1107 pairs, 2022-05-13 to 2026-12-17, step 7 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2880 | 0.3321 | -0.37 | 0.2750 | 0.2648 | 0.2750 | 0.2020 |
| VIX9D | 9 | 0.1776 | 0.2128 | -0.26 | 0.1599 | 0.1539 | 0.1599 | 0.1850 |
| VIX | 30 | 0.1082 | 0.1476 | -0.25 | 0.1056 | 0.1017 | 0.1056 | 0.1487 |
| VIX3M | 93 | 0.0673 | 0.0966 | -0.22 | 0.0673 | 0.0648 | 0.0673 | 0.0859 |
| VIX6M | 184 | 0.0476 | 0.0687 | -0.19 | 0.0502 | 0.0484 | 0.0502 | 0.0488 |
| VIX1Y | 365 | 0.0328 | 0.0454 | -0.19 | 0.0370 | 0.0357 | 0.0370 | 0.0250 |

Rough H (all tenors) 0.01, SSE 0.0314; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0314; exponential kappa 0.0224/d, SSE 0.3630.

ln(observed / rough extrapolation from the long end): 1 d: 0.084, 9 d: 0.143

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.010 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.214 | 0.321 | 0.419 |
| log_ratio_1d | -0.010 | 0.112 | 0.218 |
| log_ratio_9d | 0.047 | 0.148 | 0.246 |

Share of bootstrap draws with TSPL eps > 0: 0.008

## A_daily_live

714 pairs, 2023-04-24 to 2026-12-17, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX1D | 1 | 0.2219 | 0.2484 | -0.34 | 0.1917 | 0.1847 | 0.1917 | 0.1369 |
| VIX9D | 9 | 0.0880 | 0.1245 | -0.12 | 0.0878 | 0.0846 | 0.0878 | 0.1183 |
| VIX | 30 | 0.0551 | 0.0810 | -0.08 | 0.0527 | 0.0508 | 0.0527 | 0.0836 |
| VIX3M | 93 | 0.0322 | 0.0501 | -0.07 | 0.0316 | 0.0305 | 0.0316 | 0.0387 |
| VIX6M | 184 | 0.0213 | 0.0352 | -0.08 | 0.0230 | 0.0222 | 0.0230 | 0.0202 |
| VIX1Y | 365 | 0.0146 | 0.0243 | -0.16 | 0.0167 | 0.0161 | 0.0167 | 0.0102 |

Rough H (all tenors) 0.01, SSE 0.0478; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0478; exponential kappa 0.0376/d, SSE 0.6618.

ln(observed / rough extrapolation from the long end): 1 d: 0.183, 9 d: 0.039

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.010 |
| tspl_eps | 0.000 | 0.000 | 0.000 |
| sse_exp_minus_rough | 0.469 | 0.621 | 0.782 |
| log_ratio_1d | 0.070 | 0.198 | 0.323 |
| log_ratio_9d | -0.049 | 0.054 | 0.158 |

Share of bootstrap draws with TSPL eps > 0: 0.000

## B_daily_2011

3139 pairs, 2011-01-04 to 2026-12-17, step 1 day(s).

| index | tenor (d) | robust sd | sd | lag-1 corr | rough fit | long-end rough | TSPL fit | exp fit |
|---|---|---|---|---|---|---|---|---|
| VIX9D | 9 | 0.0877 | 0.1181 | -0.10 | 0.0899 | 0.0904 | 0.0899 | 0.0727 |
| VIX | 30 | 0.0560 | 0.0757 | -0.07 | 0.0539 | 0.0542 | 0.0539 | 0.0621 |
| VIX3M | 93 | 0.0339 | 0.0471 | -0.08 | 0.0323 | 0.0325 | 0.0323 | 0.0408 |
| VIX6M | 184 | 0.0229 | 0.0335 | -0.07 | 0.0235 | 0.0237 | 0.0235 | 0.0253 |
| VIX1Y | 365 | 0.0165 | 0.0242 | -0.12 | 0.0170 | 0.0171 | 0.0170 | 0.0135 |

Rough H (all tenors) 0.01, SSE 0.0061; long-end H 0.01; TSPL H 0.01, eps 0.00 d, SSE 0.0061; exponential kappa 0.0158/d, SSE 0.1310.

ln(observed / rough extrapolation from the long end): 9 d: -0.031

| bootstrap | p05 | p50 | p95 |
|---|---|---|---|
| long_H | 0.010 | 0.010 | 0.010 |
| rough_H | 0.010 | 0.010 | 0.020 |
| tspl_eps | 0.000 | 0.000 | 0.250 |
| sse_exp_minus_rough | 0.107 | 0.128 | 0.150 |
| log_ratio_9d | -0.072 | -0.028 | 0.016 |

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
