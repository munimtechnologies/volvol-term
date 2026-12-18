# volvol-term: results of stages 1-3, stage 4 pending (status 2026-12-18)

Author: MV2 of Munim, Inc. (mv2@munimtech.com). The design, code, runs and this text were made with AI agents working
in his name. No human expert has checked them yet. This is research on public market data, not investment advice.
Text CC BY 4.0; code Apache-2.0.

**Question.** Is volatility "rough" all the way down to a one-day horizon, and does the vol-of-vol term structure of
Cboe's implied-variance indices (VIX1D, VIX9D, VIX, VIX3M, VIX6M, VIX1Y) keep one power law from 1 day to 1 year?

**Short answer so far.** The robust vol-of-vol falls about as \(T^{-0.40}\) from 1 to 93 days and about as
\(T^{-0.55}\) from 93 to 365 days. The one-day end sits where a rough power-law curve fitted to the 30-365-day tenors
says it should, in every pre-registered sample (all pairs, weekday-centred, macro-release days removed). A two-factor
exponential (Markov) kernel fitted to 9-365 days under-predicts one-day vol-of-vol by a factor of about two, while the
rough curve misses by less than 10%. **Every rough fit sits at the lower edge of its grid (H <= 0.01)**, so under ADDENDUM-2
every verdict below is **conditional on an edge fit**: the rough curve used is the steepest the kernel allows, and the
observed decay beyond three months is steeper still. Stage 4 (exploratory: H below 0, or a rough kernel with an
exponential cutoff) is meant to settle that, and its output is not read yet.

## 0. Which run each number comes from (read this first)

| stage | graded run (ADDENDUM-1, PREREG4 §8) | status of the graded output | numbers in this file come from |
|---|---|---|---|
| 1 (P1-P8) | Inspiron, 2026-11-28, data to 2026-11-25, commit abd0154 | read; `results/stage1/results.md` | the graded run, plus a re-run for comparison |
| 2 (Q1-Q8) | Inspiron, 2026-11-28/29 | **finished, not yet read back** | sealed re-run, 2026-12-17, data to 2026-12-16 |
| 3 (R1-R8) | Inspiron, 2026-11-28/29 | **finished, not yet read back** | sealed re-run, 2026-12-03, data to 2026-12-02 |
| 4 (S1-S9) | Inspiron, launched 2026-12-07 | **not yet read back** | nothing yet; a sealed re-run is queued |

The Inspiron laptop has no push access, and two attempts to copy its stage 2-4 text back failed for tooling reasons
(no file-writing tool in the relay session). Meanwhile the three original sealed jobs, filed 2026-11-17 and queued
behind other work, finally ran. ADDENDUM-1 says such re-runs are "reported next to [the graded run] as an
independent re-run on a slightly different data window" and "not used to regrade anything". So:

- The Q and R grades below are **the grades the frozen code gives on the re-runs**. They become the formal grades
  only if the Inspiron outputs give the same answers; if any differs, the Inspiron grade stands and both are shown.
- Why we expect them to match: the code is deterministic (fixed seeds, stdlib only) and the windows differ by a few
  weeks at the end of a 4.5-year sample. The stage-1 re-run (2026-12-18, 899 pairs to 2026-12-17) gives **the same
  grade on all eight P predictions** as the graded run (888 pairs to 2026-11-25), and the same verdict; ln R1 is 0.080
  against 0.094, with 90% interval [-0.044, 0.216] against [-0.041, 0.214].
- Copies, unchanged: `results/stage1-rerun/`, `results/stage2-rerun/`, `results/stage3-rerun/`; provenance in
  `results/RERUNS.md`.

## 1. Stage 1 (graded; see ADDENDUM-2): 5 of 8 held

P1 True, P2 False (H at the grid edge), P3 False (ln R1 = +0.094), P4 False (eps = 0), P5 True, P6 True, P7 True,
P8 True. Verdict, primary sample: **"power law holds down to one day"**, conditional on an edge fit.

## 2. Stage 2 (weekday pattern, volatility regime, two-factor rival): 5 of 8 held on the re-run

898 daily pairs, 2022-05-16 to 2026-12-16 (`results/stage2-rerun/results2.md`).

| | prediction (PREREG2.md) | grade | numbers |
|---|---|---|---|
| Q1 | weekday-centred verdict = plain verdict | **True** | both "power law holds down to one day" |
| Q2 | VIX1D weekday medians differ by > 0.05 | **True** | +0.0555 (Mon->Tue) to -0.0386 (Thu->Fri): 0.094 |
| Q3 | weekday centring lowers ln R1 | **True** | 0.084 -> 0.036 |
| Q4 | plain ln R1 has one sign in all VIX terciles | **False** | low +0.430, middle +0.126, high -0.073 |
| Q5 | tercile long-end H within 0.10 | **True** | 0.01, 0.01, 0.07 (two at the grid edge) |
| Q6 | VIX vol-of-vol higher in top tercile than bottom | **True** | 0.0562 vs 0.0419 (middle 0.0578) |
| Q7 | two-factor beats rough at the 1-day hold-out (dow) | **False** | \|err\| rough - \|err\| two-factor = -0.677, 90% [-0.677, -0.409] |
| Q8 | TSPL beats rough at the 1-day hold-out (dow) | **False** | tie: TSPL's best cutoff is 0, so it is the rough curve |

