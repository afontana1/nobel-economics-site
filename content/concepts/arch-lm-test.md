---
slug: arch-lm-test
title: "ARCH-LM tests: diagnosing dependence in squared residuals"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2013]
---

# ARCH-LM tests: diagnosing dependence in squared residuals

**Definition and purpose.** The ARCH Lagrange-multiplier test asks whether residual squared magnitude is forecastable from its own lags after a conditional-mean equation has been estimated. A rejection suggests conditional variance dynamics or another form of residual-squared dependence. The test does not establish that ARCH is the correct parametric model, that returns are normal, or that volatility causally responds to a particular economic event.

## 1. What exactly is being tested?

Fit a defensible conditional mean, for example $y_t=x_t'\gamma+\epsilon_t$, and retain residuals $\widehat\epsilon_t$. Under a conditional homoskedastic benchmark, $E[\epsilon_t^2\mid\mathcal F_{t-1}]=\sigma^2$, so conditional variance should not be forecastable from lagged squares. Engle's auxiliary regression at lag order $q$ is

$$
\widehat\epsilon_t^2=a_0+\sum_{j=1}^{q}a_j\widehat\epsilon_{t-j}^2+u_t.
$$

With suitable regularity and the classical null, the LM statistic is $LM=T_*R^2$, where $T_*$ is the number of observations *actually used in the auxiliary regression*, not automatically the original raw sample size. Under its conventional asymptotic calibration,

$$
LM=T_*R^2\ \overset{H_0}{\longrightarrow}\ \chi^2_q.
$$

The null restrictions $a_1=\cdots=a_q=0$ jointly express absence of this specific lagged-squared-residual predictability. The relevant degrees of freedom are the number of tested lag coefficients. For estimated mean models, boundary complications, dependent observations, heavy tails, and other features may invalidate simple calibration; a parametric or block bootstrap may be more suitable in special cases. The hypothesis is not that *individual residuals* are uncorrelated, but that their squares fail to predict future squared residuals under this auxiliary design.

## 2. A complete worked LM calculation

Suppose an entirely **hypothetical** return sample leaves $T_*=100$ auxiliary-regression observations. An ARCH(2) regression delivers $R^2=0.085$. Then

$$
LM=100(0.085)=8.5.
$$

The reference 5% critical value for $\chi^2_2$ is approximately $5.991$. Since $8.5>5.991$, reject the homoskedastic no-ARCH null at that nominal level. For comparison, if the same $R^2$ arose from only $T_*=50$ observations, $LM=4.25$ and would not exceed $5.991$. This does not demonstrate that the longer sample must have a stronger effect: the fabricated examples hold $R^2$ fixed only to illustrate how sample size enters the test.

**Second constructed case.** At $q=1$, let $T_*=150$ and $R^2=0.012$. Then $LM=1.8$, below the conventional 5% $\chi^2_1$ cutoff $3.841$. Nonrejection means the particular test has not found sufficient evidence, not that the true conditional variance is constant. A small sample, a long volatility cycle, wrong lag length, or offsetting regimes may produce low power.

## 3. Why a sample residual can fool the test

The data-generating mean matters. If an omitted predictable change in conditional mean is left in $\widehat\epsilon_t$, the squares may be correlated because the *mean* was misspecified. Similarly, seasonal residual patterns or a break in the unconditional variance can mimic an ARCH signature. Engle's original testing motivation assumed a coherent regression residual under the null; this is not a license to feed raw nonstationary price levels into a residual-based ARCH diagnostic.

Lag choice is substantive. Testing $q=1$, $q=5$ and $q=20$ without declaring the choice introduces specification search and multiple testing. Very large $q$ in a small sample wastes degrees of freedom; too small $q$ misses longer dependence. The test also assumes enough moments for its null approximation to be reliable; extremely heavy-tailed financial returns can create distorted rejection rates. Prewhitening or robustifying should be described and justified, not selected to generate a desired result.

