---
slug: factor-pricing
title: "Factor pricing: systematic risk, test assets and the price of exposure"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [2013]
---

# Factor pricing: systematic risk, test assets and the price of exposure

**Definition.** A factor-pricing model relates an asset's expected return to its exposure to a small number of common economic or statistical sources of return variation. It asks a different question from a regression that merely summarizes correlations: does the factor *price* cross-sectional differences in expected returns? Commonly cited factors include aggregate equity-market returns, firm size and book-to-market portfolios, and macroeconomic shocks. The factor list, risk-premium interpretation and identification assumptions must be stated; a factor's existence as an empirical covariance pattern does not prove that it is a priced source of risk.

## 1. Derive a basic linear factor representation

A time-series return-generating process for asset $i$ may be written

$$
R_{i,t+1}-R_{f,t}=\alpha_i+\beta_i^\top f_{t+1}+\varepsilon_{i,t+1},
$$

where $f$ is a vector of *traded excess-return factors* in the simplest implementation, $\beta_i$ is a vector of loadings, and the residual is chosen orthogonal to factors in a population projection. A cross-sectional expected-return restriction is often expressed

$$
E[R_i]-R_f=\beta_i^\top\lambda,
$$

where $\lambda$ is the vector of factor risk prices. This is not a tautology: the time-series coefficients alone do not guarantee that expected returns line up with a common $\lambda$. When factors are themselves correctly normalized traded excess returns and the model prices each factor portfolio exactly, the corresponding factor-price restriction typically ties $\lambda$ to the factor expected excess returns. For nontraded macroeconomic shocks, estimating risk prices requires additional identification and normalization.

From the stochastic-discount-factor side, consider a linear kernel $m=a-b^\top f$ that prices each gross return. The restrictions $E[m R_i]=1$ translate into equations involving factor covariances and mean returns. Depending on how $f$ is centered and scaled, the implied coefficients and risk prices change numerically, even though the underlying pricing content need not. A legitimate paper must define the normalization.

## 2. Distinguish CAPM, arbitrage pricing and empirical factors

The classical CAPM uses a *single* market factor, with market beta and the market expected premium; its derivation rests on a mean–variance-efficient aggregate market portfolio. Ross's arbitrage-pricing theory analyzes how diversified returns in a broad economy can be constrained by an approximate factor structure and the absence of asymptotic arbitrage, under its own assumptions. Fama and French's 1993 model uses observable traded portfolios to characterize common variation in stocks and bonds and to study the cross section of average returns. These research programs are related but not logically identical. Fama–French's “size” and “value” spreads are constructed portfolio returns, not primitive shocks directly observed in the production function of an economy.

A researcher must never infer a causal economic mechanism solely from a statistically strong factor loading. A value factor might reflect distress risk, investment policy, investor behavior, liquidity, or a mixture. Covariance decomposition and pricing tests are not natural experiments. The evidence that a factor predicts mean returns can change with sample period, weighting scheme and whether the factor survives comparisons with previously published models.

## 3. Worked factor-pricing calculations

**Synthetic two-factor expected return.** Suppose a model specifies risk-free rate $r_f=2\%$, expected traded market excess return $\lambda_M=6\%$, and expected value-factor excess return $\lambda_V=4\%$. An asset has factor exposures $\beta_M=1.1$ and $\beta_V=0.5$. The modeled expected simple return is

$$
E[R_i]=2\%+1.1(6\%)+0.5(4\%)=10.6\%.
$$

The decomposition is risk-free 2%, market component 6.6%, and value-factor component 2%. If the sample mean is 12%, its sample *pricing error* relative to this model is 1.4 percentage points. It is not automatically the riskless expected profit obtainable from buying the asset, because the return is uncertain and model parameters are estimates.

**Single-factor comparison.** A CAPM benchmark using only the market loading would forecast 8.6%. Relative to that restricted benchmark, the same 12% sample mean exceeds the prediction by 3.4 points. A claim that the security's “alpha has fallen from 3.4% to 1.4%” is an *in-sample model comparison*, not evidence that the value factor is independently identified as a causal state variable or that either alpha is out-of-sample repeatable.

