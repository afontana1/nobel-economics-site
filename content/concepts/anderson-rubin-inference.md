---
slug: anderson-rubin-inference
title: "Anderson–Rubin inference and identification-robust confidence sets"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2021, 2013, 2024]
---

# Anderson–Rubin inference: testing without dividing by a weak first stage

**Definition.** The Anderson–Rubin (AR) procedure tests a hypothesized structural coefficient by checking whether instruments predict the *null-implied residual outcome*. In its standard linear-IV form, it controls size under weak first-stage identification when the instruments are exogenous and the test's covariance assumptions are satisfied. It does **not** cure exclusion failure or weakly identified nuisance parameters without further work.

## 1. Reparameterize a causal null as a reduced-form restriction

Consider $Y_i=\beta D_i+X_i'\gamma+u_i$ with endogenous $D$, included covariates $X$, and excluded instruments $Z$. A proposed null $H_0:\beta=b$ implies $Y_i-bD_i=X_i'\gamma+u_i$, where valid instruments should have no additional predictive power once $X$ is controlled. With variables residualized on $X$, the restrictions become:

$$
H_0:\quad E[Z_i(Y_i-bD_i)]=0.
$$

For one instrument the numerator is the sample covariance $\widehat m(b)=n^{-1}\sum Z_i(Y_i-bD_i)$. An asymptotic score-like statistic under an appropriate robust variance is:

$$
T_{AR}(b)=\frac{n\widehat m(b)^2}{\widehat\Omega(b)},\qquad\widehat\Omega(b)\approx n^{-1}\sum_i[Z_i(Y_i-bD_i)-\widehat m(b)]^2.
$$

The scaling shown assumes independent, identically distributed observations and a nondegenerate moment variance. Clustering requires a cluster-level covariance matrix; serial dependence needs another valid covariance estimate. With multiple instruments a quadratic form $n\widehat m(b)'\widehat\Omega(b)^{-1}\widehat m(b)$ is natural; its null reference depends on instrument count and the covariance estimator. The classical homoskedastic AR formulation also arises from the usual partial $F$ test in a regression of $Y-bD$ on $X$ and $Z$.

## 2. Why weak identification does not break the null test

The moment is defined for every *fixed* candidate $b$, whether or not the instrument predicts $D$ strongly. Unlike the Wald IV coefficient, the test does not divide by $\widehat{Cov}(Z,D)$. Under the structural null and valid instruments, the tested moment has mean zero. Therefore, with properly calibrated inference, weak relevance need not inflate type-I error. This is not proof that the interval will be short or useful: if the instrument has no information about $D$, many possible $b$ values may satisfy the test.

The reported **AR confidence set** contains every candidate value that the test does not reject at the chosen level:

$$
\mathcal C_{1-\alpha}=\{b:T_{AR}(b)\le c_{1-\alpha}\}.
$$

The result can be unbounded or even consist of multiple separated intervals. Such shapes are substantively informative because the data need not identify one tight parameter region. Truncating the confidence set to an attractive policy range without stating that restriction is not valid inference.

## 3. Worked synthetic example

Suppose the reduced-form estimate is $r=0.12$, the first-stage estimate is $p=0.04$, and (for transparent arithmetic) the standard error of $r-bp$ is treated as fixed at $0.06$ over the candidate range. The simplified standardized moment is $t(b)=(0.12-0.04b)/0.06$. For $b=0$, $t=2$; for $b=3$, $t=0$; for $b=6$, $t=-2$. With a hypothetical two-sided threshold $1.96$, the accepted values satisfy $|0.12-0.04b|\le0.1176$, or:

$$
0.06\le b\le5.94.
$$

The interval is deliberately broad. These numbers are an **illustrative linearized score with a fixed standard error**, not an actual textbook AR interval, since in general the covariance estimate varies with $b$ and critical values depend on finite-sample design and instrument count. As the first-stage estimate approaches zero, the set may widen dramatically. For comparison, a naive normal interval around the ratio $3$ could look spuriously narrow.

## 4. Beyond the simplest case

A practical analyst first specifies the null and the exact sample, residualizes correctly on included covariates, computes a cluster-aware or heteroskedasticity-robust moment covariance, and inverts the test numerically over a prespecified parameter grid. When there are multiple endogenous regressors, testing a single coefficient while leaving the others unknown is more difficult: naïvely plugging in a weakly identified estimate of the nuisance effects can break robust size control. Conditional likelihood-ratio or other weak-ID methods may be more informative, but those require separate assumptions and critical-value calculations. When instruments are invalid, the null moment may be nonzero at the truth and even an AR test can systematically reject a true causal coefficient.

