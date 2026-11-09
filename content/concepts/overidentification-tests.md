---
slug: overidentification-tests
title: "Overidentifying restrictions, J tests, and what they cannot prove"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2013, 2021, 2024]
---

# Overidentification tests: checking excess moment restrictions

**Definition.** A model is overidentified when it supplies more linearly independent valid moments than parameters. A GMM $J$ statistic measures how far the sample moments remain from zero after choosing the best-fitting parameters. Rejection provides evidence against the *joint restrictions* under the test assumptions; nonrejection does **not** demonstrate that all instruments are valid, that the model is correctly specified, or that the parameter is well identified.

## 1. Moments, parameters, and a minimized criterion

Let $g_i(\theta)$ be a $q$-vector of moment functions and $\theta$ have $p$ parameters, with $q>p$. GMM chooses an estimate minimizing:

$$
Q_n(\theta)=\overline g_n(\theta)'W_n\overline g_n(\theta),\qquad\overline g_n(\theta)=\frac1n\sum_i g_i(\theta).
$$

With a suitable positive-definite weight matrix converging to the inverse of the long-run covariance of the moments, the overidentification statistic is:

$$
J=n\overline g_n(\widehat\theta)'\widehat\Omega^{-1}\overline g_n(\widehat\theta)\overset{d}{\longrightarrow}\chi^2_{q-p}.
$$

This chi-square reference requires rank, differentiability, strong enough identification and correct moment covariance estimation. If moments are highly correlated, $\widehat\Omega$ can be poorly conditioned. In an IV regression the moments are $E[Z(Y-X\beta)]=0$; additional instruments over and above endogenous variables create testable restrictions only conditional on identifying enough of the model.

## 2. Constructed numerical case

Suppose there is one scalar coefficient and two instruments. After fitting the coefficient, the estimated residual moment vector is $\overline g=(0.03,-0.02)'$, and a *hypothetical* covariance estimator is diagonal with entries $(0.04,0.01)$. For $n=100$, the resulting quadratic statistic is:

$$
J=100\left(\frac{0.03^2}{0.04}+\frac{(-0.02)^2}{0.01}\right)=6.25.
$$

Under the idealized conditions, this is compared with $\chi_1^2$ because $q-p=1$, whose conventional 5% cutoff is about $3.84$; the model rejects. Note that an arbitrary moment vector after parameter fitting must also satisfy the estimator's first-order conditions for the stated weight matrix. Here the values are an algebraic demonstration of the *test calculation*, not a fully specified internally estimated GMM dataset. A reproducible data example would recompute the fitted moments and covariance from raw observations.

Consider a second example with $\overline g=(.01,-.005)'$, the same diagonal covariance and $n=100$: $J=100(.0001/.04+.000025/.01)=0.5$, so the restrictions would not be rejected at a conventional cutoff. Nonrejection remains consistent with both instruments sharing a proportional violation of exclusion or with weak power in a small sample.

## 3. Why a validity test can mislead

Suppose two proposed instruments $Z_1$ and $Z_2$ both directly affect outcomes in roughly the same way as they move treatment. They can generate nearly the same biased IV estimand. In that case the instruments **agree with each other** even though both are invalid. A $J$ test mainly detects conflict among restrictions; it cannot measure a common shared exclusion failure. The substantive exclusion arguments from [instrumental variables](instrumental-variables.md) and [historical instrument exclusion](historical-instrument-exclusion.md) still apply.

A second failure is weak relevance: normal GMM expansions used for a chi-square calibration may be inappropriate, and small samples can produce severe size distortion. A third is erroneous error structure: clustering or time-series autocorrelation can make an i.i.d. covariance matrix invalid. Finally, an analyst who searches for instrument combinations until $J$ stops rejecting has used the same data twice; nominal $p$ values no longer describe that selection procedure.

## 4. Distinguish tests of moments from substantive model tests

