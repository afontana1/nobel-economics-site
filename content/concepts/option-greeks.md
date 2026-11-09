---
slug: option-greeks
title: "Option Greeks: local risk exposures, formulas and hedging errors"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997]
---

# Option Greeks: local risk exposures, formulas and hedging errors

**Definition.** The option Greeks are partial derivatives describing how an option's modeled value changes when inputs or the passage of time change. Delta measures local stock-price sensitivity, gamma delta's slope, vega sensitivity to *volatility input*, theta to calendar time, and rho to the risk-free rate. They are derivatives of a specified pricing model, not generally observable constants or guarantees of realized P&L. Even an option that is delta-neutral can lose money after a large move or volatility shock.

## 1. Local Taylor expansion and assumptions

Write the option's value as $V(S,\sigma,t,r,\ldots)$. For small moves, a second-order approximation gives

$$
\Delta V\approx V_S\Delta S+\tfrac12 V_{SS}(\Delta S)^2+V_\sigma\Delta\sigma+V_t\Delta t+V_r\Delta r.
$$

Here $\Delta_{opt}=V_S$, $\Gamma=V_{SS}$, vega $=V_\sigma$, theta $=V_t$, and rho $=V_r$. The approximation suppresses cross terms like vanna (stock–volatility interaction) and volga (curvature in volatility), and is local in both inputs and time. A full repricing after a major move can differ substantially. Care is also needed with reporting units: a vega of 37.524 means a roughly 37.524 dollar change per *unit* of volatility, or about 0.37524 for a one-percentage-point change.

For a European call in the idealized non-dividend Black–Scholes model,

$$
C=S\Phi(d_1)-Ke^{-r\tau}\Phi(d_2),\quad d_1=\frac{\ln(S/K)+(r+\sigma^2/2)\tau}{\sigma\sqrt\tau},\quad d_2=d_1-\sigma\sqrt\tau.
$$

Differentiate the formula (using $S\phi(d_1)=Ke^{-r\tau}\phi(d_2)$) to obtain

$$
\Delta_C=\Phi(d_1),\quad\Gamma_C=\frac{\phi(d_1)}{S\sigma\sqrt\tau},\quad\mathrm{Vega}=S\phi(d_1)\sqrt\tau.
$$

For a European put under identical assumptions, $\Delta_P=\Phi(d_1)-1$ and gamma and vega equal those of its paired call. These equalities follow from put–call parity and identical contract dates, not the notion that long calls and long puts have the same price direction.

## 2. Numerical Black–Scholes benchmark

Set $S=K=100$, $r=0.05$ continuously compounded, $\sigma=0.20$, and $\tau=1$ year. Then $d_1=0.35$, $d_2=0.15$, $\Phi(d_1)\approx0.636831$ and $\phi(d_1)\approx0.375240$. The model prices the call at approximately $10.450584$. Delta is $0.636831$, gamma is $0.018762$ per dollar of stock-price change, and vega is $37.524035$ per unit of implied volatility. For a modest $\Delta S=+2$ holding other model inputs fixed, delta–gamma approximation gives

$$
\Delta C\approx0.636831(2)+\tfrac12(0.018762)(2)^2\approx1.31014.
$$

The second-order gain is about 0.03752, not zero; simply multiplying delta by $\Delta S$ understates the *modeled* price change for this long-gamma call. A one-volatility-point increase $\Delta\sigma=0.01$ would add about $0.37524$ in the linear vega approximation, not 37.524. These estimates are local, omit cross terms and ignore bid–ask spreads.

## 3. Why delta-neutral is not risk-neutral

Short one call and long $0.636831$ shares removes the first-order exposure to a tiny stock move at the starting point. The position is short gamma: after a large move it tends to lose from convexity unless other premium, theta or volatility effects offset that loss. Gamma also varies with stock price and time to expiry, so the delta-neutral condition must be recalculated. Rebalancing consumes cash and incurs spread and market impact; a hedge can turn otherwise attractive theoretical theta income into poor realized profits.

The differential pricing equation in the Black–Scholes idealization is

$$
V_t+\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV=0.
$$

This relates theta, delta, gamma and financing. It is not permission to earn theta without bearing convexity or volatility risk. The equation assumes a specific diffusion, constant parameters and frictionless continuous replication. Realistic hedging losses from jumps and regime changes are not contradictions of the PDE; they reveal model and implementation limits.