## 4. From diagnosis to a proper forecasting exercise

A researcher may first use the residual correlogram and the LM regression to flag conditional variance dependence. Next estimate a candidate [ARCH model](arch-model.md) or [GARCH model](garch-model.md), form standardized residuals $\widehat z_t=\widehat\epsilon_t/\sqrt{\widehat h_t}$, and recheck autocorrelation of their squares. This second diagnostic asks whether the proposed variance model has *absorbed* the predictable second moments. Neither an insignificant residual test nor a high in-sample log likelihood guarantees good future forecasts. Validate an actual rolling forecast and report both the distribution of variance errors and tail exceedances.

If the intended use is inflation uncertainty, compare changes in monetary policy regimes and revisions to the series definition. If the intended use is daily equity returns, adjust for trading holidays and splits, then examine the effect of volatility asymmetry after negative returns. Separate these institutional aspects from the statistical rejection, because an auxiliary regression alone cannot identify their causal influence.

## 5. Exercises with answers

**Exercise A.** An ARCH(4) auxiliary regression has 240 usable observations and $R^2=0.05$. Find $LM$. **Answer:** $240(0.05)=12$. Compare this with the appropriate $\chi^2_4$ reference cutoff rather than a $\chi^2_1$ cutoff; at 5%, $9.488$, so reject under the conventional approximation.

**Exercise B.** You fit GARCH, and the lag-five ARCH-LM test on *standardized* residuals remains highly significant. What does that establish? **Answer:** Residual-squared dependence remains under the chosen test, so the variance model or its distributional assumptions need further examination. It does not identify which alternative model is best.

**Exercise C.** Why can $T_*R^2$ differ from $TR^2$? **Answer:** Lags consume observations; missing values and mean-model estimation may reduce the usable auxiliary sample. The statistic uses the observations on which the auxiliary $R^2$ was fitted.

## Design note: the LM regression is not a universal residual test

In a regression with mean-model residuals, $LM=T_*R^2$ is attractive because it is easy to calculate. But the auxiliary squares are estimated objects, and the asymptotic reference distribution relies on particular null and dependence assumptions. Consider a series with a sharp variance shift halfway through the sample and otherwise independent observations. The squared residuals form long blocks of low and high values; an ARCH-LM regression may produce a strong rejection despite no true short-memory autoregression of conditional variance within either period. That rejection is evidence against a constant-variance model for the pooled sample, not identification of Engle's ARCH law.

**Additional synthetic comparison.** With $T_*=120$ and an ARCH(3) auxiliary $R^2=0.10$, the LM statistic is 12. Using a nominal $\chi^2_3$ 5% critical value of approximately 7.815, the simple test rejects. But if a researcher used lags 1 through 20 and reported only the most significant result, the nominal inference no longer describes the actual testing procedure. State the lag-selection rule and, where appropriate, use a joint specification strategy rather than unreported repeated searching.

For a final check, take a fitted GARCH model and calculate $\widehat z_t^2-1$. The expected conditional value is zero under correct standardized second moments. A plot of this centered series and a residual-squared portmanteau diagnostic may reveal slow variation missed by a low-order ARCH-LM test. A negative finding still does not prove full conditional-distribution correctness: independently calibrated quantiles are an additional target when the downstream use is tail-risk regulation.

## Research provenance and links

The LM idea is developed in [Engle (1982)](https://doi.org/10.2307/1912773); [Engle and Ng (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb05127.x) discuss related diagnostic approaches emphasizing asymmetry. See [volatility clustering](volatility-clustering.md), [conditional variance forecasting](conditional-variance-forecasting.md), and the [Engle–Granger Nobel chapter](../chapters/2003.md). Test statistics here are synthetic and checked arithmetically, not evidence from Engle's original sample. Specialist review is still required for nuisance-parameter and heavy-tail conditions in any particular application.