A rejection has several possible sources: exclusion violated; instrument correlated with unobserved structural shocks; moment functional form wrong; heterogeneous causal effects paired with incompatible moments; incorrect observation-level independence; or simply sampling fluctuation. A nonrejection does not rank these alternatives. When adding an instrument, compare its scientific rationale and the sensitivity of estimates to dropping it, not just the $J$ statistic. Difference-in-Hansen and subset tests introduce additional assumptions and nuisance identification issues; neither magically establishes causal validity.

Good reporting states the number of overidentifying restrictions, exact moment functions, estimator and weighting choice, clusters or serial dependence adjustment, and any instrument selection procedures. Overidentification is useful as a *diagnostic disagreement test*, not an oracle. In asset pricing, rejected pricing Euler moments might reflect preferences, return measurement, timing, or incomplete state variables—not merely a bad investment portfolio.

## 5. Solved problems and further questions

**Problem 1.** Three moments estimate one parameter; what is the nominal reference degrees of freedom? $q-p=2$, conditional on regular identification. **Problem 2.** If $n=200$, one residual moment is $.01$ and its variance is $.04$, its contribution to $J$ is $200(.01^2/.04)=0.5$. **Problem 3.** Two perfectly correlated moment vectors cannot provide independent restrictions; the covariance inverse is singular and a naive chi-square calculation fails. **Problem 4.** Can a $J$ nonrejection distinguish a structural parameter of 2 from one of 4 under essentially zero first stage? No. The moment model may be uninformative even when its restrictions agree.

**Failure case:** A researcher interprets a large $p$ value as 95% probability that the exclusion restriction is true. Frequentist nonrejection is not a posterior probability. A separate institutional argument and design-specific sensitivity study are required.

## Research trail and applications

Sargan (1958), [instrumental-variables research](https://doi.org/10.2307/1907619), develops early overidentifying-restriction approaches; Hansen (1982), [GMM large-sample theory](https://larspeterhansen.org/lph_research/large-sample-properties-of-generalized-method-of-moments-estimators/), derives general moment estimation and test theory. See [2013 Fama–Hansen–Shiller](../chapters/2013.md), [generalized method of moments](generalized-method-of-moments.md), [weak instruments](weak-instruments.md), and [cross-fitting](cross-fitting-orthogonal-scores.md).

**Provenance:** All data and statistics are constructed teaching examples. The exact conditions for chi-square calibration and original-paper details have not been independently peer reviewed here.


## 6. Common violations and the logic of the test

Consider a simplified structural model $Y=\beta D+\delta Z_1+u$ with two proposed instruments. The coefficient $\delta$ is an exclusion violation for $Z_1$. If $Z_2$ is valid and sufficiently informative, a conflict between the two instrument-specific moments can trigger an overidentification rejection. But if both $Z_1$ and $Z_2$ have direct effects proportional to their first-stage effects, each can imply the same wrong treatment coefficient. Their shared bias may be impossible to discover by comparing them. The test says whether the moments *agree conditional on the model*, not whether the model is true.

When errors have a common cluster component, treating household moments as independent changes $\widehat\Omega$ and therefore the $J$ statistic. For time series the relevant moment covariance may include autocovariances across lags. Efficient GMM weighting therefore depends on an appropriate long-run covariance estimator and, for finite-sample practice, regularization or conditioning when many moments are used. A test calibrated for independent observations may have the wrong rejection frequency even when exclusion truly holds.

The number of overidentifying restrictions is determined by *independent* moments after accounting for the unknown parameters and identification rank, not by the raw number of equations copied into a spreadsheet. Redundant instruments do not supply independent information. Likewise, including a highly predictive invalid instrument can change both the estimated parameter and the apparent agreement of moments; a good model-comparison report states which moment set was assumed rather than describing the resulting estimate as assumption free.

**Exercise (solved).** A researcher has four valid candidate orthogonality conditions and two identified coefficients; the nominal degrees of freedom are two. They find $J=1.5$ and do not reject against a conventional $\chi^2_2$ reference. This does not imply an 80% or 95% probability the restrictions are all true. If all four instruments share the same direct effect, nonrejection is possible. The proper answer is to continue checking design-specific pathways, sensitivity to instruments, and external evidence.

