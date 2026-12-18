# volvol-term stage 2: weekday seasonality, volatility regime and a two-factor rival

Run 2026-12-17T22:07:25+00:00. Pre-registration: PREREG2.md. 898 daily pairs, 2022-05-16 to 2026-12-16.

- Verdict, plain robust scale (stage-1 rule): **power law holds down to one day**
- Verdict, weekday-centred robust scale: **power law holds down to one day**
- One-day hold-out, plain: **the rough kernel predicts the one-day end better than the two-factor Markov kernel**
- One-day hold-out, weekday-centred: **the rough kernel predicts the one-day end better than the two-factor Markov kernel**

## Median daily log change by weekday

| index | Mon->Tue | Tue->Wed | Wed->Thu | Thu->Fri |
|---|---|---|---|---|
| VIX1D | 0.0555 | 0.0049 | 0.0473 | -0.0386 |
| VIX9D | -0.0029 | -0.0396 | -0.0129 | -0.0539 |
| VIX | -0.0093 | -0.0144 | -0.0044 | -0.0199 |
| VIX3M | -0.0042 | -0.0062 | -0.0025 | -0.0077 |
| VIX6M | -0.0014 | -0.0030 | -0.0015 | -0.0028 |
| VIX1Y | -0.0002 | -0.0014 | -0.0017 | -0.0013 |

## Full-sample fits (all six tenors)

### plain

| index | observed | rough | TSPL | 1-factor exp | 2-factor exp |
|---|---|---|---|---|---|
| VIX1D | 0.2011 | 0.1865 | 0.1865 | 0.1172 | 0.1819 |
| VIX9D | 0.0819 | 0.0854 | 0.0854 | 0.1043 | 0.0865 |
| VIX | 0.0512 | 0.0512 | 0.0512 | 0.0786 | 0.0530 |
| VIX3M | 0.0322 | 0.0307 | 0.0307 | 0.0402 | 0.0345 |
| VIX6M | 0.0221 | 0.0224 | 0.0224 | 0.0216 | 0.0234 |
| VIX1Y | 0.0151 | 0.0162 | 0.0162 | 0.0109 | 0.0135 |

rough: params 0.01, SSE 0.01465; tspl: params [0.01, 0.0], SSE 0.01465; exp1: params 0.029853826189179603, SSE 0.68959; exp2: params [0.4216965034285822, 0.01, 0.2, 1.0], SSE 0.03465

### dow

| index | observed | rough | TSPL | 1-factor exp | 2-factor exp |
|---|---|---|---|---|---|
| VIX1D | 0.1942 | 0.1867 | 0.1867 | 0.1174 | 0.1821 |
| VIX9D | 0.0812 | 0.0855 | 0.0855 | 0.1045 | 0.0866 |
| VIX | 0.0531 | 0.0513 | 0.0513 | 0.0787 | 0.0530 |
| VIX3M | 0.0324 | 0.0308 | 0.0308 | 0.0402 | 0.0345 |
| VIX6M | 0.0223 | 0.0224 | 0.0224 | 0.0216 | 0.0235 |
| VIX1Y | 0.0151 | 0.0162 | 0.0162 | 0.0109 | 0.0135 |

rough: params 0.01, SSE 0.01266; tspl: params [0.01, 0.0], SSE 0.01266; exp1: params 0.029853826189179603, SSE 0.62634; exp2: params [0.4216965034285822, 0.01, 0.2, 1.0], SSE 0.02743

## VIX terciles

Cutoffs (VIX close on the first day): 15.98, 19.34; pairs per tercile: [301, 298, 299].

## Point estimates and bootstrap intervals

