# Addendum 2 (2026-12-02): stage 1 graded; how a fit at the edge of the H grid is reported

Written 2026-12-02. Stage 1 has finished. **The stage-2 and stage-3 outputs had not been read by anyone working on this
study when this file was written.** The rules below are fixed now, before those outputs are read. PREREG.md,
PREREG2.md, PREREG3.md and ADDENDUM-1.md are unchanged.

Author: MV2 of Munim, Inc. (mv2@munimtech.com). The design, code and text were made with AI agents working in his name.
No human expert has checked the results yet.

## 1. The stage-1 run (the graded run under ADDENDUM-1)

- Venue: the Inspiron, as fixed in ADDENDUM-1. Commit `abd01546c0bd852db096766a652ddc12b0cf2eca`, `tracked_changes=[]`
  (no local edits), Python 3.14.4, Linux x86_64. Unit test `test_volvol`: 15 tests, OK. `job.py` exit 0.
  It started at 2026-11-28T02:11:10Z and ended at 02:20:14Z. The results.md is timestamped 2026-11-28T02:11:21+00:00. Data ran to 2026-11-25.
- Output: `results/stage1/results.md`. It is copied word for word from the run machine's status report. See
  `results/stage1/PROVENANCE.md` for how the file got here and for the checksum still to be added.

## 2. Grades of the stage-1 predictions (as computed by the frozen code)

| | prediction | result |
|---|---|---|
| P1 | robust vol-of-vol falls strictly with tenor (A_daily) | **True** |
| P2 | long-end rough H in [0.02, 0.30] | **False** (H = 0.01, the grid's lower edge) |
| P3 | ln R1 < 0 (one day below the rough extrapolation) | **False** (ln R1 = +0.094) |
| P4 | best TSPL fit has eps > 0 | **False** (eps = 0) |
| P5 | rough beats one-factor exponential (SSE) | **True** (0.0150 vs 0.7055) |
| P6 | lag-1 autocorrelation negative for VIX1D and VIX9D | **True** (-0.35, -0.12) |
| P7 | B_daily_2011 rough H within 0.10 of A_daily long-end H | **True** (both 0.01) |
| P8 | ln R1 has the same sign in A_daily, noFOMC, weekly | **True** (all positive) |

Pre-registered verdict, primary sample A_daily: **"power law holds down to one day"**. The 90% intervals were ln R1
[-0.041, 0.214] and ln R9 [-0.108, 0.059], and both contain 0.

## 3. The problem: every H fit sits at the grid's lower edge

The rough fits came out at H = 0.01, the smallest value on the pre-registered grid 0.01..0.99, in all five samples.
So did the long-end fits and the TSPL fits. In A_daily, at least 95% of bootstrap draws gave long-end H = 0.01. PREREG.md
had no rule for a fit at the edge of the grid. The fit did not find an interior minimum. It stopped at the steepest
long-end decay the rough kernel can reach on this grid.

Why this can happen, and is not a code bug: the model measures each index's daily change exactly, including the
window rolling forward one day. As H goes to 0, the power kernel becomes nearly log-correlated, and shocks from
before the window start carry a larger share of each daily change. Then the model's tenor slope does not reach
H - 1/2 = -0.49. Under the H = 0.01 long-end curve of A_daily (column "long-end rough"), the slope from 30 to 365 days is
only about -0.45 to -0.47. The observed decay beyond three months is steeper than that (table below), so the least-squares fit sits at
the edge.

## 4. Rules fixed now, before the stage-2 and stage-3 outputs are read

1. **Grades stand.** Every prediction of every stage keeps the grade the frozen code gives it. Nothing is re-graded.
2. **A fit at H = 0.01 is reported as "at the lower edge of the grid (H <= 0.01)"**, never as an estimate of H.
3. **Verdicts based on an edge fit are labelled "conditional on an edge fit".** This covers the stage-1 rule applied
   in stages 1, 2 and 3. The extrapolating curve is then the steepest one the rough kernel allows on the grid, not
   an unconstrained best fit. If the true long-end decay is steeper than any rough curve, the long-end rough
   extrapolation has no good counterpart, and the one-day comparison means less. The stage-2 and stage-3 hold-out
   comparisons of the rough, TSPL, one-factor and two-factor kernels (Q7, Q8, R7 and the two primary model
   comparisons) are reported with the same label wherever the rough or TSPL fit sits at the edge.
4. **Model-free local slopes go next to every verdict.** For adjacent tenors, the slope is
   ln(sd_{j+1} / sd_j) / ln(T_{j+1} / T_j) of the robust scales. It is descriptive only, with no test attached.
5. **Exploratory only.** A rerun with a wider or continuous H range, or with a different kernel family, would be
   exploratory: a stage 4 with its own pre-registration. It never replaces a graded result.

## 5. Descriptive: local slopes of the stage-1 robust scales

These were computed by hand from the four-decimal robust-sd column of `results/stage1/results.md`, so each slope is
uncertain by about 0.01. They will be checked against `local_slopes` in `results.json`, which keeps full precision.

| tenors (days) | A_daily observed | A_daily, H = 0.01 long-end curve | B_daily_2011 observed |
|---|---|---|---|
| 1 to 9 | -0.41 | -0.36 | n/a |
| 9 to 30 | -0.40 | -0.42 | -0.37 |
| 30 to 93 | -0.41 | -0.45 | -0.45 |
| 93 to 184 | -0.55 | -0.46 | -0.57 |
| 184 to 365 | -0.54 | -0.47 | -0.49 |

In the primary sample, the raw robust vol-of-vol falls almost exactly as tenor^(-0.41) from 1 day to 93 days,
and then faster, about tenor^(-0.55), from 3 months to 1 year. This is a description of the raw scales, not a
model fit. VIX1D's raw scale also carries the weekday pattern and event days that stages 2 and 3 remove.

## 6. Prior work recheck, 2026-12-02

Searches: "VIX1D vol of vol term structure rough volatility power law one day tenor" and "volatility of variance
swap rates term structure short maturity rough Hurst VIX9D VIX1Y" (web, arXiv). New since PRIORART.md (2026-11-26):

- Mouti, "Rough Volatility Across Assets", arXiv [2608.16749](https://arxiv.org/abs/2608.16749) (17 Aug 2026).
  It estimates H from realized volatility and from the ATM-skew term structure across asset classes. For equity
  indices it reports realized-vol H of about 0.20 and option-implied H of 0.21 to 0.28. It does not use
  implied-variance indices or the vol-of-vol term structure, and it does not look at the one-day end.

Nothing found measures the vol-of-vol term structure of implied-variance indices down to a one-day tenor. The
closest work is still arXiv [2611.07120](https://arxiv.org/abs/2611.07120) (RISVIX, VIX9D to VIX1Y levels).

This is research on public market data. It is not investment advice.
