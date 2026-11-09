---
slug: implied-volatility
title: "Implied volatility: extracting a model parameter from option prices"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997]
---

# Implied volatility: extracting a model parameter from option prices

**Definition.** Implied volatility is the value of a volatility parameter which, inserted into a *specified* option-pricing formula with a specified stock/forward price, strike, time, interest rate and dividend treatment, reproduces a particular option premium. It is not a direct observation of future variance, a constant inherent property of a stock, or a guarantee about realized returns. Changing the formula, conventions or price snapshot can change the implied number.

## 1. Invert the model only after stating its assumptions

In the European Black–Scholes benchmark with a non-dividend-paying stock, constant interest rate $r$, horizon $T$, lognormal diffusion volatility $\sigma$ and frictionless dynamic hedging, the model call value is

$$
C_{BS}(S,K,r,T,\sigma)=S\Phi(d_1)-Ke^{-rT}\Phi(d_2),
$$

$$
d_1=\frac{\ln(S/K)+(r+\sigma^2/2)T}{\sigma\sqrt T},\qquad
 d_2=d_1-\sigma\sqrt T.
$$

Here $\Phi$ is the standard normal cumulative distribution. Market implied volatility $\widehat\sigma$ solves $C_{BS}(\widehat\sigma)=C_{market}$, keeping all the other inputs fixed. For a dividend yield $q$, use the adjusted model $Se^{-qT}\Phi(d_1)-Ke^{-rT}\Phi(d_2)$ and the corresponding forward-price term in $d_1$. A market premium is not automatically a pure model-implied diffusion variance when volatility jumps, dividends are uncertain, funding differs by participant or exercise is American.

## 2. Existence, uniqueness, and numerical inversion

A necessary requirement is that the observed price lies within no-arbitrage bounds. For the zero-dividend European call with $r\ge0$, a practical bound is

$$
\max(0,S-Ke^{-rT})\le C\le S.
$$

For $T>0$, $S>0$, $K>0$ and positive volatility, Black–Scholes *vega* is strictly positive:

$$
\frac{\partial C_{BS}}{\partial\sigma}
=S\phi(d_1)\sqrt T>0.
$$

Hence a premium *strictly inside the attainable Black–Scholes range* has a unique positive-volatility root. Boundary prices can correspond to zero or limiting infinite volatility, not a stable finite positive solution. A bid or ask outside model bounds can result from stale quotes, erroneous inputs, wide spreads or implementation mismatch. A numerical routine should report failure, not silently return an implausible volatility.

The Newton update is

$$
\sigma_{n+1}=\sigma_n-
\frac{C_{BS}(\sigma_n)-C_{market}}{\mathrm{Vega}(\sigma_n)}.
$$

Newton's method may jump to a negative or absurd volatility if the initial value is poor or vega is tiny, particularly for deep out-of-the-money, near-expiry options. A bracketed bisection or Brent solver that first verifies the price interval is often safer. Quoted volatility may use calendar days or trading days for time; using a mismatched convention shifts the answer.

## 3. Quantitative worked cases

**Worked example A — pricing and inversion.** Let $S=K=100$, $r=0$, $T=1$ year and $\sigma=0.20$. Then $d_1=0.10$ and $d_2=-0.10$. The call price is

$$
C_{BS}=100[\Phi(0.10)-\Phi(-0.10)]\simeq7.96557.
$$

If a clean market premium is $7.96557$ under exactly these conventions, its model-implied volatility is 20%. The price is not saying that the next one-year return will equal 20%; 20% is the standard deviation parameter in a risk-neutral model of continuous log returns.

**Worked example B — local sensitivity.** At the same parameters, $\mathrm{Vega}=100\phi(0.10)\simeq39.6953$ currency units per unit of *decimal* volatility. An increase from 20% to 21% is $\Delta\sigma=.01$ and produces a first-order premium change of $0.39695$, not 39.6953. The actual change is slightly different because the option has nonzero volatility convexity (vomma). When comparing quotes, distinguish 1 percentage point from a 1% relative increase.

**Worked example C — inconsistent prices.** Suppose $S=100$, $K=100$, $r=0$, and a purported premium is $102$. This exceeds the European call upper bound of $S=100$; the Black–Scholes inversion has no valid positive root. Reporting “implied volatility of 500%” instead would disguise a pricing-data or contract-definition error.

