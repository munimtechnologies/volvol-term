# Pre-registration, stage 4 (exploratory): which kernel family matches vol-of-vol from 1 day to 1 year?

Written 2026-12-02, before any stage-4 output existed. **The stage-2 and stage-3 outputs had not been read by anyone
working on this study when this file was written** (same status as ADDENDUM-2.md, written earlier the same day).
The stage-1 output had been read, and it shaped the questions below, so this stage is **exploratory**, as
ADDENDUM-2 rule 5 requires. It never replaces a graded result of stages 1-3. PREREG.md, PREREG2.md, PREREG3.md,
ADDENDUM-1.md and ADDENDUM-2.md are unchanged.

Author: MV2 of Munim, Inc. (mv2@munimtech.com). The design, code and text were made with AI agents working in his name.
No human expert has checked them yet. This is research on public market data, not investment advice.

## 1. Why a stage 4

Stage 1 fitted the rough kernel \(k(x) = x^{H-1/2}\) on the grid H = 0.01..0.99, and every fit stopped at the lower
edge H = 0.01. ADDENDUM-2 §3 explains why: the observed robust vol-of-vol falls about as \(T^{-0.41}\) from 1 to 93
days and about as \(T^{-0.55}\) from 93 to 365 days, while with a one-day step the H = 0.01 curve only reaches a
slope of about -0.47 at the long end. A slope steeper than -1/2 lies outside every rough power law with H > 0.
Two explanations are possible, and they can be told apart:

- **Hyper-rough**: the kernel is a power law with H <= 0. For -1/2 < H <= 0 spot variance is undefined, but every
  window average of forward variance, which is what a variance-swap index measures, is well defined. This is the
  range of Jusselin and Rosenbaum's hyper-rough models (Math. Finance 2020). The long-tenor slope tends to H - 1/2.
- **Rough with a cutoff**: \(k(x) = x^{H-1/2} e^{-\lambda x}\) (the gamma / Brownian-semistationary kernel, as in
  Bennedsen, Lunde and Pakkanen, J. Financial Econometrics 2022). It is rough at short lags and forgets beyond
  \(1/\lambda\) days, so it steepens the long end.

The stage-2 two-factor Markov kernel (Bergomi; Abi Jaber and Li 2025) is kept as the Markov rival.

## 2. Data and sample

The same six Cboe index histories (VIX1D, VIX9D, VIX, VIX3M, VIX6M, VIX1Y) and the stage-1 primary sample A_daily:
consecutive calendar-day pairs where all six indices close on both days. Pairs must end no later than **2026-11-25**,
the last data day of the graded stage-1 run, so stage 4 sees the same days. Two scales per index: "plain" (the
stage-1 robust scale) and "dow" (weekday-centred, the stage-2 scale). **The primary sample is "dow"**, because
the plain VIX1D scale carries the weekday pattern of Albers and Kestner (2024).

## 3. Models (all first order and Gaussian, with exact one-day step moments, as in volvol.py)

| family | kernel | grid |
|---|---|---|
| extended power | \(x^{H-1/2}\) | H = -0.45, -0.44, ..., 0.49 (95 values) |
| gamma | \(x^{H-1/2} e^{-\lambda x}\) | H = -0.40, -0.38, ..., 0.48 (45) x \(\lambda = 10^{-2.7+0.2i}\), i = 0..12 (0.0020 to 0.50 per day) |
| two-factor exponential | stage-2 grid, unchanged | stage2.py |

Each fit is least squares on the log robust scales, with the vol-of-vol level solved exactly (volvol.fit_curves).
The gamma kernel's primitive is \(\lambda^{-a}\gamma(a, \lambda x)\), \(a = H + 1/2\). It is computed with the
standard series and continued fraction (stage4.lower_gamma) and checked in test_stage4.py against closed forms
(a = 1, a = 1/2, the recurrence, the exponential-kernel moments at H = 1/2).

## 4. Statistics (job4.py)

For each scale (plain, dow), on the full sample and on 1,000 moving-block bootstrap draws (block 20, seed 20261202):

1. Model-free local slopes of ln robust sd against ln tenor; chord slopes 1-93 and 93-365 days; and
   **steepening = slope(93..365) - slope(1..93)**.
2. Extended-power fit on the long end (30-365 days): **H_long**, and ln R1, ln R9 (observed over extrapolated).
3. Full six-tenor fits of the extended power law and the gamma kernel (H, lambda, SSE).
4. One-day hold-out: each family (extended power, gamma, two-factor) is fitted on 9-365 days and predicts the 1-day
   scale. Errors err1 and |err1 gamma| - |err1 two-factor|, |err1 gamma| - |err1 power|.

## 5. Predictions, fixed now (graded on the dow sample by job4.predictions)

These are informed by the stage-1 numbers, so they are not blind to stage 1. They are blind to stages 2, 3 and 4.

