---
slug: structural-break
title: "Structural breaks: when an economic relationship changes across regimes"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [1995, 2003, 2011]
---

# Structural breaks: when an economic relationship changes across regimes

## 1. Definition and why economists care

A **structural break** is a change over time in parameters or the data-generating mechanism of an econometric relationship. Breaks may be sudden (a currency peg ends, an accounting standard changes) or gradual (inflation expectations become more anchored), and they may affect intercepts, slopes, residual variances or dynamics. A break in a reduced-form regression does not necessarily imply the underlying household preference parameters changed; conversely, stable observed coefficients do not prove all structures stayed fixed. For macro policy evaluation the [Lucas critique](lucas-critique.md) makes this distinction central. Bai and Perron (1998) developed influential methods for detecting and estimating multiple breaks in linear regression models.

The simplest two-regime regression is

$$
y_t=\begin{cases}a_1+b_1x_t+u_t,&t\le \tau,\\a_2+b_2x_t+u_t,&t>\tau,\end{cases}
$$

where break date $\tau$ may be prespecified from institutional evidence or unknown and selected by a search. The null of parameter constancy is $H_0:(a_1,b_1)=(a_2,b_2)$. If the break date is chosen **because it maximizes a sample test statistic**, treating it afterward as a prespecified date understates the search uncertainty. Ordinary $F$ critical values do not apply to an unknown-break supremum test without adjustments.

## 2. Known-date least-squares test

For a known break date, estimate a pooled regression with $k$ coefficients and two subsample regressions of the same form. Denote pooled residual sum of squares $SSR_P$ and segment residual sums $SSR_1,SSR_2$. Under familiar homoskedastic independent-error assumptions,

$$
F=\frac{[SSR_P-(SSR_1+SSR_2)]/k}{(SSR_1+SSR_2)/(T-2k)}.
$$

This is a classical Chow-type test. The null's asymptotic or exact distribution changes if errors have serial correlation, if regressors are endogenous, if residual variance changes, or if one segment has too few observations to estimate coefficients reliably. A variance break alone can cause rejection of simplistic coefficient tests, so robust test design matters. Estimating an unknown break searches $\tau$ within a trimmed region; trimming avoids degenerate tiny segments.

## 3. Worked test example

Suppose $T=100$, each regime estimates an intercept and slope ($k=2$), the pooled regression has $SSR_P=140$, and split regressions have $SSR_1+SSR_2=100$. The known-date statistic is

$$
F=\frac{(140-100)/2}{100/(100-4)}=\frac{20}{100/96}=19.2.
$$

It is large under standard textbook reference assumptions, offering evidence that fitting two coefficient vectors improves the in-sample relation. It does not identify **why** the change occurred. If the date was selected to maximize the split improvement, the known-date reference distribution is inappropriate. A contemporaneous technology change and a policy rule change can create observationally similar shifts. Examining policy records, alternative outcomes and time-varying variances is part of interpretation.

Consider a second illustrative regression of inflation on lagged inflation. If the estimated persistence coefficient falls from $0.90$ to $0.40$ after a credible policy shift, the same one-point surprise has an infinite autoregressive cumulative response of $1/(1-.9)=10$ pre-break and $1/(1-.4)=1.667$ post-break. These are stylized impulse sums, not empirically measured inflation persistence. A break changes model propagation, so extrapolating old impulse responses into the new regime can be severely misleading.

## 4. Multiple unknown breaks

With candidate partitions $0=\tau_0<\tau_1<\cdots<\tau_m<\tau_{m+1}=T$, a multiple-break method minimizes