Primary model comparison (pre-registered reading): **"the rough kernel predicts the one-day end better than the
two-factor Markov kernel"**, on both scales, conditional on an edge fit. Held out and fitted on 9-365 days, the
two-factor kernel's one-day error is +0.724 in log (it predicts about half the observed one-day vol-of-vol); the rough
kernel's is +0.047. PREREG2 noted in advance that a rough win would be notable because the two-factor family has three
shape parameters to the rough kernel's one. On all six tenors, the one-parameter rough fit has SSE 0.0127 against the
two-factor fit's 0.0274 (dow).

Regime caveat (PREREG2, because Q4 failed): the short-end shape depends on the volatility level. In the calm tercile
(VIX below 15.98) one-day vol-of-vol is \(e^{0.43} \approx 1.54\) times the rough extrapolation (90% [0.21, 0.61]);
in the high tercile it is on the curve. This was not a pre-registered target beyond the sign test, and in calm
markets VIX1D's index-construction weekday pattern is large relative to its moves, so we do not read it as a finding.

## 3. Stage 3 (scheduled CPI, jobs-report and FOMC releases): 6 of 8 held on the re-run

890 pairs, 2022-05-16 to 2026-12-02; 632 clean (`results/stage3-rerun/results3.md`).

| | prediction (PREREG3.md) | grade | numbers |
|---|---|---|---|
| R1 | VIX1D median change on "out" pairs < -0.10 | **True** | -0.158 (CPI -0.215, NFP -0.158, FOMC -0.116) |
| R2 | VIX1D median change on "in" pairs > 0 | **True** | +0.301 |
| R3 | event pairs carry > 1.5x their share of VIX1D variance | **True** | 29.0% of pairs, 54.9% of squared changes (1.89x) |
| R4 | clean pairs lower VIX1D robust scale | **True** | 0.1998 -> 0.1584 |
| R5 | clean pairs lower weekday-centred ln R1 | **True** | 0.052 -> -0.125 |
| R6 | clean, weekday-centred verdict is "short-end flattening" | **False** | "power law holds down to one day"; ln R1 90% [-0.250, 0.044] |
| R7 | two-factor beats rough at the 1-day hold-out (clean, dow) | **False** | -0.481, 90% [-0.663, -0.189] |
| R8 | VIX9D "out" median negative and smaller than VIX1D's | **True** | -0.061 vs -0.158 |

Primary reading: stage 1 and stage 3 **agree** ("power law holds down to one day" on clean, weekday-centred pairs), so
by PREREG3's rule the one-day answer does not come from the release calendar, even though release days carry more than
half of VIX1D's squared daily changes. Model comparison on clean pairs: rough better than two-factor (both conditional
on an edge fit).

## 4. Model-free local slopes (ADDENDUM-2 rule 4; descriptive, no test)

Slope = \(\ln(\mathrm{sd}_{j+1}/\mathrm{sd}_j) / \ln(T_{j+1}/T_j)\) of the robust scales. Stage-2 columns use the
full-precision `observed_sd` in results2.json; the stage-3 clean column uses the four-decimal table (about +/- 0.01).
Computed by hand for this file; stage 4 computes them in code with bootstrap intervals.

| tenors (days) | stage 1 graded, plain | stage-2 re-run, plain | stage-2 re-run, dow | stage-3 re-run, clean dow |
|---|---|---|---|---|
| 1 to 9 | -0.41 | -0.409 | -0.397 | -0.35 |
| 9 to 30 | -0.40 | -0.390 | -0.353 | -0.33 |
| 30 to 93 | -0.41 | -0.409 | -0.438 | -0.42 |
| 93 to 184 | -0.55 | -0.550 | -0.543 | -0.55 |
| 184 to 365 | -0.54 | -0.557 | -0.568 | -0.51 |
| chord 1 to 93 | | -0.404 | -0.395 | -0.36 |
| chord 93 to 365 | | -0.554 | -0.555 | -0.53 |
| steepening (difference) | | -0.150 | -0.160 | -0.17 |

A rough power law with H > 0 cannot fall faster than \(T^{H-1/2}\), i.e. slope -0.5, at long tenors. The observed
93-365-day slope is about -0.55 in every sample. That is why every rough fit stops at H = 0.01, and it is the question
stage 4 was pre-registered to answer (S1, S2, S9).

## 5. Comparison with Rømer (2022) (rules fixed in PRIORART-3.md before any stage 2-4 number was read)

