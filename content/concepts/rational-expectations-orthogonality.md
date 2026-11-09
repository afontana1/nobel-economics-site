---
slug: rational-expectations-orthogonality
title: "Forecast-error orthogonality and information sets"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [1995, 2011]
---

# Forecast-error orthogonality and information sets

## 1. The moment restriction

A forecast is conditionally unbiased if its error has zero expected value given the modeled information set. **Orthogonality** is the testable consequence: errors are uncorrelated with all suitably integrable instruments known at the forecast date. The result belongs to conditional-expectation mathematics; economic interpretation requires specifying which variables the forecaster could actually observe. No amount of sophisticated regression can rescue an incorrectly dated instrument.

Let $Y_{t+1}$ be integrable and $\mathcal F_t$ a sigma-algebra representing information before $Y_{t+1}$ is observed. Put $m_t=E(Y_{t+1}\mid\mathcal F_t)$ and $e_{t+1}=Y_{t+1}-m_t$. Then

$$
E(e_{t+1}\mid\mathcal F_t)=0,\qquad E(e_{t+1}Z_t)=0
$$

for any square-integrable $\mathcal F_t$-measurable instrument $Z_t$. For the second equality, apply iterated expectations: $E[eZ]=E[Z E(e\mid\mathcal F_t)]=0$. A zero *unconditional mean* error alone is weaker: it allows error patterns predictable by dated information.

## 2. The geometry of least-squares forecasts

Conditional expectation is an orthogonal projection in the Hilbert space of square-integrable random variables. If one only searches forecasts linear in $Z_t=(1,z_{1t},\dots,z_{kt})'$, minimizing $E[(Y_{t+1}-b'Z_t)^2]$ gives the normal equations

