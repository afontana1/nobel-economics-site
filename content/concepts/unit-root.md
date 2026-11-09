---
slug: unit-root
title: "Unit roots: stochastic trends, tests and the limits of persistence diagnostics"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011, 2013]
---

# Unit roots: stochastic trends, tests and the limits of persistence diagnostics

**Definition.** A unit root is a property of a dynamic stochastic process whose characteristic autoregressive root equals one, yielding a persistent stochastic trend under common assumptions. It is different from a deterministic time trend and from a stationary but highly persistent autoregression. A unit-root test cannot prove that a variable will forever remain nonstationary or that two trending series share an equilibrium relation.

## 1. Derive the difference between stationary and integrated AR(1)

Write $y_t=\rho y_{t-1}+u_t$, with innovations of mean zero and variance $\sigma_u^2$. If $|\rho|<1$, the stationary solution can be written $y_t=\sum_{j=0}^{\infty}\rho^j u_{t-j}$, and its unconditional variance is $\sigma_u^2/(1-\rho^2)$. A shock $u_t$ contributes $\rho^k u_t$ to the level $k$ periods later; its influence decays as $k$ grows. If $\rho=1$, however, $y_t=y_0+\sum_{s=1}^{t}u_s$, so

$$
\operatorname{Var}(y_t\mid y_0)=t\sigma_u^2\quad\text{for independent innovations.}
$$

The dispersion grows over calendar time and a level innovation is not reversed by the model's autoregressive mechanism. Differencing gives $\Delta y_t=u_t$, a stationary series under the assumed innovation process. This $I(1)$ example contrasts with a trend-stationary process $y_t=a+bt+v_t$, where detrending—not differencing—is the natural operation if $v_t$ is stationary. Real macroeconomic series may have breaks, fractional persistence, nonlinearities or near-unit roots rather than exactly either textbook category.

## 2. Dickey–Fuller regression and unusual inference

Subtract $y_{t-1}$ from the AR(1) equation to obtain $\Delta y_t=(\rho-1)y_{t-1}+u_t=\gamma y_{t-1}+u_t$. The null $H_0:\gamma=0$ is a unit root; the one-sided alternative $\gamma<0$ implies mean reversion within the simple stable model. An augmented regression can include lagged differences:

$$
\Delta y_t=a+bt+\gamma y_{t-1}+\sum_{j=1}^p\delta_j\Delta y_{t-j}+u_t.
$$

The relevant deterministic terms depend on the hypothesized process. Under the null, the usual $t$ statistic on $\gamma$ does not have its conventional Student distribution; Dickey–Fuller theory supplies nonstandard critical values, which differ across intercept/trend specifications. Lag choice addresses remaining residual dependence but can affect size and power. Rejection of the unit-root null is evidence against that null within the chosen specification, not definitive proof of stationary behavior across all regimes.

## 3. Fully solved data-generating examples

**Synthetic example one.** With $\rho=0.8$, $y_0=10$, and no subsequent innovations, expected levels are 8, 6.4, and 5.12. The influence of the initial value shrinks by $0.8^k$. With $\rho=1$, conditional expected levels remain 10 in the no-shock path; a one-time shock of 2 moves the unit-root process's level up by 2 at all subsequent dates unless another shock offsets it.

**Example two: variance.** For $\sigma_u^2=4$, a random walk's conditional level variance after 10 independent innovations is $10(4)=40$. A stationary AR(1) with $\rho=0.8$ has long-run variance $4/(1-0.64)=11.111\ldots$. That is a comparison of different conditional versus long-run variance concepts: the random walk's variance depends on forecast horizon, whereas the stationary process has a finite invariant distribution. Neither is a forecast of the *sign* of the next innovation.

## 4. Why unit-root pretesting can fail

Low power against highly persistent alternatives is a central limitation. A sample may not reliably discriminate $\rho=0.99$ from $\rho=1$, though the long-horizon interpretations differ sharply. Unmodeled structural breaks in intercept or slope can make a trend-stationary process look unit-root-like. Conversely, an explosive or fractionally integrated process may be rejected by a test designed for a stationary one-sided alternative yet not be ordinary $I(0)$. Residual autocorrelation, nonlinear trend behavior and data transformations must be checked explicitly.

