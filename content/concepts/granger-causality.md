---
slug: granger-causality
title: "Granger causality: incremental forecast information, not structural causation"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2003]
---

# Granger causality: incremental forecast information, not structural causation

## 1. Definition and lineage

**Granger causality** is a predictive restriction: does the past of series $x$ improve forecasts of $y$ once the chosen information set already contains past $y$ and controls? Clive Granger's 1969 research formalized testable notions of temporal predictive content. The expression “$x$ Granger-causes $y$” is technical shorthand; it must **not** be read as the assertion that externally intervening on $x$ would change $y$. The [2003 Nobel chapter](../chapters/2003.md) links this tradition to cointegration and economic forecasting.

For jointly stationary series and a finite-information approximation, compare

$$
y_t=a+\sum_{\ell=1}^{p}\alpha_\ell y_{t-\ell}+e_t^{(r)}
$$

with

$$
y_t=a+\sum_{\ell=1}^{p}\alpha_\ell y_{t-\ell}+\sum_{\ell=1}^{p}\beta_\ell x_{t-\ell}+e_t^{(u)}.
$$

A standard null is $H_0:\beta_1=\cdots=\beta_p=0$. The restricted regression assumes $x$'s lags offer no additional linear forecasting content beyond the included histories. In a multivariate model, controls and their lags belong in **both** regressions. A violation of the null is informational, not a structural intervention effect. Using future values of $x$ to predict $y$ would be data leakage, not Granger causality.

## 2. Nested-model testing

With $T$ usable observations, unrestricted parameter count $k_u$ and $q=p$ lag exclusions, the familiar homoskedastic OLS statistic is

$$
F=\frac{(RSS_r-RSS_u)/q}{RSS_u/(T-k_u)}.
$$

Under suitable assumptions its reference distribution is $F_{q,T-k_u}$ under the null. Robust Wald tests may be preferable with heteroskedasticity or within-model serial dependence treatments. If the VAR residuals still exhibit serial correlation, the lag specification is inadequate and the simple reference distribution can mislead. Reverse direction must be tested independently: $x$ may predict $y$, $y$ may predict $x$, both may predict each other, or neither may do so.

Cointegrated nonstationary variables require care. Mechanical differencing can discard the error-correction signal, while levels regression without appropriate specification can produce spurious predictability. A VECM may test short-run lag exclusions separately from the long-run adjustment coefficient. Structural breaks, seasonality and common news can create apparent changes in forecast content. The time period and information set are part of the hypothesis.

## 3. Fully synthetic regression example

Suppose $T=100$, one lag of $y$ and $x$, and an unrestricted model with intercept so $k_u=3$. The restricted residual sum of squares is $RSS_r=120$ and unrestricted is $RSS_u=100$. Then

$$
F=\frac{(120-100)/1}{100/(100-3)}=19.4.
$$

This is large relative to standard reference critical values, so under the stated textbook OLS assumptions the lagged $x$ coefficient is statistically informative. It does not tell whether $x$ is a mediator, whether some omitted common driver predicts both variables, or whether the relationship will survive a policy intervention. A large-sample finding can be economically unimportant if the out-of-sample forecasting improvement is tiny relative to measurement error or decision costs.

For an explicit forecast calculation, imagine

$$
y_t=0.6y_{t-1}+0.4x_{t-1}+\epsilon_t.
$$

If $y_{t-1}=2$ and $x_{t-1}=3$, the conditional forecast is $0.6(2)+0.4(3)=2.4$; holding $y_{t-1}$ fixed but omitting a predictable $x$ movement can change the forecast materially. This equation need not imply that setting $x_{t-1}$ by government order would raise $y_t$ by $0.4$ per unit. A common latent predictor can generate the same estimated conditional coefficient, and an intervention could alter the other equations.

## 4. Classic counterexample: common driving news