$$
E[Z_t(Y_{t+1}-b'Z_t)]=0,
\qquad b=(E[ZZ'])^{-1}E[ZY]
$$

when $E[ZZ']$ is nonsingular. This is **linear projection orthogonality**, not necessarily full rational expectations. The conditional mean need not be linear, and orthogonality to the finite chosen instrument list does not imply orthogonality to every nonlinear function of the same information.

For example, let $z$ take values $-1,0,1$ with equal probabilities and let $Y=z^2$. The best linear forecast using $(1,z)$ is $2/3$, because $E z=0$ and $E[zY]=0$. Its errors are orthogonal to $1$ and $z$, but perfectly predictable using $z^2$. The true conditional forecast given $z$ is $z^2$, with zero error. Thus passing a simple linear efficiency test cannot verify the full hypothesis.

## 3. Regression testing and overidentification

Suppose a sequence of forecast errors $\hat e_{t+1}$ is observed. A common diagnostic estimates

$$
\hat e_{t+1}=a+bz_t+v_{t+1}.
$$

The null $a=b=0$ tests mean unbiasedness and lack of linear predictability by the specified $z_t$. With multiple instruments $Z_t$, generalized method of moments (GMM) uses sample moments $g_T(\theta)=T^{-1}\sum_t Z_t e_{t+1}(\theta)$ and a weight matrix $W_T$ to minimize $Tg_T'W_Tg_T$. A model with more instruments than estimated parameters has overidentifying restrictions; rejecting them is a joint test of the forecasts, instruments, and maintained process, not direct proof of a single behavioral error.

Many observations are serially correlated or heteroskedastic, so the covariance of sample moments typically requires an appropriate long-run variance estimate. Weak variation in instruments, changes in forecast procedures, sample selection, and using revisions instead of real-time data can distort inference. If estimated parameters generate forecast errors, standard errors must reflect the estimation step; treating generated errors as raw observed shocks may understate uncertainty.

## 4. Two numerical demonstrations

**Predictable error.** Let $z_t$ have mean zero, variance 9, and $e_{t+1}=0.2z_t+u_{t+1}$, where $u$ is orthogonal to $z$. Then $\operatorname{Cov}(e,z)=.2(9)=1.8$; the population slope in an error-on-signal regression is $1.8/9=0.2$. The forecast violates conditional efficiency if $z$ was in the information set. However, if $z$ is a final vintage not observed by forecasters, the same sample covariance does not establish the violation.

**Finite instrument test.** Let $z$ be equiprobable $-1,0,1$, $Y=z^2$, and forecast $f=2/3$. The errors are $1/3,-2/3,1/3$. Their mean is zero, and $E[ez]=(-1/3+0+1/3)/3=0$, but $E[ez^2]=(1/3+0+1/3)/3=2/9$. A model tested only on $(1,z)$ passes; adding $z^2$ detects misspecification. No population inference is warranted from this tiny invented example.

## 5. Forecast rationality versus economic rationality

An investor choosing a portfolio may report a central scenario, a median, a tail-risk measure, or a risk-adjusted expectation, depending on objective and payoff. If the survey asks for a most likely interval rather than a mean, treating its answer as $E_tY$ is a category error. An analyst must translate the decision problem into the relevant statistical target before testing orthogonality. Heterogeneous beliefs pose a second issue: the average of rational individual forecasts need not be rational with respect to the researcher's aggregate information set if agents hold different information.

Repeated errors also need careful interpretation. Suppose a rare policy action has probability .05 and causes a large inflation surprise. A run of nine quiet years followed by a large surprise may be consistent with the stipulated probability law. Ex post accuracy is not a necessary condition for ex ante optimal forecasting. Conversely, a calm error series can conceal systematic conditional bias in variables whose values happened not to vary much during the observed sample.

## 6. Testing design and failure modes

A credible research design timestamps forecasts, data releases, policy announcements and revisions. It predeclares whether the information set consists of lagged public macro data, market-implied probabilities, internal surveys or private signals. Forecast horizons must match outcome horizons; overlapping multi-year forecasts produce mechanically dependent errors. Instruments should be predetermined, not selected only because they correlate with realized errors in one sample.

Structural breaks are particularly dangerous. In a changing inflation regime, a forecaster may learn a new mean gradually. Orthogonality against an ex post common full-sample parameter estimate is not a fair test of what was feasible at the time. Equilibrium expectations, Bayesian learning with unknown parameters and bounded-information forecasts are empirically different objects. Compare models on real-time out-of-sample tests and report economic effect sizes as well as statistical significance.

## 7. Exercises with solutions

**A. Projection.** If $\operatorname{Var}(z)=4$ and $\operatorname{Cov}(Y,z)=6$, what is the population least-squares slope? **Solution:** $b=6/4=1.5$; this does not establish that the full conditional expectation is linear.

**B. Conditional bias.** A forecast error equals $e=z-1$ where $z$ is 0 or 2 with equal probability and observed before the forecast. The unconditional mean is zero. Is the forecast conditionally unbiased? **Solution:** No: $E(e\mid z)=z-1$, which is $-1$ or 1.

**C. Nonlinear test.** For the $z^2$ example above, compute $E[ez^2]$. **Solution:** $2/9\ne0$, revealing information omitted from the linear forecast.

**D. Research design.** A forecaster predicts next year's GDP using the preliminary current-year release. An econometrician uses GDP revised three years later as an instrument. Is a rejected orthogonality moment decisive? **Solution:** No; the revision was not available. Recreate the original data vintage and test again.

## 8. A sharper conditional versus finite-moment distinction

A finite set of zero unconditional moments can arise even if the forecast is not conditionally unbiased. In the three-point example, $E[e]=E[ez]=0$ but $E[ez^2]=2/9$. More generally, if a researcher chooses $k$ instruments, it is possible to test only the linear span of those instruments. Expanding the span improves diagnostic power but increases multiple-testing, sample-size and weak-instrument concerns. A rejection in a large instrument search needs out-of-sample confirmation or a predeclared test design.

The conditional moment $E(e\mid\mathcal F)=0$ also permits conditional heteroskedasticity: $E(e^2\mid\mathcal F)$ can vary with observed risk factors. For example, let $e=\sigma(z)u$, where $E(u\mid z)=0$ and $E(u^2\mid z)=1$; then $E(e\mid z)=0$ but $E(e^2\mid z)=\sigma(z)^2$. A regression of *squared* forecast errors on $z$ may be significant without violating the rational conditional-mean forecast restriction. Thus tests of forecast bias, efficiency, variance calibration and density calibration address different hypotheses.

When forecast panels are available, tests should also recognize common macro shocks that induce cross-sectional dependence. Treating 100 analysts' forecast errors during one recession as 100 independent macro events dramatically overstates precision. One should cluster or otherwise account for common shocks and distinguish information quality from reported targets.

## 9. Source-to-claim guide and cross-links

- [Muth (1961)](https://doi.org/10.2307/1909635): original rational-expectations framing; not the source of every later GMM implementation.
- [Lucas (1976)](https://doi.org/10.1016/S0167-2231(76)80003-6): policy-model dependence of expectations and reduced-form relations.
- [Sims (1980), *Macroeconomics and Reality*](https://doi.org/10.2307/1912017): structural interpretation and measurement of dynamic macroeconomic relationships; orthogonality alone does not identify policy shocks.

See [rational expectations](rational-expectations.md), [policy invariance](policy-invariance.md), [generalized method of moments](generalized-method-of-moments.md), [structural breaks](structural-break.md) and the [1995 Nobel chapter](../chapters/1995.md). All moments are hypothetical teaching devices. Forecast datasets and standard-error calculations have not been independently replicated. **Status: substantive teaching revision, unreviewed.**
