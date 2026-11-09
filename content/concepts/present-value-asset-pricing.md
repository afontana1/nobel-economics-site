---
slug: present-value-asset-pricing
title: "Present-value asset pricing: cash-flow news, discount-rate news and bubbles"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [2013, 1997]
---

# Present-value asset pricing: cash-flow news, discount-rate news and bubbles

**Definition.** The present-value approach values an asset as the discounted value of future cash flows to its owner. The simplest version uses a constant discount rate; modern conditional models use a stochastic discount factor to value payoffs whose risk changes across states. A present-value equation is an equilibrium *pricing restriction*, not a promise that dividends are known or a complete empirical model of prices. It also needs an explicit condition on terminal resale value to rule out self-sustaining bubbles.

## 1. From the one-period return identity to infinite horizon

Let $P_t$ be an ex-dividend stock price and $D_{t+1}$ the dividend paid during the next period. Gross stock return is

$$
R_{t+1}=\frac{P_{t+1}+D_{t+1}}{P_t}.
$$

With a constant required gross return $R=1+r$, a restrictive risk-adjusted pricing assumption gives $P_t=E_t[(P_{t+1}+D_{t+1})/R]$. Substitute the same expression forward one period, then repeatedly. After $T$ steps,

$$
P_t=\sum_{j=1}^T\frac{E_t[D_{t+j}]}{R^j}+\frac{E_t[P_{t+T}]}{R^T}.
$$

Only if the discounted terminal-value term converges to zero as $T\to\infty$ may we replace the right-hand side with the discounted expected dividend stream alone. This is the transversality or no-bubble restriction in the simple setting. Without it, a positive bubble component obeying a homogeneous present-value recursion can be added to the dividend fundamental. Ruling out such components requires economic boundary conditions, not simply announcing that prices reflect fundamentals.

Under general stochastic discount factors the appropriate multi-period formula uses a *product* of pricing kernels:

$$
P_t=E_t\!\left[\sum_{j=1}^T M_{t,t+j}D_{t+j}+M_{t,t+T}P_{t+T}\right],
$$

where $M_{t,t+j}$ is the intertemporal marginal-price process from $t$ to $t+j$. Risk premia, correlations and time variation now enter valuation. Discounting every expected dividend by a single observed Treasury rate is generally incorrect for risky equity cash flows.

## 2. Gordon-growth model and a checked example

If the next dividend is $D_1$ and expected dividends thereafter grow deterministically at rate $g$ while the required return is the constant $r>g$, the geometric sum yields

$$
P_0=\sum_{j=1}^{\infty}\frac{D_1(1+g)^{j-1}}{(1+r)^j}=\frac{D_1}{r-g}.
$$

This formula is extremely sensitive to $r-g$. With $D_1=4$, $r=0.06$ and $g=0.02$, price is $4/0.04=100$. If $r$ increases to 0.07 while cash-flow forecasts remain unchanged, price falls to $4/0.05=80$. If $g$ approaches $r$, the calculated price diverges: that is a warning about an implausible perpetual-growth assumption rather than evidence that the asset has infinite real value.

Differentiation illustrates discount-rate sensitivity:

$$
\frac{\partial P_0}{\partial r}=-\frac{D_1}{(r-g)^2}.
$$

At the original parameters the derivative is $-4/(0.04)^2=-2500$ dollars per unit change in $r$, so a one-percentage-point increase gives a *local* prediction of about minus 25. The exact change from 6% to 7% is minus 20 because the model is nonlinear. Report which calculation is a first-order approximation and which is exact.

## 3. Cash-flow news versus discount-rate news

A price can move because investors revise forecasts of dividends, revise required returns, or both. In an idealized log-linear present-value decomposition, unexpected returns can be interpreted as revisions to expected future cash flows minus revisions to expected future returns. This is a decomposition conditional on the model and information set, not a machine that identifies psychological sentiment from prices alone. Expected-return changes are especially important when dividend growth is comparatively smooth and price–dividend ratios vary dramatically.

Consider a company whose expected next-period payoff is 106 and whose required gross return is 1.06: its price is 100. If the expected payoff remains 106 but the required gross return changes to 1.08, price drops to $106/1.08\approx98.148$. A raw price decline of roughly 1.852 is fully consistent with unchanged cash-flow news in this one-period model. Conversely, if the discount factor stays at 1.06 and expected payoff rises to 108, price rises to about 101.887. The two mechanisms cannot be separated from prices alone without additional observable restrictions.