- **S1** the extended-power long-end H_long is below 0 (point estimate).
- **S2** the 90% bootstrap interval of H_long lies entirely below 0.
- **S3** the full gamma fit is interior: H not at -0.40 or 0.48, and lambda not at either end of its grid.
- **S4** the gamma SSE is less than half the extended-power SSE.
- **S5** the gamma H is in [-0.05, 0.20].
- **S6** the cutoff time 1/lambda is between 30 and 365 days.
- **S7** at the 1-day hold-out, |err1 gamma| < |err1 extended power|.
- **S8** at the 1-day hold-out, |err1 gamma| < |err1 two-factor|.
- **S9** the 90% interval of the model-free steepening lies entirely below 0 (the curve steepens beyond 3 months).

## 6. Readings, fixed now (90% bootstrap intervals, reported for both scales; dow is primary)

- **One-day end** (|err1 gamma| - |err1 two-factor|): p95 < 0, "the rough kernel with an exponential cutoff predicts
  the one-day end better than the two-factor Markov kernel"; p05 > 0, the reverse; otherwise "no clear winner".
- **Long end** (H_long): p95 < 0, "long end steeper than any rough power law with H > 0 (hyper-rough H < 0, or a
  cutoff, is needed)"; p05 > 0, "consistent with a rough power law with H > 0"; otherwise "compatible with H = 0".
- **Slope change at 3 months** (steepening): p95 < 0 steepens, p05 > 0 flattens, otherwise no clear change.

The **headline** of stage 4 is the dow pair (long-end reading, one-day reading), together with the model-free
steepening. If the gamma fit wins the one-day end with an interior cutoff, the summary is "rough at short horizons,
mean-reverting beyond about 1/lambda days". If the extended power law with H < 0 fits as well as the gamma kernel
(gamma SSE not below half, S4 false), the summary is "hyper-rough".

## 7. Edge rule (ADDENDUM-2 applies)

Any fit on the edge of its grid is reported as an edge fit ("H <= -0.45", "lambda >= 0.50 per day", and so on),
never as an estimate, and every reading that uses it is labelled "conditional on an edge fit". job4.py lists all
edge fits in results4.md. Predictions are graded as the code computes them, edge or not.

## 8. Venue and provenance

Code: stage4.py, job4.py, test_stage4.py and inspiron/run_stage4.sh at the commit that adds this file. The graded run
is the **first complete run** of `inspiron/run_stage4.sh` (unit tests test_volvol, test_stage2 and test_stage4, then
job4.py) on any machine from a clean checkout (tracked_changes=[]). Any later run is a replication. If the unit tests
fail, nothing is graded; a fix gets a dated addendum before any job output is read. Only derived statistics are
published (results4.md, results4.json, checksums), never Cboe's raw data.

## 9. Prior work (checked 2026-12-02)

See PRIORART.md and ADDENDUM-2 §6. Searches on 2026-12-02: "hyper-rough volatility H negative VIX term structure
vol-of-vol variance swap empirical" and "gamma kernel rough volatility exponential cutoff fit VIX futures term
structure vol of vol power law steepening" (web, arXiv). Closest work:

- Rømer, "Empirical analysis of rough and classical stochastic volatility models to the SPX and VIX markets",
  Quantitative Finance 22 (2022), [doi:10.1080/14697688.2022.2081592](https://doi.org/10.1080/14697688.2022.2081592).
  He calibrates rough and classical models, including rough Bergomi, to SPX and VIX **options**, and finds that a
  classical two-factor Ornstein-Uhlenbeck model fits about as well without roughness. A search summary (not yet
  checked against the full text, which was behind a paywall on 2026-12-02) says the paper also uses the gamma kernel
  \(e^{-\lambda t} t^{\alpha}\), \(\alpha \in (-1/2, 0]\), and finds it not flexible enough for the term structure
  of the volatility of forward variance. **The full text (also Chapter 4 of his 2022 Copenhagen PhD thesis) must
  be read before any stage-4 result is written up.** Stage 4 differs in three ways: it uses the time series of
  model-free variance-swap indices rather than option calibration; it reaches a one-day tenor (VIX1D); and it lets
  H go below 0. If the gamma kernel also fails here, that agrees with Rømer, and the write-up must say so.
- Abi Jaber, Illand and Li, "Volatility models in practice: Rough, Path-dependent or Markovian?",
  [arXiv 2401.03345](https://arxiv.org/abs/2401.03345): for maturities from one week to three months, rough models
  do worse than one-factor Markov models with the same number of parameters (SPX options).
- Abi Jaber, Illand and Li, "Joint SPX-VIX calibration with Gaussian polynomial volatility models",
  [arXiv 2212.08297](https://arxiv.org/abs/2212.08297): to get a steep VIX ATM skew, H would have to go below zero.
  That is an option-smile hint of the hyper-rough range. Stage 4 tests the same range on the vol-of-vol term
  structure.
- Bayer, Friz and Gatheral, "Pricing under rough volatility" (Quantitative Finance 2016): they compare a VVIX-type
  term structure with rough Bergomi as a way to read H and eta.
- RISVIX ([arXiv 2611.07120](https://arxiv.org/abs/2611.07120), VIX9D to VIX1Y levels, Mittag-Leffler decay) and
  Mouti ([arXiv 2608.16749](https://arxiv.org/abs/2608.16749), H across assets from realized vol and ATM skew).

We found no published time-series fit of hyper-rough (H <= 0) or rough-with-cutoff kernels to the vol-of-vol term
structure of implied-variance indices from one day to one year.