| statistic | point | p05 | p50 | p95 |
|---|---|---|---|---|
| dow_abs_err1_rough_minus_exp1 | -0.9294 | -0.9593 | -0.9215 | -0.8356 |
| dow_abs_err1_rough_minus_exp2 | -0.6765 | -0.6765 | -0.5520 | -0.4088 |
| dow_abs_err1_rough_minus_tspl | 0.0000 | -0.2351 | 0.0000 | 0.0000 |
| dow_err1_exp1 | 0.9767 | 0.8886 | 1.0020 | 1.1149 |
| dow_err1_exp2 | 0.7238 | 0.4738 | 0.6561 | 0.8069 |
| dow_err1_rough | 0.0473 | -0.0249 | 0.0884 | 0.1983 |
| dow_err1_tspl | 0.0473 | 0.0025 | 0.1503 | 0.3813 |
| dow_err9_exp1 | 0.3975 | 0.3420 | 0.4156 | 0.4983 |
| dow_err9_exp2 | 0.2000 | -0.1538 | 0.1793 | 0.2874 |
| dow_err9_rough | -0.0545 | -0.1312 | -0.0446 | 0.0455 |
| dow_err9_tspl | -0.0545 | -0.1285 | -0.0413 | 0.0477 |
| dow_ln_R1 | 0.0364 | -0.0717 | 0.0588 | 0.1850 |
| dow_ln_R9 | -0.0545 | -0.1312 | -0.0446 | 0.0455 |
| dow_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0100 |
| plain_abs_err1_rough_minus_exp1 | -0.9294 | -0.9593 | -0.9215 | -0.8440 |
| plain_abs_err1_rough_minus_exp2 | -0.6190 | -0.6190 | -0.4918 | -0.2122 |
| plain_abs_err1_rough_minus_tspl | 0.0000 | -0.2325 | 0.0000 | 0.0000 |
| plain_err1_exp1 | 1.0202 | 0.9180 | 1.0329 | 1.1370 |
| plain_err1_exp2 | 0.7098 | 0.3000 | 0.6283 | 0.7854 |
| plain_err1_rough | 0.0909 | 0.0013 | 0.1174 | 0.2299 |
| plain_err1_tspl | 0.0909 | 0.0195 | 0.1639 | 0.4000 |
| plain_err9_exp1 | 0.4465 | 0.3688 | 0.4451 | 0.5231 |
| plain_err9_exp2 | 0.2948 | -0.1256 | 0.2289 | 0.3188 |
| plain_err9_rough | -0.0342 | -0.1164 | -0.0261 | 0.0605 |
| plain_err9_tspl | -0.0342 | -0.1056 | -0.0227 | 0.0616 |
| plain_ln_R1 | 0.0840 | -0.0347 | 0.0951 | 0.2166 |
| plain_ln_R9 | -0.0342 | -0.1164 | -0.0261 | 0.0605 |
| plain_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0100 |
| t0_ln_R1 | 0.4302 | 0.2084 | 0.4249 | 0.6074 |
| t0_ln_R9 | 0.1794 | 0.0036 | 0.1587 | 0.3168 |
| t0_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0205 |
| t0_sd_VIX | 0.0419 | 0.0366 | 0.0416 | 0.0485 |
| t0_sd_VIX1D | 0.2167 | 0.1797 | 0.2140 | 0.2391 |
| t0_sd_VIX1Y | 0.0116 | 0.0096 | 0.0113 | 0.0134 |
| t0_sd_VIX3M | 0.0230 | 0.0201 | 0.0231 | 0.0273 |
| t0_sd_VIX6M | 0.0167 | 0.0148 | 0.0165 | 0.0180 |
| t0_sd_VIX9D | 0.0773 | 0.0650 | 0.0751 | 0.0850 |
| t1_ln_R1 | 0.1258 | -0.0814 | 0.1168 | 0.2766 |
| t1_ln_R9 | 0.1199 | -0.0557 | 0.0911 | 0.2341 |
| t1_long_H | 0.0100 | 0.0100 | 0.0100 | 0.0100 |
| t1_sd_VIX | 0.0578 | 0.0485 | 0.0579 | 0.0674 |
| t1_sd_VIX1D | 0.2095 | 0.1829 | 0.2073 | 0.2324 |
| t1_sd_VIX1Y | 0.0141 | 0.0117 | 0.0141 | 0.0163 |
| t1_sd_VIX3M | 0.0331 | 0.0278 | 0.0332 | 0.0389 |
| t1_sd_VIX6M | 0.0204 | 0.0173 | 0.0207 | 0.0256 |
| t1_sd_VIX9D | 0.0954 | 0.0763 | 0.0934 | 0.1118 |
| t2_ln_R1 | -0.0733 | -0.2928 | -0.0410 | 0.2819 |
| t2_ln_R9 | -0.0158 | -0.1930 | -0.0142 | 0.1717 |
| t2_long_H | 0.0700 | 0.0100 | 0.0700 | 0.1400 |
| t2_sd_VIX | 0.0562 | 0.0463 | 0.0563 | 0.0679 |
| t2_sd_VIX1D | 0.1686 | 0.1452 | 0.1715 | 0.2180 |
| t2_sd_VIX1Y | 0.0202 | 0.0178 | 0.0205 | 0.0236 |
| t2_sd_VIX3M | 0.0392 | 0.0339 | 0.0384 | 0.0445 |
| t2_sd_VIX6M | 0.0286 | 0.0253 | 0.0283 | 0.0323 |
| t2_sd_VIX9D | 0.0901 | 0.0747 | 0.0894 | 0.1070 |

## Pre-registered predictions

- Q1_weekday_centred_verdict_equals_plain_verdict: True
- Q2_VIX1D_weekday_median_range_above_0.05: True
- Q3_weekday_centring_lowers_ln_R1: True
- Q4_ln_R1_same_sign_in_all_VIX_terciles: False
- Q5_long_H_spread_across_terciles_at_most_0.10: True
- Q6_VIX_vol_of_vol_higher_in_top_tercile: True
- Q7_two_factor_predicts_1d_better_than_rough: False
- Q8_tspl_predicts_1d_better_than_rough: False