## 4. Bubble and terminal-value counterexample

Consider an asset that pays no dividends. If its price is expected to grow at exactly the required gross return, $E_t[P_{t+1}]=RP_t$, it satisfies the one-period valuation equation for any positive $P_t$. Yet the discounted expected terminal value does not vanish. The infinite-horizon dividend-only formula would give zero, revealing the importance of the boundary condition. Whether such a price can persist in a real economy depends on finite horizons, market structure, rationality, arbitrage constraints and equilibrium assumptions. The elementary equation alone neither proves that real-world bubbles exist nor that they cannot.

Firms may return value through repurchases, takeovers or liquidation rather than recorded dividends. A narrow test based solely on observed dividends may miss these payouts. Share issuance, dilution and changing firm composition also matter. Using adjusted total payouts can improve measurement but introduces valuation and data-handling choices that should be documented.

## 5. Empirical tests and why interpretation is difficult

Long-run dividend forecasts are noisy; discount rates are unobserved and can change with risk aversion and business-cycle conditions. The historical-price data used in dividend-volatility studies require choices about inflation adjustment, index construction, survivor composition and horizon. Shiller's volatility tests challenge restrictive fixed-discount specifications; Campbell–Shiller decompositions connect variation in dividend-price ratios to expected future dividend growth and expected future returns. Rejecting a constant-discount model does not establish a unique behavioral cause, nor does fitting time-varying rates prove all market prices efficient.

A research exercise should announce payout definitions, horizon, information set, return benchmark and terminal condition before fitting models. Use rolling or genuine out-of-sample forecasts, report confidence intervals, address persistent predictive regressors and distinguish the *present-value identity* from a structural explanation of cash flows and discounting.

## 6. Solved exercises

**A.** Next dividend $D_1=3$, required return 8%, permanent growth 3%. **Solution:** $P=3/(0.08-0.03)=60$. A sudden shift to 9% makes the same dividend path worth $3/0.06=50$.

**B.** An asset pays 20 next year and then ceases. Required gross return 1.10. **Solution:** $P_0=20/1.1\approx18.1818$. The infinite-dividend perpetuity formula is inapplicable because the stream ends.

**Failure case.** A researcher discounts expected equity dividends at the riskless rate without a risk adjustment and calls the difference “mispricing.” That conclusion already assumes away equity risk premia and changing discount factors. It is not an independently identified efficiency test.

## Supplement: a finite-horizon valuation with resale value

Suppose an asset pays dividend 3 next year and dividend 4 two years from now, when it can also be sold for an expected 50. With required gross return 1.10 under the illustrative constant-discount assumption,

$$
P_0=\frac{3}{1.10}+\frac{4+50}{1.10^2}\approx2.727273+44.628099=47.355372.
$$

The terminal sale proceeds are not automatically a bubble: they represent what the next owner expects the asset to be worth, and can ultimately be justified by still later cash flows. A bubble issue arises only if repeated forward substitution leaves a nonzero discounted terminal component without appropriate economic restrictions. Truncating a model at two years and deleting resale value would badly undervalue an ordinary ongoing business. Conversely, inventing a high terminal multiple to justify a preferred purchase price is not an independent estimate of fundamentals.

The same calculation illustrates duration. Most value in this finite example comes from the second-date payment and resale, making the price sensitive to long-horizon discounting. A researcher should report how much terminal-value uncertainty is doing the work and run sensitivity checks instead of presenting the point estimate as a precisely identified fundamental.


## 7. Reading routes and status

Shiller (1981) studies price-versus-dividend volatility under present-value restrictions; Campbell and Shiller (1988) develop the price–dividend and return-predictability link. Hansen and Jagannathan (1991) constrain stochastic discount factors using market-return data. Original records: [Shiller working paper/published version](https://www.nber.org/papers/w0456), [Campbell–Shiller (1988)](https://www.nber.org/papers/w2511), [Hansen–Jagannathan (1991)](https://doi.org/10.1086/261749). See [2013 chapter](../chapters/2013.md), [the SDF](stochastic-discount-factor.md), [efficient markets](efficient-markets-hypothesis.md), [excess volatility](excess-volatility.md) and [return predictability](long-horizon-return-predictability.md).

All examples are constructed. The research documents do not claim these particular dividend growth assumptions, and the package checks do not constitute an independent empirical replication or expert judgment.
