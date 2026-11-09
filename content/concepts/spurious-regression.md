---
slug: spurious-regression
title: "Spurious regression: why independent stochastic trends can look related"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011, 2013]
---

# Spurious regression: why independent stochastic trends can look related

**Definition.** A spurious regression is a statistically impressive-looking regression that arises from incompatible nonstationary time-series properties rather than a stable economic relationship. If independent integrated series are regressed in levels, ordinary least-squares coefficients, $R^2$ values and conventional $t$ tests can mislead. Spuriousness is not determined by a large $R^2$ alone, and a legitimate cointegrating relation between nonstationary variables is a crucial exception.

## 1. The stochastic-trend construction

Let $x_t=x_{t-1}+u_t$ and $y_t=y_{t-1}+v_t$, where $u_t$ and $v_t$ are independent zero-mean innovations with positive variance. Both levels are random walks. A researcher nonetheless fits $y_t=a+bx_t+e_t$ by OLS. The regressor variation and dependent-variable variation accumulate over time, violating standard stationarity conditions used to justify conventional regression asymptotics. Even though the increments are independent, the level paths can wander in apparently similar directions for an extended sample. Their estimated slope need not tend to the true structural zero in the usual stationary-regression sense, and the associated conventional $t$ ratio need not have the expected standard normal reference behavior.

In a familiar weak-convergence argument, scaled random walks converge to Brownian-motion functionals. The level-regression coefficients then involve ratios of integrals of those Brownian paths, rather than ratios of ordinary stationary covariance expectations. Conventional errors that shrink as if each observation were independent are therefore misleading. Phillips's asymptotic analysis formalizes the issue; a few simple numerical points alone cannot establish the full distribution theory.

## 2. A controlled numerical counterexample

Take two invented growth-innovation sequences $u=[1,1,-1,1]$ and $v=[1,-1,1,1]$. They generate random-walk paths from zero: $x=[1,2,1,2]$ and $y=[1,0,1,2]$. Here the paths do not display a compelling positive regression relation: the example illustrates that independent or unrelated innovation paths need not *always* generate a spurious fit. In another draw of the same independent-random-walk model, coincidental trends can produce large slope estimates. One must distinguish a process-level tendency for false inference from a deterministic guarantee that every finite sample looks significant.

A second **synthetic** caution uses two measured indicators that both accumulate an unrelated positive drift, $x_t=t+U_t$ and $y_t=2t+V_t$ with independent mean-zero stationary disturbances. Regressing $y$ on $x$ without modeling the deterministic trends can yield a slope near two, not because one causes the other but because both contain the calendar trend. This illustrates a related *deterministic* omitted-trend problem; it is conceptually different from Phillips's independent random-walk construction. Detrending may address the former, whereas differencing or cointegration analysis can be relevant to integrated processes.

## 3. Why the residual distinguishes a real long-run relationship

If $x_t$ is $I(1)$ and $y_t=2x_t+w_t$ where $w_t$ is stationary, then $y_t-2x_t=w_t$ is stationary. That relationship is cointegration, not the independent-random-walk null. A regression in levels can consistently estimate a long-run ratio under suitable regularity, but its conventional standard errors may still need specialized treatment. The decisive question is not simply whether both levels trend; it is whether the proposed equilibrium residual is stationary under an appropriate testing procedure.

$$
\text{Cointegration:}\quad x_t,y_t\sim I(1),\qquad y_t-\theta x_t\sim I(0).
$$

An Engle–Granger residual test uses critical values specific to residuals from an estimated relation. Simply running a standard Dickey–Fuller command and using its ordinary univariate critical values can invalidate the inference. A joint system may contain multiple equilibrium relations; see [cointegration rank](cointegration-rank.md).

## 4. Diagnostic patterns and practical workflow

