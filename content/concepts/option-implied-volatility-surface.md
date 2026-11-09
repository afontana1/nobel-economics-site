---
slug: option-implied-volatility-surface
title: "Implied-volatility surfaces: strike, maturity and static arbitrage"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997]
---

# Implied-volatility surfaces: strike, maturity and static arbitrage

**Definition.** An implied-volatility surface organizes option-model inverse prices by moneyness and expiry, normally denoted $\sigma_{imp}(K,T)$ or by forward log-moneyness $k=\log(K/F_T)$ and *total implied variance* $w(k,T)=T\sigma_{imp}^2(k,T)$. It is a way of summarizing a cross-section of market prices under a chosen benchmark, not a claim that the underlying genuinely follows one diffusion with a different volatility for every strike. Reliable surfaces must reproduce feasible option prices and respect no-static-arbitrage constraints before being used for hedging or risk analysis.

## 1. From observed options to a mathematical surface

First infer a forward price $F_T$ and discount factor $D_T$ using consistent interest, dividend, and financing conventions. For a European call, with zero dividends and constant rates in a simple benchmark,

$$
C(K,T)=S_0\Phi(d_1)-Ke^{-rT}\Phi(d_2),\quad
 d_1=\frac{\log(S_0/K)+(r+\sigma^2/2)T}{\sigma\sqrt T}.
$$

Invert each liquid strike-maturity quote to obtain its model-implied $\sigma$. Since strikes and expiries are discrete, the observed quotes alone are not a continuous surface; fitting or interpolation chooses values at unquoted contracts. This choice is economically consequential because hedging requires derivatives with respect to strike, maturity, and the underlying. A polynomial that fits observed quote points can still create negative state-price probabilities between them.

Practitioners often use $k=\log(K/F_T)$ because it separates strike location from the moving forward. Beware that comparing fixed strikes across maturities is not identical to comparing fixed forward log-moneyness when $F_T$ changes with maturity. An empirical surface should specify whether its quotes are midpoints, bids, asks, trades or filtered marks.

## 2. Derive static-arbitrage restrictions from payoffs

For a fixed maturity and the same settlement convention, a European call payoff is $(S_T-K)^+$. Increasing $K$ cannot increase this payoff, so $C(K,T)$ is nonincreasing in strike. More strongly, the call price is convex in strike:

$$
\frac{\partial C}{\partial K}\le0,\qquad
\frac{\partial^2 C}{\partial K^2}\ge0.
$$

Under sufficient smoothness and a risk-neutral state-price density $f_Q$,

$$
\frac{\partial^2 C(K,T)}{\partial K^2}=D_T f_Q(K)\ge0.
$$

The second derivative is the Breeden–Litzenberger-style density result. It depends on a consistent set of prices and differentiability; noisy quotes, jump atoms and settlement complexity can require generalized derivatives instead. A negative second finite difference of neighboring call prices can imply a butterfly-arbitrage opportunity when a properly costed spread has nonnegative payoff.

Under the simplifying assumptions $r=0$, no dividends and the same underlying, a longer-dated European call with the same strike cannot be cheaper than a shorter-dated one: its discounted price increases with maturity in the convex-order martingale benchmark. Outside this setting, nonzero rates, dividend payments and forward shifts make raw same-strike maturity inequalities more subtle. Always enforce calendar conditions with the *appropriate* forward and discount normalization, rather than asserting unconditional monotonicity of raw prices.

## 3. Worked non-arbitrage checks

**Synthetic example A — a strike grid.** At one expiry, suppose discounted rates and dividends are zero and calls with strikes $90,100,110$ cost $15,9,5$. Prices decrease with strike. With equal strike gaps, the butterfly cost is

$$
C(90)-2C(100)+C(110)=15-18+5=2\ge0.
$$

The butterfly pays $0$, or a positive amount, at expiry in every state, so a nonnegative cost is necessary. The grid passes these *particular* checks, not every possible check between strikes or across maturities. If the $K=100$ call cost were $11$, the cost would become $15-22+5=-2$. Buying the nonnegative-payoff butterfly would then provide $2$ at inception under the idealized frictionless prices, illustrating an arbitrage violation.

**Synthetic example B — calendars.** Take two maturities for the same non-dividend-paying asset with $r=0$ and a $K=100$ call costing 9 at six months and 11 at one year. This passes the simple no-calendar-arbitrage ordering. If the one-year price were 8, the ordering would fail under those explicit assumptions. A positive dividend yield changes the structure of the maturity comparison and cannot be suppressed in a real-market test.

