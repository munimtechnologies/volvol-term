# volvol-term stage 3: scheduled macro releases at the one-day end

Run 2026-12-03T12:01:20+00:00. Pre-registration: PREREG3.md. 890 daily pairs, 2022-05-16 to 2026-12-02; 632 clean.

- Verdict, clean pairs, weekday-centred (primary for stage 3): **power law holds down to one day**
- Verdict, clean pairs, plain: **power law holds down to one day**
- One-day hold-out, clean, weekday-centred: **the rough kernel predicts the one-day end better than the two-factor Markov kernel**
- One-day hold-out, clean, plain: **the rough kernel predicts the one-day end better than the two-factor Markov kernel**

Pair labels: {'in': 121, 'out': 134, 'both': 3, 'clean': 632}. Event pairs are 0.290 of all pairs and carry 0.549 of VIX1D's squared daily log changes. VIX1D standard deviation: all 0.2448, clean 0.1948.

## Median daily log change by label

| index | in | out | both | clean |
|---|---|---|---|---|
| VIX1D | 0.3009 (n=121) | -0.1583 (n=134) | -0.0472 (n=3) | 0.0112 (n=632) |
| VIX9D | 0.0031 (n=121) | -0.0612 (n=134) | -0.0856 (n=3) | -0.0274 (n=632) |
| VIX | -0.0018 (n=121) | -0.0277 (n=134) | -0.0454 (n=3) | -0.0103 (n=632) |
| VIX3M | -0.0020 (n=121) | -0.0107 (n=134) | -0.0240 (n=3) | -0.0050 (n=632) |
| VIX6M | -0.0015 (n=121) | -0.0077 (n=134) | -0.0196 (n=3) | -0.0016 (n=632) |
| VIX1Y | -0.0004 (n=121) | -0.0036 (n=134) | -0.0075 (n=3) | -0.0009 (n=632) |

VIX1D median change on out pairs by event: CPI -0.2152 (n=50); NFP -0.1579 (n=49); FOMC -0.1155 (n=36)

## Point estimates (all pairs vs clean) and bootstrap intervals (clean)

| statistic | all pairs | clean | p05 | p50 | p95 |
|---|---|---|---|---|---|
| dow_abs_err1_rough_minus_exp1 | -0.9294 | -0.8507 | -0.9258 | -0.8145 | -0.5888 |
| dow_abs_err1_rough_minus_exp2 | -0.6765 | -0.4813 | -0.6628 | -0.4700 | -0.1889 |
| dow_abs_err1_rough_minus_tspl | 0.0000 | -0.1282 | -0.2899 | -0.0164 | 0.1190 |
| dow_err1_exp1 | 0.9905 | 0.8861 | 0.7474 | 0.8624 | 0.9791 |
| dow_err1_exp2 | 0.7376 | 0.5167 | 0.2828 | 0.5362 | 0.7054 |
| dow_err1_rough | 0.0611 | -0.0354 | -0.1619 | -0.0456 | 0.0838 |
| dow_err1_tspl | 0.0611 | 0.1636 | -0.1191 | 0.1006 | 0.3410 |
| dow_err9_exp1 | 0.4051 | 0.3661 | 0.2885 | 0.3911 | 0.5074 |
| dow_err9_exp2 | 0.2076 | 0.1656 | -0.0968 | 0.1850 | 0.3111 |
| dow_err9_rough | -0.0468 | -0.1146 | -0.1909 | -0.0796 | 0.0308 |
| dow_err9_tspl | -0.0468 | -0.1146 | -0.1762 | -0.0690 | 0.0569 |
| dow_ln_R1 | 0.0517 | -0.1252 | -0.2502 | -0.1092 | 0.0435 |
| dow_ln_R9 | -0.0468 | -0.1146 | -0.1909 | -0.0796 | 0.0308 |
| dow_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0100 | 0.0500 |
| dow_sd_VIX | 0.0524 | 0.0491 | 0.0427 | 0.0481 | 0.0537 |
| dow_sd_VIX1D | 0.1950 | 0.1571 | 0.1359 | 0.1542 | 0.1718 |
| dow_sd_VIX1Y | 0.0150 | 0.0149 | 0.0128 | 0.0144 | 0.0160 |
| dow_sd_VIX3M | 0.0321 | 0.0307 | 0.0268 | 0.0301 | 0.0338 |
| dow_sd_VIX6M | 0.0220 | 0.0211 | 0.0186 | 0.0207 | 0.0232 |
| dow_sd_VIX9D | 0.0809 | 0.0727 | 0.0655 | 0.0728 | 0.0809 |
| plain_abs_err1_rough_minus_exp1 | -0.9294 | -0.8623 | -0.9260 | -0.8356 | -0.6306 |
| plain_abs_err1_rough_minus_exp2 | -0.5944 | -0.4928 | -0.6431 | -0.4739 | -0.2383 |
| plain_abs_err1_rough_minus_tspl | 0.0000 | -0.1398 | -0.3019 | -0.0322 | 0.0910 |
| plain_err1_exp1 | 1.0222 | 0.8919 | 0.7667 | 0.8752 | 0.9822 |
| plain_err1_exp2 | 0.6872 | 0.5224 | 0.3432 | 0.5330 | 0.6994 |
| plain_err1_rough | 0.0928 | -0.0296 | -0.1436 | -0.0332 | 0.0833 |
| plain_err1_tspl | 0.0928 | 0.1694 | -0.1119 | 0.1017 | 0.3509 |
| plain_err9_exp1 | 0.4492 | 0.3812 | 0.3067 | 0.4006 | 0.4896 |
| plain_err9_exp2 | 0.2229 | 0.2294 | -0.2684 | 0.1911 | 0.2962 |
| plain_err9_rough | -0.0315 | -0.0995 | -0.1776 | -0.0770 | 0.0317 |
| plain_err9_tspl | -0.0315 | -0.0995 | -0.1632 | -0.0682 | 0.0372 |
| plain_ln_R1 | 0.0865 | -0.1164 | -0.2325 | -0.0946 | 0.0387 |
| plain_ln_R9 | -0.0315 | -0.0995 | -0.1776 | -0.0770 | 0.0317 |
| plain_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0100 | 0.0300 |
| plain_sd_VIX | 0.0508 | 0.0488 | 0.0441 | 0.0482 | 0.0531 |
| plain_sd_VIX1D | 0.1998 | 0.1584 | 0.1377 | 0.1573 | 0.1764 |
| plain_sd_VIX1Y | 0.0151 | 0.0147 | 0.0130 | 0.0144 | 0.0159 |
| plain_sd_VIX3M | 0.0319 | 0.0312 | 0.0265 | 0.0302 | 0.0342 |
| plain_sd_VIX6M | 0.0218 | 0.0212 | 0.0187 | 0.0209 | 0.0232 |
| plain_sd_VIX9D | 0.0813 | 0.0738 | 0.0664 | 0.0735 | 0.0815 |

## Pre-registered predictions

- R1_VIX1D_median_out_change_below_minus_0.10: True
- R2_VIX1D_median_in_change_positive: True
- R3_event_pairs_carry_over_1.5x_their_share_of_VIX1D_variance: True
- R4_clean_pairs_lower_VIX1D_robust_scale: True
- R5_clean_pairs_lower_weekday_centred_ln_R1: True
- R6_clean_weekday_centred_verdict_is_short_end_flattening: False
- R7_two_factor_predicts_1d_better_than_rough_clean_weekday_centred: False
- R8_VIX9D_median_out_change_negative_and_smaller_than_VIX1D: True