**Factor-mimicking portfolios.** Suppose two test portfolios differ only in their exposure to a traded factor by $\Delta\beta_V=1$, under the maintained model and equal market beta. Then their model-implied expected return difference is $\lambda_V=4$ percentage points. If that separation fails in new data, possible explanations include unstable loadings, factor pricing errors, or incorrect model specification. It does not mechanically validate a competing theory.

## 4. Estimation: time series and cross sections

A standard empirical workflow estimates betas from time-series regressions, then relates average test-asset returns to these betas in a cross-sectional regression, sometimes repeating the second stage over time in the Fama–MacBeth tradition. Beta estimation error matters: when first-stage estimates are noisy, naive second-stage standard errors and slopes can be misleading. Joint generalized method of moments or other correction strategies can evaluate parameter uncertainty coherently. Correlated test-asset returns and factor estimation error complicate inference further.

Choice of test assets matters. If the portfolios were formed precisely to maximize separation on the proposed factor, excellent in-sample fitting may be partly mechanical. Many factors are overlapping transformations of the same underlying stock-return panel. Multiple testing across hundreds of characteristic sorts creates publication-selection problems. A sensible empirical protocol pre-registers major contrasts where possible, uses holdout periods and different markets, and asks whether pricing gains survive trading costs and realistic implementations.

**Spanning warning.** A new factor can explain an existing set of portfolios because it is approximately a linear combination of older factors. To establish incremental pricing content, test whether it adds independent payoffs and cross-sectional information, not simply whether its stand-alone t-statistic is large. A factor with high historical average excess return is not necessarily an independent opportunity set: its exposure to recessions, crashes and funding conditions must be studied.

## 5. Factor pricing is not perfect hedging

Even if an expected-return factor model is accurate on average, the residual $\varepsilon_i$ can have substantial unpredictable variance. The factor exposure may itself shift in a crisis. A portfolio with zero estimated market beta can retain value, duration, liquidity or tail risk. Incomplete factor coverage is particularly relevant to credit derivatives and options, whose returns are nonlinear functions of states. A linear factor fit to realized monthly returns can hide rare-state exposure and time-varying option deltas.

Similarly, discount factors and physical factor risk prices should not be confused. The stochastic discount factor gives state-dependent prices for payoffs; the empirical factor model compresses part of this variation into a small number of observables under assumptions. Risk prices are not invariant to arbitrary rescaling of nontraded factors. Economic interpretation requires an explicit mapping between shocks, consumption or marginal utility and observed return variation.

## 6. Exercises and solutions

**Exercise 1.** A factor model has $r_f=3\%$, market premium 5%, value premium 2%, and asset loadings $\beta_M=0.8$, $\beta_V=-0.5$. Calculate its expected return. **Solution:** $3+0.8(5)-0.5(2)=6\%$.

**Exercise 2.** A stock's sample mean return is 9%, while its model-implied expected return is 7%. Is the 2-point gap an arbitrage? **Solution:** No. It is a sample discrepancy whose interpretation requires the return distribution, estimate uncertainty, costs and ability to hedge exposure. It may also disappear out of sample.

**Exercise 3.** Why can rescaling a nontraded factor by ten change its loading and risk price? **Solution:** A unit of the factor is arbitrary. Multiplying observed factor data by ten divides its regression beta by ten, while the appropriately corresponding risk price scales up by ten; their product can remain the same. Report factor normalization.

## Primary sources and links

- Ross (1976), [*The Arbitrage Theory of Capital Asset Pricing*](https://doi.org/10.1016/0022-0531(76)90046-6): arbitrage-based factor restrictions.
- Fama and French (1993), [*Common Risk Factors in the Returns on Stocks and Bonds*](https://doi.org/10.1016/0304-405X(93)90023-5): influential traded-factor evidence.
- Fama and MacBeth (1973), [*Risk, Return, and Equilibrium: Empirical Tests*](https://doi.org/10.1086/260061): cross-sectional testing design.
- Hansen (1982), [*Large Sample Properties of Generalized Method of Moments Estimators*](https://doi.org/10.2307/1912775): moment-based inference, separate from the financial economic hypothesis.

See [CAPM](capital-asset-pricing-model.md), [stochastic discount factors](stochastic-discount-factor.md), [joint-hypothesis problem](joint-hypothesis-problem.md), [structural credit risk](structural-credit-risk.md) and the [2013 Nobel chapter](../chapters/2013.md). All factor premiums and loadings in the exercises are **hypothetical**, not estimated from historical returns.