$$
SSR(\tau_1,\ldots,\tau_m)=\sum_{j=0}^m\sum_{t=\tau_j+1}^{\tau_{j+1}}(y_t-x_t'\widehat\beta_j)^2
$$

subject to minimum segment lengths. Selecting $m$ and testing additional breaks involves critical values or penalties that account for unknown dates. Bai–Perron methods address multiple changes and can accommodate partial structural change and certain temporal dependence; **the textbook RSS minimization alone is not their complete inference procedure**. Alternatives include state-space time-varying-parameter models, smooth transitions, Markov switching, and Bayesian change-point methods, each with different assumptions and tradeoffs.

A time-varying intercept caused by a redefinition of a price index should not be interpreted as a change in monetary-policy transmission. Structural breaks in variance can alter confidence bands without altering conditional means. Near-unit-root processes can mimic persistent mean shifts; breaks can also make a stationary series look unit-root-like. Neither unit-root tests nor a break detector is decisive without sufficient power and economic context.

## 5. Forecasting and policy use

Forecasters should examine rolling and recursive residuals, live-data forecast errors, parameter stability and change in volatility. A model fit over a long stable period may fail abruptly at the onset of a new monetary framework. A short recent sample may better reflect the current regime but carry high estimation variance. Model averaging and robust scenario analysis can provide more defensible forecasts than selecting whichever break date yields the most attractive narrative.

In causal analysis, a visible break at the date of an intervention is not proof that the intervention caused it. Other shocks may coincide; anticipatory behavior may generate a pre-break trend; reporting systems may change. A credible reform evaluation requires a counterfactual or exogenous identifying variation in addition to time-series diagnostics. In overlapping crises, break dates may be weakly localized, so confidence sets for dates and model selection should be disclosed.

### Breaks are not automatically exogenous

A break can be caused by a policy change, a measurement revision, a major shock or an endogenous change in private behavior. Detecting it is a statistical first step; assigning a historical cause requires extra design. A central bank may reform its rule because inflation became persistently high, making reform timing endogenous. Comparing before-and-after inflation levels may then confound mean reversion and the effect of reform. Economic research can supplement break tests with narrative institutional timing, instrumental variation, control groups, synthetic comparisons or structural counterfactual modeling, each demanding separate assumptions.

There is also an **unknown-number problem**. Fitting many break dates always lowers in-sample SSR unless complexity is penalized. A method that selects every small fluctuation as a new regime overfits and loses forecasting value. Bai–Perron procedures use explicit trimming, sequential hypotheses and appropriate critical values to manage this problem. A change in the error distribution is not interchangeable with a change in the conditional slope, so an analyst should distinguish break tests for mean dynamics from tests for volatility.

One should preserve source revisions when repeating a historical break analysis. A real-time series released in 2000 and its currently revised counterpart can locate different change points. Unless the project explicitly documents the data vintage, an apparent failure to reproduce a break date may be a definition mismatch rather than a substantive contradiction.

## 6. Exercises with solutions

**A.** With $T=80$, $k=2$, $SSR_P=120$, and $SSR_1+SSR_2=100$, compute the known-date statistic. **Solution:** $F=(20/2)/(100/(80-4))=7.6$ under textbook assumptions.

**B.** A researcher chooses the date with the largest Chow statistic among 30 dates and reports the conventional $F$ p-value. What's wrong? **Solution:** the date was searched, so selection changes the null distribution; use an unknown-break procedure with appropriate critical values.

**C.** A model's error variance triples, but conditional slopes are unchanged. Must a test of slope constancy reject? **Solution:** not necessarily; a variance break is a different alternative, though inappropriate standard errors can distort conventional tests.

## 7. References and cross-links

[Bai and Perron (1998), *Estimating and Testing Linear Models with Multiple Structural Changes*](https://www.columbia.edu/~jb3064/papers/1998_Estimating_and_testing_linear_models_with_multiple_structural_changes.pdf) supplies the primary multiple-break research record. The [MIT working-paper repository](https://dspace.mit.edu/entities/publication/0f4315df-2f8a-47d0-80dd-c5947d1cdba0) supplies the earlier 1995 version; do not confuse its date with the 1998 journal publication. See [2003 Nobel chapter](../chapters/2003.md), [policy regimes](policy-regime.md), [VARs](structural-vars.md), [Lucas critique](lucas-critique.md), [policy invariance](policy-invariance.md), and [Granger causality](granger-causality.md).

**Provenance:** numeric tests and persistence sums are synthetic and checked; no historical change points have been inferred for an actual economy. Paper-level proof replication and expert review remain outstanding.