An unexpectedly high level-regression $R^2$, highly significant conventional $t$ ratio, and extremely persistent residuals can raise suspicion. A very low Durbin–Watson statistic relative to the fitted regression is one classical warning, but none of these is a definitive mechanical test. Plot each level and difference; inspect stochastic trends, deterministic components, breaks and seasonality; test integration orders with appropriate caveats; and compare proposed equilibrium residuals under correct null distributions. If no cointegration is supported, investigate a model of changes, another transformation or a different economic specification.

Forecasting and causal interpretation are separate tests. Even correctly modeled cointegration can be a predictive constraint without implying an intervention pathway. An apparent time-series regression that tracks both series' evolution can fail immediately when one variable's trend breaks. A credible causal design needs timing, exclusion, institutional variation or other identifying assumptions beyond a high-fitting levels relationship.

## 5. A mathematically clear change-regression demonstration

For the independent random-walk construction above, first differencing gives $\Delta x_t=u_t$ and $\Delta y_t=v_t$. The cross-covariance satisfies $E[u_tv_t]=0$ under independence. An OLS regression of $\Delta y$ on $\Delta x$ therefore targets a zero linear predictor under the stated assumptions and appropriate inference. Differencing removes both random-walk trends, though it also removes potential long-run level information if a real cointegration relation exists. This trade-off motivates testing, not automatic differencing.

If the original levels are trend stationary rather than difference stationary, first differencing can introduce unnecessary moving-average structure. A structural break may masquerade as nonstationarity. Stochastic trends are a modeling hypothesis, not a property that can be read from a single plot without uncertainty. Good research reports specifications that behave differently and explains how interpretations change.

## 6. Exercises and solutions

**A.** Two independent random walks have a level regression $R^2=0.95$. Does this prove an equilibrium relation? **Solution:** No. The series may share coincidental sample trends; examine integration, residual stationarity and economic justification.

**B.** If $y_t=4x_t+w_t$ where $w_t$ is stationary, provide a cointegrating vector. **Solution:** $(1,-4)'$ in variable order $(y,x)$, because $y_t-4x_t=w_t$.

**C.** What is the difference between $x_t=t+U_t$ and $x_t=x_{t-1}+u_t$? **Solution:** The former has a deterministic trend and stationary error under the stated assumptions; the latter has an accumulated stochastic trend. Their natural detrending transformations and inferential theory differ.

## Further example: apparent fit can disappear under a different window

Imagine two independently determined macroeconomic indicators that each increase with calendar time, but one experiences a shift in its trend in year ten. A pooled level regression may give a visually persuasive line for the first decade and forecast the second decade badly. The forecast failure reflects the omitted trend structure rather than a structural relationship suddenly becoming unstable. With stochastic trends the formal failure is deeper: conventional t statistics can diverge rather than approaching an ordinary stationary-regression reference distribution.

A diagnostic should distinguish three alternatives before drawing conclusions. First, both variables may be trend stationary around deterministic paths, in which case time detrending can be relevant. Second, each may contain independent stochastic trends, with no stationary relation in levels. Third, both may contain a shared stochastic trend, in which case a correctly specified cointegrating residual may be stationary. These cases can look similar in a short historical chart but imply different estimation, forecasting and policy interpretations.

**Additional classroom calculation.** If $y=3x+w$ and $w$ is a stationary AR(1) with coefficient $0.5$ and innovation variance $1$, the relation $y-3x=w$ has long-run variance $1/(1-0.25)=4/3$. Meanwhile the level of $x$ may be a random walk whose variance grows without bound over the horizon. This is the cointegration exception in an explicit variance calculation; it does not license ordinary OLS t inference without adjustment for integrated regressors and how the relation was estimated.

## Provenance and connections

[Phillips (1986)](https://doi.org/10.1016/0304-4076(86)90001-1) explains the statistical failure of conventional regression theory for independent stochastic trends; [Engle and Granger (1987)](https://doi.org/10.2307/1913236) identify the cointegration exception. See [unit roots](unit-root.md), [cointegration](cointegration.md), [error correction](error-correction-model.md), and the [2003 prize chapter](../chapters/2003.md). All examples are constructed demonstrations. The asymptotic theory and real-data diagnostic performance need specialist and replication review.