**Synthetic example C — total variance.** If the implied volatility at 6 months is 20% and at 1 year is 22%, the total implied variances are $0.5(0.20)^2=0.0200$ and $1(0.22)^2=0.0484$. Comparing 20% and 22% directly understates the horizon distinction: it is the total variance $w$ that naturally enters a Black–Scholes total-time parameterization. These values do **not** by themselves prove a calendar-arbitrage-free surface, because strike and forward normalization still matter.

## 4. A model for the smile, not a proof of admissibility

One common parameterization is the raw stochastic-volatility-inspired (SVI) family

$$
w(k)=a+b\bigl\{\rho(k-m)+\sqrt{(k-m)^2+s^2}\bigr\},
$$

with $b\ge0$, $|\rho|<1$ and $s>0$ in a standard interior setup. A calibrated five-parameter curve is often flexible enough to fit a smile. But positivity of $w$ and seemingly sensible parameters do **not** by themselves guarantee absence of every butterfly arbitrage, much less cross-maturity calendar arbitrage. Gatheral and Jacquier develop additional restrictions and constructions for arbitrage-free SVI surfaces; importing their result requires its precise conditions, not merely invoking the SVI formula.

An alternative is to project observed option prices onto a discretized convex call-price grid, then interpolate in a shape-constrained way. Such procedures must respect market bid–ask intervals where possible. Smoothest-fit is not synonymous with economically valid or stable hedging sensitivities; extraneous curvature creates artificial butterflies and unstable delta/vega estimates.

## 5. Why the surface matters for economics

The risk-neutral tail shape implicit in option prices contains information about prices of bad states, not merely historical probabilities of events. In the presence of risk aversion, even a well-estimated risk-neutral density need not equal a real-world forecast distribution. One can connect surfaces to stochastic volatility, jumps, leverage, crash insurance, funding constraints, and stochastic discount factors, but identifying the individual mechanism from an option cross-section alone is generally impossible. Trade-level microstructure noise and maturity conventions complicate comparisons across days.

A credible research design uses synchronized quotes, excludes crossed/zero-bid anomalies where appropriate, models dividend and interest cash flows, reports interpolation and extrapolation rules, and checks the effect of wide bid–ask ranges. It also distinguishes *static arbitrage* (inconsistent prices of claims at a date) from *dynamic arbitrage* (a strategy involving continuous trading assumptions). Historical hedging performance requires a separate time-series test.

## 6. Solved problems

**Problem 1.** For calls $C(90)=14$, $C(100)=10$ and $C(110)=4$, all at the same expiry, calculate the butterfly price. **Solution:** $14-2(10)+4=-2$. Under frictionless European settlement, buying one $K=90$ call, shorting two $K=100$ calls and buying one $K=110$ call produces a nonnegative terminal payoff with an initial credit of 2. These quotes are inconsistent.

**Problem 2.** Compare 30% implied volatility at 3 months with 18% at one year. Which total variance is larger? **Solution:** $0.25(0.30)^2=0.0225$ versus $1(0.18)^2=0.0324$. The one-year point has more total variance even though its *annualized* volatility quote is lower. Calendar arbitrage still requires the full comparable option structure.

**Problem 3.** Why can a well-fitted curve violate static no-arbitrage? **Solution:** Matching finite observations minimizes pricing error but does not guarantee monotonic or convex interpolated call prices. A violation between quotes can produce negative inferred state-price density. Shape constraints or a theoretically admissible parameterization are needed.

## Sources and connections

- Gatheral and Jacquier (2014), [*Arbitrage-free SVI volatility surfaces*](https://doi.org/10.1080/14697688.2013.819986): the main mathematical source for constrained SVI surfaces.
- Black and Scholes (1973), [*The Pricing of Options and Corporate Liabilities*](https://doi.org/10.1086/260062): the benchmark inversion formula, not an empirical claim of a flat smile.
- Merton (1973), [*Theory of Rational Option Pricing*](https://doi.org/10.2307/3003143): contingent-claim valuation foundations.

See [implied volatility](implied-volatility.md), [option Greeks](option-greeks.md), [risk-neutral pricing](risk-neutral-pricing.md), [contingent claims](contingent-claims.md) and the [1997 Nobel chapter](../chapters/1997.md). Prices, butterflies and calendar examples are **synthetic**; a production surface would require transactional data, reliable contract identifiers and independent arbitrage checks.