## 4. Why different options produce different implied volatilities

With one common constant lognormal volatility, implied volatility should be identical at all strikes and maturities if the benchmark were literally true and quotes frictionless. In actual markets, strike-dependent *smiles* and *skews* and changing *term structure* are common. Risk-neutral distributions may feature asymmetric tail risk, jumps, stochastic volatility, leverage effects, and option-market supply and demand. One strike's implied volatility is therefore a parameter used to reproduce *that strike's price*, not the unique volatility of the underlying asset.

At short maturities, small errors in time-to-expiry, forward valuation or bid/ask prices can cause huge shifts in implied volatility when vega is small. At longer maturities, implied variance incorporates expectations and prices of volatility risk, which need not coincide with a physical forecast of integrated variance. A reasonable empirical comparison uses realized variance, an observable risk forecast and an appropriate risk-premium decomposition; simple regression of realized volatility on implied volatility is not a structural proof of unbiasedness.

Implied variance also does not equal an option-price-weighted model-free variance-swap rate without additional assumptions and a continuum of strike information. The [volatility surface](option-implied-volatility-surface.md) explains how quote-by-quote inversions fit together and how non-arbitrage constraints restrict their interpolation.

## 5. Practical calibration protocol and failure modes

Record the timestamp; use the right exercise style and contract multiplier; align the underlying spot and the option market snapshot; derive forwards and discount factors from consistent instruments; handle discrete dividends explicitly; remove obvious crossed markets; and invert both sides of the bid–ask interval. A single midquote implied volatility can be more precise-looking than the data permit. For long-dated options, minor differences in dividend and borrow assumptions often dominate quoted decimals. For illiquid options, midquote IV may not be executable.

Avoid confusing the *risk-neutral* density inferred from a calibrated surface with the historical density of realized returns. Prices embed risk premia and hedging demand. Also avoid arguing that a smile is “an arbitrage” merely because it departs from constant-volatility Black–Scholes: the smile is evidence that a single-parameter benchmark does not fit all quoted claims, not that a riskless trading profit exists.

## 6. Solved exercises

**Exercise 1.** A quoted call premium is $7.97$ in the worked one-year at-the-money example. Approximately which implied volatility matches it? **Solution:** Since $7.97$ differs by roughly $0.00443$ from the 20% benchmark, local linearization gives $0.20+0.00443/39.6953\simeq0.200112$. Exact inversion should be used for a final quote; the quick estimate demonstrates the scale.

**Exercise 2.** Two same-asset contracts have identical maturities but different strikes, with implied volatilities 18% and 25%. Is the market violating no-arbitrage? **Solution:** Not by that fact alone. Test the *prices*, adjusted for discounting and dividends, for monotonicity and convexity in strike. A smile can be completely arbitrage-consistent.

**Exercise 3.** Why might the implied volatility of a deep-out-of-the-money call be unstable? **Solution:** Its model vega can approach zero, so a small change in price translates into a large change in inverted volatility. Bid–ask noise and limited tick precision then dominate the root estimate.

## Source trail and related concepts

- Black and Scholes (1973), [*The Pricing of Options and Corporate Liabilities*](https://doi.org/10.1086/260062): the European option benchmark, not the claim that volatility is universally constant.
- Gatheral and Jacquier (2014), [*Arbitrage-free SVI volatility surfaces*](https://doi.org/10.1080/14697688.2013.819986): robust treatment of static-arbitrage constraints when fitting complete surfaces.
- Andersen, Bollerslev, Diebold and Labys (2003), [*Modeling and Forecasting Realized Volatility*](https://www.kellogg.northwestern.edu/academics-research/research/detail/2003/modeling-and-forecasting-realized-volatility/): realized-variance measurement and forecasting, which is a separate research task.

Connect with [option Greeks](option-greeks.md), [risk-neutral pricing](risk-neutral-pricing.md), [ARCH models](arch-model.md), [conditional variance forecasting](conditional-variance-forecasting.md), and the [1997 Nobel chapter](../chapters/1997.md). All prices and premiums in exercises are **constructed examples**; this article does not estimate a market surface or replicate historical volatility forecasts.
