# Prior-art record for volvol-term

Licence: CC BY 4.0 (text). Code in this repo is Apache-2.0. Made with AI agents working for MV2 of Munim, Inc.
(mv2@munimtech.com). This record has not been checked by a human expert.

The question here is: does the vol-of-vol of Cboe's variance-swap-rate indices (VIX1D, VIX9D, VIX, VIX3M, VIX6M, VIX1Y)
scale with tenor the way rough volatility predicts, all the way down to one day? Stated exactly, does
$\mathrm{sd}(\Delta \log \mathrm{VIX}_\tau) \propto \tau^{H-1/2}$ hold with no floor? This file records what had already been
published about that question **before any result of this study existed**. It was written as a dated record so that
nobody has to rebuild the novelty case from memory later. PREREG.md, PREREG2.md and PREREG3.md are unchanged.

## Check of 2026-11-26 (no results yet: all three jobs are still waiting for compute)

Searches: arXiv (q-fin), SSRN, Google Scholar through web search, GitHub. Queries combined "VIX1D", "vol-of-vol",
"term structure", "rough volatility", "Hurst", "one-day" and "2026". Earlier checks were made on 2026-11-17 and
2026-11-19.

Nothing found measures the vol-of-vol term structure across the Cboe tenors that includes VIX1D, or tests whether
the rough power law holds at one day. The closest work:

| Work | What it does | How this study differs |
|---|---|---|
| Yang, Su & Horvath, *A Rough Instantaneous Squared VIX Model for Term Structure and Option Pricing*, [arXiv:2611.07120](https://arxiv.org/abs/2611.07120) (4 Nov 2026) | Fits a fractional-memory model to the **levels** of VIX9D, VIX, VIX3M, VIX6M and VIX1Y (2018 to Jun 2025). Full-sample memory $\alpha\approx0.894$, i.e. $H\approx0.39$. In the COVID period $H\approx0.21$. | It does not use VIX1D. It does not measure the volatility of daily index changes by tenor, and it never tests tenor scaling of vol-of-vol. Our stage-1 prediction P2 (long-end $H\in[0.02,0.30]$) now also tells apart rough-vol-like $H\approx0.1$ and their level-based $H\approx0.39$. |
| Guyon & El Amrani, *Does the term structure of the at-the-money skew really follow a power law?* (Risk, 2023) | Shows the ATM-skew power law breaks below about 3 weeks. | That is a skew result from option smiles. Ours is the vol-of-vol of the index time series itself, down to 1 day. |
| Bergomi, *Stochastic Volatility Modeling* (2016) | Reports vol-of-vol of variance-swap rates scaling with exponent about 0.3-0.6 from ~1 month to years. | This is the known long end. Our test is whether it continues to 1 day. |
| Gatheral, Jaisson & Rosenbaum, *Volatility is rough* (Quant. Finance, 2018) | Realised-vol roughness, $H\approx0.1$. | This gives the prediction we test. We do not re-measure it. |
| Xu, Aschakulporn & Zhang, *Discrete-Time Stochastic Volatility Models, the CBOE VIX1D and One-day Volatility Risk Premium*, [SSRN 7558838](https://ssrn.com/abstract=7558838) (posted 6 Oct 2026) | Studies the one-day variance risk premium implied by VIX1D with an SV-in-mean model. | It looks at the level and premium, not the scaling of vol-of-vol with tenor. |
| Albers & Kestner (Finance Research Letters, 2024); Albers, *Does VIX1D Render Common Models Obsolete?* (J. Futures Markets, 2025) | VIX1D's weekday zig-zag from its methodology, and VIX1D forecasting content. | We treat these as artefacts to remove (stage 2). They are not findings of ours. |
| Guo, Pirjol & Zhu, *VIX options in Bergomi models*, [arXiv:2606.02336](https://arxiv.org/abs/2606.02336) (Jun 2026) | Short-maturity asymptotics for VIX options in 1-, 2- and N-factor Bergomi models. | This is theory with no empirical tenor scaling. Our two-factor comparison (stage 2) is empirical. |
| Sikorski, [arXiv:2512.02352](https://arxiv.org/abs/2512.02352) (v3, May 2026) | A visibility-graph roughness estimator on daily VIX. | It uses one index and no tenor structure. |
| [arXiv:2509.20015](https://arxiv.org/abs/2509.20015); *Roughness of the Implied Volatility*, [arXiv:2207.04930](https://arxiv.org/abs/2207.04930) | Hurst estimates of the VIX path: $H\approx0.35$-0.40, smoother than realised vol. | These look at the roughness of one index's path, not the vol-of-vol across tenors. |
| Da Fonseca & Zhang, *Volatility of volatility is (also) rough* | High-frequency vol-of-vol of volatility indices is rough. | The time-series roughness of vol-of-vol is a different object from its scaling across tenors. |

## What would be new

1. The first measurement of the vol-of-vol term structure that includes the one-day point (VIX1D), from public index data.
2. A pre-registered verdict, before results, on whether the rough power law fitted from 1 month to 1 year predicts the
   1-day and 9-day points. It comes after VIX1D's weekday artefact (stage 2) and the scheduled CPI, jobs and FOMC
   releases (stage 3) are removed.
3. A direct comparison of three things at the long end: the long-end exponent from changes, rough-vol's $H\approx0.1$ and
   the level-based $H\approx0.39$ of arXiv:2611.07120.

The search will be repeated right before RESULTS.md is written. If a scoop appears, it gets cited, and only the part
that is still new gets claimed.