Rømer, "Empirical analysis of rough and classical stochastic volatility models to the SPX and VIX markets",
Quantitative Finance 22(10), 1805-1838, [doi:10.1080/14697688.2022.2081592](https://doi.org/10.1080/14697688.2022.2081592).
**Scope sentence (fixed):** Rømer calibrates models to SPX and VIX option prices (risk-neutral, cross-sectional,
2004-2019); this study fits kernels to the time series of model-free variance-swap indices from one day to one year
(physical measure, 2022-2026). The two are different tests of the same kernels, and neither replaces the other.

Timescales in days (Rømer's rates are per year; we divide 365 by them). Rømer's \(\theta\) weights the fast factor in
\(\theta Y_1 + (1-\theta) Y_2\) (his eq. 47 form, Table 6); for ours we report the fast factor's weight \(1-\theta\)
from stage2.py's kernel \((1-\theta)e^{-k_1 x} + \theta e^{-k_2 x}\).

| model | source | fast timescale | slow timescale | fast weight | roughness |
|---|---|---|---|---|---|
| two-factor exponential (2F-B) | Rømer Table 6, 2011-10-14 / 2012-09-04 / 2017-01-13 | 5.1 / 3.9 / 4.9 d | 312 / 250 / 126 d | 0.90 / 0.90 / 0.88 | none |
| two-factor rough (2F-RB) | Rømer Table 6 | 7.2 / 8.0 / 4.0 d | 380 / 406 / 151 d | 0.77 / 0.67 / 0.91 | H1 = 0.33 / 0.23 / 0.49 |
| one-factor gamma (RB) | Rømer Table 6 | | cutoff 415 / 365 / 25 d | | H = 0.14 / 0.17 / 0.38 |
| two-factor exponential | this study, stage-2 re-run, all six tenors (plain and dow identical) | 2.4 d (k1 = 0.4217/day) | 100 d (k2 = 0.01/day) | 0.8 | none; factor correlation 1.0 (grid edge) |
| rough power law | this study, stages 1-3 | | no cutoff | | H <= 0.01 (grid edge) |
| gamma (rough with cutoff) | this study, stage 4 (S5, S6) | | **pending** | | **pending** |

What can be said now:

- **Same shape, faster and shorter.** Fitted to the vol-of-vol term structure, the two-factor kernel lands in Rømer's
  shape (a heavily weighted fast factor plus a slow one), but its fast factor forgets in about 2.4 days rather than 4-5,
  and its slow one in about 100 days rather than 126-312.
- **Where we differ from Rømer:** his two-factor exponential model fits SPX and VIX options about as well as any rough
  kernel (7/11/39 bps against 7/11/38). In our time series, the two-factor kernel fitted on 9-365 days misses the
  held-out one-day vol-of-vol by a factor of about two, and the one-parameter rough curve does not (Q7, R7). His shortest
  option expiries are a few days, so the one-day end, which VIX1D first made measurable in 2023, lies outside his data.
- **S4 and S8 (gamma against power and against two-factor) are the pre-registered test of his "even the gamma kernel
  is not flexible enough" footnote under the physical measure.** They are pending. PRIORART-3 fixes the wording: if
  either fails, the write-up says this study agrees with Rømer; if both hold, it says it disagrees and gives the numbers.

## 6. MV2's question: does anything beat the rough-volatility curve by more than 0.5 standard deviations?

This rule was set by MV2 on 2026-12-18 and applied **after** the outputs above were read, so it is a reporting rule,
not a pre-registered test. Standard deviation = width of the 90% bootstrap interval / 3.29 (normal approximation).
"Beats" = a rival kernel predicts the held-out one-day vol-of-vol with a smaller absolute error than the rough curve.

| comparison (one-day hold-out) | sample | rough minus rival, \|err\| | sd | rival beats rough by |
|---|---|---|---|---|
| two-factor exponential | stage-2 re-run, dow | -0.677 | 0.081 | **-8.3 sd (rough wins)** |
| two-factor exponential | stage-2 re-run, plain | -0.619 | 0.124 | -5.0 sd (rough wins) |
| one-factor exponential | stage-2 re-run, dow | -0.929 | 0.038 | -25 sd (rough wins) |
| TSPL (rough with a lag cutoff) | stage-2 re-run, dow | 0.000 | | tie (same curve) |
| two-factor exponential | stage-3 re-run, clean dow | -0.481 | 0.144 | -3.3 sd (rough wins) |
| TSPL | stage-3 re-run, clean dow | -0.128 | 0.124 | -1.0 sd (rough wins) |
| gamma, extended power (S7, S8) | stage 4 | pending | | pending |

**No rival beats the rough curve on any stage-2 or stage-3 comparison.** By MV2's rule there is nothing to publish as
an article yet. For completeness, the data themselves sit off the rough extrapolation by more than 0.5 sd in places
(stage-2 re-run plain ln R1 = +0.084, +1.1 sd; stage-3 clean dow ln R1 = -0.125, -1.4 sd), but every such interval
contains 0, which is the pre-registered "power law holds" reading. A 0.5-sd gap is not evidence: a normal statistic
exceeds it 62% of the time by chance.

## 7. Limits

One 2022-2026 regime; a first-order Gaussian model with a flat forward-variance curve; grid fits (not continuous
optimisation), with the rough fits at the grid edge throughout; calendar-day time; the robust scale is a median-based
spread, not a variance. Stages 2-3 numbers are from re-runs whose formal grading waits on the Inspiron outputs. The work
was carried out with AI agents and has not been checked by a human expert.