Let $z_t$ be independent news and suppose $x_t=z_t+v_t$ while $y_{t+1}=z_t+w_{t+1}$, with independent mean-zero noises. Observing $x_t$ helps predict $y_{t+1}$ because it contains information about $z_t$. Yet if the researcher could intervene on the observed $x_t$ while leaving $z_t$ unaffected, $y_{t+1}$ would not change. Thus $x$ Granger-causes $y$ relative to an information set lacking $z$ but does not physically cause it. Including $z_t$ eliminates the extra predictive content in the idealized case.

Another failure arises from contemporaneous aggregation. A daily policy announcement may influence stock prices immediately, while an official macro index is recorded monthly; an apparently lagged effect partly reflects publication schedules. Conversely, anticipation may lead $y_t$ to respond *before* the recorded change in $x_t$.

## 5. Economic practice and reproducibility

Research reports should disclose dates, revision vintages, frequency, detrending and unit-root tests, lag-selection procedure, deterministic terms, residual diagnostics, multiple-testing correction if many relationships are examined, the explicit conditioning information set, and both in-sample and genuine out-of-sample forecast scores. Forecast accuracy should be compared with simple benchmarks, not just a null-test p-value. Data revisions matter when a real-time trader or policymaker could not have seen the final published values.

Predictive direction can vary across eras. For example, policy rates may forecast inflation in one regime because policy responds to future inflation, but lose predictive content after expectations become better anchored. This does not mean the real economic transmission channel has vanished; it may reflect changes in how information is processed and decisions are made.

### Forecast evaluation outside the fitted sample

A hypothesis test may reject exclusion with very large $T$ even when a new variable barely improves practical forecasts. To evaluate decision usefulness, fix an initial training window, estimate both restricted and unrestricted models without access to future observations, and generate rolling one-step or multistep forecasts. Compare mean squared forecast error, mean absolute error or the relevant economic loss. If both models are re-estimated each month, the protocol should reproduce that real-time updating; choosing lag orders using the full sample leaks future information. Report uncertainty in relative forecast performance, accounting for temporal dependence in loss differences.

Suppose the restricted model's out-of-sample squared errors on four dates are $(1,4,1,4)$ and the unrestricted model's are $(1,3,1,3)$. Their mean squared errors are $2.5$ and $2.0$, respectively, a relative reduction $(2.5-2)/2.5=20\%$. These **invented** scores illustrate a practical improvement, not a significant statistical result with only four observations. A statistical test for equal forecast accuracy would require an appropriate design, and nested forecast comparisons demand additional care.

If $x$ Granger-causes $y$ in a financial market, arbitrageurs may trade on the information until the relation weakens. The mechanism need not disappear: the information may be incorporated into current prices more rapidly. Good forecasting and structural economic interpretation are separate research achievements, and their success should be evaluated on different terms.

## 6. Assessment with worked solutions

**Problem A.** Given $T=82$, $q=2$, $k_u=6$, $RSS_r=84$, $RSS_u=76$, calculate the test statistic. **Solution:** $F=((84-76)/2)/(76/(82-6))=4$. Reference inference requires the maintained residual assumptions.

**Problem B.** If $x_t$ is correlated with an omitted $z_t$ that forecasts $y_{t+1}$, should a significant lag coefficient be called an intervention effect? **Solution:** no; the Granger result depends on the conditioning set. Test a richer information set and specify a causal design separately.

**Problem C.** If the variables are $I(1)$ and cointegrated, what additional element may matter for testing information flow? **Solution:** the error-correction term can carry long-run predictive adjustment, and a correctly specified VECM is relevant.

## 7. Source trail and connections

[Granger (1969), *Investigating Causal Relations by Econometric Models and Cross-Spectral Methods*](https://ideas.repec.org/a/ecm/emetrp/v37y1969i3p424-38.html) is the founding publication record. [Stock and Watson (2001)](https://doi.org/10.1257/jep.15.4.101) places multivariate forecasting within modern VAR practice. Related concepts: [structural breaks](structural-break.md), [structural VARs](structural-vars.md), [cointegration](cointegration.md), [causal inference](causal-inference.md), [2003 prize chapter](../chapters/2003.md).

**Status:** forecast-test illustrations are fabricated but checked, not empirical findings. Research articles and models cited here have not been independently replicated.