## 4. A contrasting put example

For the same $S,K,r,\sigma,\tau$, put–call parity gives $P=C-S+Ke^{-r}\approx5.573526$. Its delta is $-0.363169$, so a small two-dollar stock rise decreases the modeled put value by about 0.726338 before the gamma term. Gamma remains $0.018762$, adding approximately 0.037524 in the quadratic approximation; hence the two-dollar increase changes the put by approximately $-0.68881$. The difference between call and put price changes should equal the change in stock price when the discounted strike is fixed: approximately 2. This provides a powerful internal consistency check across Greek calculations.

## 5. Model dependence and operational interpretation

When traders recalibrate the entire volatility surface after each underlying move, an option's “observed” delta may depend on a sticky-strike, sticky-delta or other quoting convention. Vega assumes a coordinated change in the model's volatility parameter; a real market smile can twist by strike and maturity. Rho exposures often combine changing rates, forwards, dividends and credit/funding spreads. Theta depends on time convention, weekend treatment and any date-specific dividends or events. No Greek should be reported without contract units, timestamp and modeling assumptions.

An empirical hedge test should specify how Greeks are updated, which input prices are tradeable, how collateral accrues, and how corporate actions are handled. Use out-of-sample errors, stress scenarios, jump risk and liquidity slippage rather than only backtests within a smooth diffusion simulation. The risk of a portfolio with offsetting deltas can be dominated by volatility, correlation or gap risk.

## 6. Exercises with worked solutions

**A.** For delta 0.5 and gamma 0.02, estimate a call's change when stock rises 3, holding volatility fixed. **Solution:** $0.5(3)+0.5(0.02)(3^2)=1.59$. This is the second-order approximation, not an exact repricing.

**B.** A market maker is short 10 calls each with delta 0.6 and multiplier 100. How many shares hedge stock exposure? **Solution:** the short position has delta $-10(100)(0.6)=-600$ shares; buy 600 shares. The hedge remains exposed to gamma, changes in implied volatility and discrete trading costs.

**Counterexample.** A short near-expiry call is delta-hedged on Friday afternoon, but the stock jumps Monday before rebalancing. A continuous-diffusion local hedge does not ensure matched terminal cash flows across that jump; the Greek was never a guarantee.

## Further sensitivity: theta, rho and nonlinearity

For a Black–Scholes European call without dividends, the calendar-time theta (change in value as time advances, with other inputs held fixed) is

$$
\Theta_C=-\frac{S\phi(d_1)\sigma}{2\sqrt\tau}-rKe^{-r\tau}\Phi(d_2).
$$

With the earlier numerical parameters this equals approximately $-6.414028$ per year, or about minus $0.01757$ per calendar day if one mechanically divides by 365. Such daily conversion is a convention rather than a guaranteed realized price decay: moving one day may also change underlying price, implied volatility, interest rates and event risk. The corresponding Black–Scholes call rho is $K\tau e^{-r\tau}\Phi(d_2)$; at the same parameters it is about $53.232$ per unit of continuously compounded interest rate. A one-percentage-point change implies about $0.532$ in the *linear* approximation.

A coherent risk report should say whether theta is computed holding forward, spot or dividend assumptions fixed. It should also evaluate cross terms when volatility and spot moves are correlated. Otherwise a decomposition may attribute a real P&L jump to “unexplained residual” only because it omitted relevant derivatives.


## 7. Source lineage and links

Black and Scholes (1973) and Merton (1973) derived pricing under continuous-time replication; the Greeks are standard derivatives of that model, and later volatility-surface research extends risk descriptions. Sources: [Black–Scholes (1973)](https://doi.org/10.1086/260062), [Cox–Ross–Rubinstein (1979)](https://doi.org/10.1016/0304-405X(79)90015-1). Continue with [the 1997 chapter](../chapters/1997.md), [delta hedging](delta-hedging.md), [self-financing strategies](self-financing-hedge.md), [implied volatility](implied-volatility.md), [put–call parity](put-call-parity.md) and [the volatility surface](option-implied-volatility-surface.md).

All figures use invented parameters, not market observations. Calculated Greeks and the Taylor approximation are checked in the Version 3.8 numerical script; the article does not claim scholarly verification of continuous-time model assumptions.
