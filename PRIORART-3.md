# Prior-art record 3 (2026-12-09, ~20:30 UTC): the Rømer check, done

Written before the stage-2, stage-3 or stage-4 outputs were read by anyone writing this study's design or text.
(Stage 4 was launched on the run machine on 2026-12-07 at 11:26 UTC, after its 41 unit tests passed; its results
have not been opened. The stage-2/3 outputs exist on the same machine and are still unread.) PREREG.md, PREREG2.md,
PREREG3.md, PREREG4.md, ADDENDUM-1.md, ADDENDUM-2.md, PRIORART.md and PRIORART-2.md are unchanged.

Author: MV2 of Munim, Inc. (mv2@munimtech.com). Read and written with AI agents working in his name. No human expert
has checked it. Research on public market data, not investment advice.

## 1. What was checked

PREREG4 §9 and PRIORART-2 both said that the claim "Rømer found the gamma kernel not flexible enough for the term
structure of the volatility of forward variance" came from a search summary and had not been checked against the
full text. On 2026-12-09 the full published text was read: Rømer, S. E., "Empirical analysis of rough and classical
stochastic volatility models to the SPX and VIX markets", Quantitative Finance 22(10), 1805-1838 (2022),
[doi:10.1080/14697688.2022.2081592](https://doi.org/10.1080/14697688.2022.2081592), open access (CC BY-NC-ND) on the
University of Copenhagen research portal. Page numbers below are the journal's.

## 2. What Rømer actually does and finds

- **Method: option calibration, not a time-series measurement.** Part one calibrates Heston, rough Heston, rough
  Bergomi and an extended rough Bergomi model to SPX options on 3,775 trading days from May 2004 to May 2019 (p. 1813,
  neural-network pricers). Part two calibrates richer models by Monte Carlo on three dates (2011-10-14, 2012-09-04,
  2017-01-13; VIX at 28.24, 17.98, 11.23) to SPX options and jointly to SPX and VIX options (p. 1827). Nothing in the
  paper measures the volatility of the variance-swap (VIX-tenor) indices as a time series, and the data end in 2019,
  before VIX1D existed.
- **The gamma kernel.** Section 5.1, eq. (20): \(K(t) = e^{-\lambda t} t^{\alpha}\), \(\lambda \ge 0\),
  \(\alpha \in (-1/2, 0]\), time in years. He uses it so that the variance of the driving Gaussian stays bounded and
  so that the singular part (\(\alpha\)) and the long-term decay (\(\lambda\)) can be set separately (p. 1823). It is
  the same family as stage 4's rough-with-cutoff kernel, with \(\alpha = H - 1/2\) and our \(\lambda\) in per-day units.
- **One factor: the cutoff barely helps the SPX fit.** Table 6 (p. 1828): rough Bergomi with the pure fractional
  kernel (RB-F) has errors 35, 41 and 86 bps on the three dates; with the gamma kernel (RB) 32, 36 and 87 bps. His
  words (p. 1829): "a very limited improvement, if any". The calibrated RB cutoffs are \(\lambda\) = 0.88, 1.00 and
  14.79 per year (about 415, 365 and 25 calendar days) with \(\alpha\) = -0.36, -0.33 and -0.12 (H = 0.14, 0.17 and
  0.38). The first two cutoffs sit at the long end of stage 4's S6 window (30 to 365 days); the low-volatility date is
  near its short end.
- **Two factors: the kernel shape stops mattering.** Table 6: the two-factor Bergomi model (2F-B, two exponential
  kernels) fits at 7, 11 and 39 bps and its gamma-kernel version (2F-RB) at 7, 11 and 38 bps. In the joint SPX-VIX
  calibration (Table 9, p. 1831) the shifted two-factor gamma model S-2F-RB calibrates to \(\alpha_1 = \alpha_2 = 0\)
  on two of three dates, i.e. it chooses a purely exponential two-factor model (p. 1836). His 2F-B timescales (SPX
  only): fast factor \(\lambda_1\) = 71.7, 92.8 and 74.6 per year (about 4 to 5 calendar days), slow factor
  \(\lambda_2\) = 1.17, 1.46 and 2.89 per year (about 125 to 310 days), with about 90% of the log-variance weight
  on the fast factor (\(\theta \approx 0.90\)).
- **The sentence behind the claim.** The one-factor shifted mixture gamma model S-M-1F-RB calibrates jointly at 197
  bps on 2011-10-14 against 84 bps for the two-factor S-2F-RB (Table 9), and the footnote on p. 1835 reads: "The poor
  joint calibration of S-M-1F-RB suggest that even the gamma kernel is not flexible enough to model the term
  structure of volatility of \(\xi_t(\cdot)\), at least for this type of model." The section-4 summary (p. 1821) says
  the fractional kernel "is not flexible enough to separate the short and long time scale properties of volatility".
- **His own limit.** p. 1833: the results cannot say "whether or not volatility truly is rough as that can only be
  finally answered in the asymptotic limit of very small time-scales"; the point is that at the scales relevant to
  SPX and VIX option pricing, two exponential factors do the job.

So the claim is **verified in substance, with a precise scope**: Rømer's evidence is risk-neutral, cross-sectional
(option smiles on three dates for the gamma kernel), and about a one-factor gamma kernel losing to a two-factor
exponential kernel. He does not fit any kernel to the term structure of vol-of-vol measured from index time series.

## 3. What this means for stage 4 (reporting rules, fixed before any stage-4 number is read)

1. **S4 and S8 are a direct, independent test of Rømer's two findings in the physical measure.** S4 (gamma SSE below
   half the extended-power SSE) asks whether the cutoff helps at all, as his RB vs RB-F comparison did for option
   smiles. S8 (gamma beats the two-factor kernel at the one-day hold-out) asks whether one rough-with-cutoff factor
   can do what his two exponential factors do. If S4 fails or S8 fails, the write-up must say that it agrees with
   Rømer (2022) from a different direction (time series of implied-variance indices, 2022-2026, down to one day).
   If both hold, the write-up must say that it disagrees with his option-based picture and give the numbers.