It can be helpful to compare a test with unit-root null against one with stationarity null, such as the KPSS approach. This does not create a magic classification: both tests can have finite-sample size/power weaknesses and depend on long-run variance estimation, deterministic terms and break behavior. A conflict between tests should trigger investigation, not selection of whichever outcome supports the desired model.

## 5. The relation to cointegration and forecasting

One should examine integration orders before applying a conventional cointegration model. If $x$ and $y$ are each $I(1)$, a stationary difference $y-\theta x$ can define cointegration and motivate a [vector error-correction model](error-correction-model.md). If one is already stationary and the other $I(1)$, standard two-variable $I(1)$ cointegration theory does not apply unchanged. Differencing every macroeconomic series mechanically can destroy relevant long-run information. At the same time, level regressions between independent random walks can produce misleading significance, as the [spurious regression](spurious-regression.md) entry shows.

Whether to forecast in levels or differences depends on the economic target, the possible long-run relation, and the validated forecast horizon. For example, policy analysis may require level responses to a permanent shock; erasing level information by differencing can conceal the economic mechanism. But falsely treating a random walk as stationary can imply mean reversion that the data do not justify.

## 6. Empirical protocol and open questions

Document the vintage, seasonality, rebasing, log transformations, sample frequency and possible breaks. Plot levels and differences, then choose deterministic terms and lag length based on economic and diagnostic reasoning. Report uncertainty across sensible specifications, not only the most favorable p-value. If testing multiple related series and searching many relationships, adjust the interpretation to account for selection. Later revisions of national accounts can change a previously reported classification.

A unit root can be a useful reduced-form approximation without being an exact, permanent property of the economy. Competing models with regime changes, near-unit roots and time-varying parameters may forecast as well or better. Separate tests of a statistical persistence hypothesis from structural claims about technology, monetary policy or permanent income.

## 7. Solved exercises

**A.** If $y_t=y_{t-1}+u_t$ with $\operatorname{Var}(u)=9$, compute the 5-period conditional variance. **Solution:** $5(9)=45$ for independent innovations.

**B.** For $y_t=0.75y_{t-1}+u_t$ and $\sigma_u^2=1$, calculate the unconditional variance. **Solution:** $1/(1-0.75^2)=16/7\approx2.2857$.

**C.** Can a statistically nonsignificant Dickey–Fuller test prove a unit root? **Solution:** No. Failure to reject a null is not proof it is true, especially against near-integrated alternatives with limited samples and possible breaks.

## A third calculation: why near-unit roots are difficult to classify

Take two synthetic AR(1) models with innovation variance 1, one with $\rho=0.95$ and another with $\rho=0.995$. Both are technically stationary if their innovations satisfy the usual assumptions, yet their half-lives are different: $\log(0.5)/\log(0.95)\approx13.51$ periods versus $\log(0.5)/\log(0.995)\approx138.28$ periods. With only 60 monthly observations, a researcher may have little power to reject a literal unit root against the latter stationary alternative. Economic consequences of a temporary shock can therefore be highly persistent even when the mathematical process is eventually mean reverting.

The choice of deterministic terms is equally consequential. Regressing a trend-stationary process on lagged levels without accounting for a deterministic trend can falsely attribute a deterministic movement to a stochastic trend. Conversely, using too many time trends and lag terms can reduce the test's ability to reject the null. Report whether the model assumes no constant, drift, a deterministic trend, or a possible break; these are substantive hypotheses about the process, not cosmetic regression options.

A sound follow-up exercise is to evaluate the forecast errors from the stationary and integrated alternatives out of sample at relevant horizons. Neither one coefficient estimate nor one hypothesis-test p-value determines the best policy forecast. Unit-root diagnosis is part of a coherent dynamic specification, not a terminal certification of a variable's permanent economic nature.

## Research history and links

[Dickey and Fuller (1979)](https://doi.org/10.1080/01621459.1979.10482531) develop nonstandard unit-root regression distributions; [Kwiatkowski et al. (1992)](https://doi.org/10.1016/0304-4076(92)90104-Y) offer a stationarity-null complement. See [cointegration](cointegration.md), [spurious regressions](spurious-regression.md), [structural breaks](structural-break.md), and the [2003 chapter](../chapters/2003.md). The paths and variances are illustrative constructions, not analyses of the original papers' data.