A narrow AR confidence set does not certify a policy mechanism. Researchers should still display the reduced form, first stage, exclusion arguments, and evidence that the relevant population is the one for which conclusions are drawn. With outcome heterogeneity, the estimated structural parameter may differ from the average treatment effect, even if a robust inferential procedure achieves its promised size.

## 5. Limitations and fully solved assessment

**Exercise A.** With $r=.20$, $p=.05$, fixed score standard error $.10$, the candidate $b=4$ gives residual moment zero; $b=0$ gives standardized value 2. **Exercise B.** If $p=0$ and $r=0$, the simplified moment is zero for every $b$, so the confidence set is the entire number line under this score. **Exercise C.** If $r=.10$, $p=.02$ and the instrument has an omitted direct effect $.04$, the parameter that zeros the moment is $(.10-.04)/.02=3$, not the naive ratio 5. AR's size argument relied on exclusion; it cannot fix the omitted pathway. **Exercise D.** Explain how two-way clustered assignment affects the test: replace the i.i.d. variance with a design-appropriate covariance estimator, then reconsider available asymptotics and degrees of freedom.

**Failure case:** a policy has only five independently randomized regions, yet the analyst treats thousands of households as independent and uses a chi-square threshold. The weak-IV robustness claim does not fix cluster dependence or few-cluster inference. Report sampling units and consider design-based inference where appropriate.

## Primary literature and linked methods

Anderson and Rubin (1949), [original research record](https://doi.org/10.1214/aoms/1177730090), introduced foundational simultaneous-equation methods; Stock, Wright and Yogo (2002), [weak-identification survey](https://doi.org/10.1198/073500102288618658), place identification-robust procedures in modern econometrics. Follow [weak instruments](weak-instruments.md), [instrumental variables](instrumental-variables.md), [cluster-robust inference](cluster-robust-inference.md), [GMM](generalized-method-of-moments.md), and the [2021 Nobel chapter](../chapters/2021.md).

**Provenance:** constructed arithmetic only, not an original-study replication. Exact critical values and generalizations to multiple endogenous coefficients require more specialized treatment and scholarly review.


## 6. Confidence-set inversion as a research practice

The phrase *invert a hypothesis test* has a literal algorithmic meaning: choose a grid of candidate structural coefficients, construct the null-implied residual $Y-bD$ for each candidate, compute the instrument-orthogonality test, and retain precisely those candidates not rejected. Refining the grid should be documented; a coarse grid can hide disconnected acceptance regions or misstate endpoints. A result that accepts every candidate in a substantively plausible range is **not** evidence for an effect of zero—it is a diagnosis that the available instrument has not resolved the parameter.

In the one-instrument synthetic example, the accepted region depended on a fixed score standard error. A real implementation instead computes the covariance of $Z(Y-bD)$ at each candidate $b$; expanding this variance gives components involving $Var(ZY)$, $Var(ZD)$ and their covariance. Those correlations matter because the same sampled instrument is present in both reduced form and first stage. That is why independently adding the squares of numerator and denominator standard errors is not the general answer. An appropriate clustered implementation must aggregate moment contributions by group before estimating their variability.

The null is usually conditional on valid exclusion and correct specification. The test can have weak power against alternatives when instruments hardly move treatment; that is not a flaw relative to its stated null-size goal. A reported set should therefore be accompanied by a first-stage plot, reduced-form effect, and explanation of the instrument's substantive relevance. When more than one structural coefficient is unknown, projecting a joint confidence region can cover a component but often produces an extremely wide interval; plugging in a poorly identified other coefficient does not provide an equivalent guarantee.

**Solved sensitivity exercise.** Suppose the reduced form is $.08$, the first stage $.02$ and the fixed standard error of the null score $.04$. A conventional two-sided score threshold of 1.96 accepts candidates satisfying $|.08-.02b|\le.0784$. Hence $.08\le b\le7.92$. These are *synthetic approximation numbers*; they are wide because $.02$ creates little movement. An analyst who reports only the ratio $4$ and hides this uncertainty materially misstates what the data can distinguish.

