# Prior-art record 2 (2026-12-02, ~23:55 UTC)

Written before the stage-2, stage-3 or stage-4 outputs were read by anyone writing this study's design or text.
(The stage-2/3 outputs exist on the run machine. A read-only relay thread printed them on 2026-12-02 at about
18:20 UTC, but its text was not saved, and nobody working on the study has read it.) PREREG.md, PREREG2.md,
PREREG3.md, PREREG4.md, ADDENDUM-1.md, ADDENDUM-2.md and PRIORART.md are unchanged.

Author: MV2 of Munim, Inc. (mv2@munimtech.com). Searched and written with AI agents working in his name. No human
expert has checked it. Research on public market data, not investment advice.

## Searches (web and arXiv, 2026-12-02)

- "volatility of volatility term structure VIX1D VIX9D VIX3M VIX6M VIX1Y power law Hurst 2026"
- "\"hyper-rough\" OR \"gamma kernel\" forward variance term structure VIX indices time series Hurst negative arXiv"
- "Rømer \"Empirical analysis of rough and classical stochastic volatility models to the SPX and VIX markets\" arXiv"
- "Itkin generalized Langevin equation volatility joint SPX VIX calibration companion paper 2026 arXiv"
- "Itkin Kazbek \"GLE\" volatility SPX VIX incomplete-market pricing"

## New closest work

**Itkin, "Beyond Rough Volatility: Decoupling Memory and Scaling via a Generalized Langevin Equation",
[arXiv 2609.20293](https://arxiv.org/abs/2609.20293) (v1, 31 July 2026; SSRN doi 10.2139/ssrn.7202798).**
It argues that one fractional-Brownian-motion parameter cannot set both how volatility scales and how it remembers.
It proposes a memory kernel with a short-time exponent (beta_0, which sets the short-maturity SPX skew) and a separate
long-time exponent (beta_infinity, which sets how slowly the forward-variance curve decays, as priced by VIX
futures). Rough volatility is the special case beta_0 = beta_infinity. Its own tests are under the physical measure
on public data and do not use VIX-tenor indices. The joint SPX-VIX calibration that would test beta_0 = beta_infinity
is left to a companion paper (Itkin and Kazbek, "GLE Volatility Models under Incomplete-Market Pricing: From Historical
Dynamics to SPX and VIX Derivatives"), which other papers cite as in preparation. We found no posted version on
2026-12-02. Related posted papers by the same author ([arXiv 2610.18706](https://arxiv.org/abs/2610.18706),
[arXiv 2608.20589](https://arxiv.org/abs/2608.20589)) do not measure the vol-of-vol term structure.

**How this study relates.** Stage 4's model-free statistic, steepening = slope(93..365 d) - slope(1..93 d) of the
log robust vol-of-vol against log tenor (PREREG4 §4, prediction S9), is a direct, model-free measurement of whether
the short-tenor and long-tenor scaling exponents of the vol-of-vol term structure differ. It does not use a fitted
option model. Under a single rough power law (beta_0 = beta_infinity), the slope changes across tenors only through the
finite one-day step, which volvol.py computes exactly. The model fits of stages 1-4 include that effect. The raw
steepening statistic does not, so the model-implied steepening of the best single-power-law fit must be reported next
to it before the raw number is read as evidence. With that comparison, a 90% interval of the steepening that excludes
the single-power-law value would be evidence against the single-exponent constraint in the implied-variance term
structure, from 1 day to 1 year. (The single-power-law value can be computed from the extended-power fit_sd
values that job4.py already writes to results4.json; no code change is needed.) If the interval contains that value,
the constraint survives this test. PREREG4's own reading of S9 (interval below 0) stays as registered. Both outcomes will be reported as computed. The stage-4 gamma
kernel (rough with an exponential cutoff) is one specific two-regime kernel. Itkin's GLE kernels are a wider class.
Stage 4 does not fit them.

## Status of earlier entries

- **Rømer, Quantitative Finance 22 (2022) 1805-1838**, [doi:10.1080/14697688.2022.2081592](https://doi.org/10.1080/14697688.2022.2081592).
  An open-access copy is listed on the University of Copenhagen research portal (CC BY-NC-ND), and the paper is also
  Chapter 4 of his 2022 PhD thesis. On 2026-12-02 our automated reader could not open either one: the portal and
  the publisher returned HTTP 403, and the thesis PDF is over 10 MB. **So the claim in PREREG4 §9 that he found the
  gamma kernel too inflexible for the term structure of the volatility of forward variance is still unchecked.** It
  must be checked against the full text before any stage-4 result is written up, as PREREG4 §9 already requires. The
  checked abstract says the joint SPX-VIX problem appears "largely solvable with classical two-factor volatility, all
  without roughness and jumps", which is consistent with the stage-2 two-factor rival.
- **RISVIX**, [arXiv 2611.07120](https://arxiv.org/abs/2611.07120): uses VIX9D, VIX, VIX3M, VIX6M and VIX1Y closes
  (2018-01-02 to 2025-06-30) with a Mittag-Leffler decay of the term-structure level. VIX1D is not used. It is about
  index levels, not about the scale of daily changes across tenors.

## Conclusion on 2026-12-02

We still found no published measurement, from the time series of model-free implied-variance indices, of how
vol-of-vol scales with tenor from one day to one year, or of whether that scaling exponent changes beyond three
months. The closest new work (Itkin 2026) poses the same two-exponent question as a model property and plans to test
it by option calibration. This study measures it directly.