2. **The fitted timescales must be compared with his.** Rømer's calibrations supply prior-art values to put next to
   ours: a one-factor cutoff of roughly one year on two dates and 25 days on a low-volatility date; a fast
   two-factor timescale of 4 to 5 days and a slow one of 4 to 10 months. Stage 2's two-factor fit (Q-predictions)
   and stage 4's gamma fit (S5, S6) will be reported with his values in the same table, in the same units (days).
   Agreement or disagreement is reported, not explained away.
3. **Scope sentence for any write-up.** "Rømer (2022) found, by option calibration, that a gamma kernel adds little to
   a one-factor rough model and that two exponential factors fit SPX and VIX smiles about as well as any rough
   kernel. We ask the same question of the time series of Cboe's VIX1D to VIX1Y indices, which no option
   calibration sees, and which reach a one-day tenor that did not exist when his data end (2019)."

## 4. Searches re-run on 2026-12-09 (web, arXiv)

- "Itkin Kazbek GLE volatility models incomplete-market pricing arXiv 2026": the companion paper is still cited only
  as "in preparation" (in [arXiv 2610.18706](https://arxiv.org/abs/2610.18706) and
  [arXiv 2609.37872](https://arxiv.org/abs/2609.37872)). No posted version found.
- "VIX1D vol-of-vol term structure roughness one-day 2026 arXiv": nothing new beyond RISVIX
  ([arXiv 2611.07120](https://arxiv.org/abs/2611.07120)) and Ye, Fan and Kwok (J. Futures Markets 46, 2026,
  [doi:10.1002/fut.70082](https://doi.org/10.1002/fut.70082)), who fit a Markovian approximation of rough Heston to
  the VIX term structure of levels, not to the scale of daily changes, and do not use VIX1D.
- "hyper-rough volatility VIX negative Hurst empirical 2025 2026": theory only (Abi Jaber and De Carvalho,
  [arXiv 2303.07222](https://arxiv.org/abs/2303.07222), hyper-rough Heston for H in (-1/2, 1/2)); the only new
  empirical VIX item ([arXiv 2512.02352](https://arxiv.org/abs/2512.02352), a visibility-graph roughness estimator on
  daily VIX closes to April 2026) reports the usual H of about 0.05 to 0.15 for the VIX level path and nothing on
  tenors. No published estimate of a negative H from implied-variance indices was found.

## 5. Conclusion on 2026-12-09

The Rømer check that PREREG4 §9 required is done. The gap this study fills is unchanged: no published time-series
measurement of how vol-of-vol scales with tenor from one day to one year, and no fit of hyper-rough or
rough-with-cutoff kernels to it. Rømer's option-based numbers are now the fixed comparison set for stages 2 and 4.
