---
slug: doubly-robust-estimation
title: "Doubly robust treatment-effect estimation and augmented weighting"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2019, 2021, 2000]
---

# Doubly robust estimation: two nuisance models, one target

**Definition.** A doubly robust estimating equation can consistently estimate certain parameters if **either** of two designated nuisance models is correctly specified, subject to causal identification, positivity, and regularity assumptions. For average treatment effects under conditional exchangeability, the two models are the treatment propensity and the conditional outcome regressions. The word *doubly* does not mean robustness to unmeasured confounding, interference, instrument invalidity, or two jointly misspecified nuisances.

## 1. The average treatment effect and its assumptions

For binary treatment $D$, outcome $Y$, and pretreatment covariates $X$, define $e(X)=P(D=1\mid X)$ and $m_d(X)=E[Y\mid D=d,X]$. Under consistency, positivity $0<e(X)<1$, no interference, and conditional exchangeability $\{Y(0),Y(1)\}\perp D\mid X$, the ATE is $\tau=E[m_1(X)-m_0(X)]$. The augmented inverse-probability-weighted (AIPW) score is:

$$
\psi(W;\eta)=m_1(X)-m_0(X)+\frac{D}{e(X)}\{Y-m_1(X)\}-\frac{1-D}{1-e(X)}\{Y-m_0(X)\}.
$$

The estimator averages this score across observations, with estimated nuisance models. Outcome regression contributes the counterfactual mean contrast; weighted residuals correct systematic errors in those models if the propensity score is correct.

## 2. Derive the two routes to consistency

First suppose the outcome regressions are correct, $m_d(X)=E[Y\mid D=d,X]$. Conditional on $X$ and $D=d$, each residual has mean zero. Thus the two residual contributions vanish in expectation *even if a working propensity model differs from the true one*, provided its denominators are well behaved and conditional expectation calculations are valid. The expected score becomes $E[m_1-m_0]=\tau$.

Conversely, suppose $e(X)$ is the true propensity but the working regressions $\widetilde m_d$ may be wrong. Conditional on $X$:

$$
E\left[\frac{D}{e(X)}\{Y-\widetilde m_1(X)\}\mid X\right]=m_1(X)-\widetilde m_1(X),
$$

and the analogous control term equals $m_0(X)-\widetilde m_0(X)$. Substitution cancels the incorrect working regressions, again leaving $m_1(X)-m_0(X)$. This is the *double robustness* property at the population moment level. It says nothing about uncertainty if nuisance estimates are unstable, sample overlap is poor, or variance estimation ignores their estimation.

## 3. A small constructed arithmetic example

Suppose one treated unit has $Y=10$, working $m_1=8$, $m_0=5$, and propensity $.5$. Its score is $8-5+(10-8)/.5=7$. A control unit has $Y=4$, same working means and propensity: score $8-5-(4-5)/.5=5$. Their unweighted two-unit AIPW estimate is $(7+5)/2=6$. The bare working regression contrast is 3, so residual augmentation matters. These two observations are synthetic; this calculation demonstrates the algebra, not consistency or reliable small-sample inference.

For a second constructed set with propensity $.8$ and a treated observation residual $Y-m_1=2$, the treated residual adjustment is $2/.8=2.5$. If propensity drops to $.05$, the adjustment becomes 40, showing the variance instability possible near positivity violations. Doubly robust does not mean numerically stable under near-zero probabilities.

## 4. Implementation and diagnostics

Estimate propensity and outcome regressions with only appropriate pretreatment covariates. Plot propensity overlap, mark observations with near-zero weights, and report trimming rules and how trimming changes the estimand. If high-dimensional flexible models are used, employ justified cross-fitting and an orthogonal-score variance calculation. Compare simple outcome regression, IPW, and AIPW estimates, but do not take agreement as proof of unconfoundedness. Examine calibration of propensity predictions and outcome residuals in substantively meaningful groups. Report uncertainty at the assignment or sampling cluster level when appropriate.

Some authors also develop doubly robust estimators for missing outcomes, longitudinal treatments, and marginal structural models. Each has its own data structure and identification conditions. The treatment-effect AIPW score here should not be copied mechanically into dynamic regimes with time-varying confounders affected by past treatment.

## 5. Solved assessment and boundaries

**Exercise A.** Given a treated unit with $m_1=12$, $m_0=7$, $Y=15$, and $e=.6$, its score is $5+3/.6=10$. **Exercise B.** For a control unit with the same predictions, $Y=9$, and $e=.6$, its score is $5-(9-7)/.4=0$. **Exercise C.** If both outcome and propensity models omit a confounder, what guarantees consistency? None; the two-model result does not rescue jointly invalid nuisances. **Exercise D.** Explain why $e(X)=1$ for some target subgroup breaks positivity: its control potential outcome cannot be compared from observations in that subgroup without extrapolation assumptions.

**Failure case:** A policy program targets the sickest households using an unmeasured clinical severity score, and the analyst fits flexible regressions on recorded income and age. Neither flexible propensity nor outcome models solve unmeasured severity confounding. AIPW can be precisely wrong.

## Original research and related material

Bang and Robins (2005), [doubly robust estimation in missing data and causal inference](https://doi.org/10.1111/j.1541-0420.2005.00377.x); Robins, Rotnitzky and Zhao (1994), [weighted and augmented incomplete-data estimating equations](https://doi.org/10.1080/01621459.1994.10476818). See [inverse-probability weighting](inverse-probability-weighting.md), [semiparametric estimation](semiparametric-estimation.md), [cross-fitting and orthogonal scores](cross-fitting-orthogonal-scores.md), [external validity](external-validity.md), and [2019 experiments chapter](../chapters/2019.md).

**Provenance:** calculations are hypothetical, not empirical findings. The score derivation is a teaching specialization; exact influence-function efficiency and finite-sample robustness conditions need scholarly review.


## 6. The product-of-errors intuition

Double robustness can also be understood by expressing the population AIPW bias when both nuisance models are imperfect. Let $e_0$ be the true propensity and $\widetilde e$ a working propensity, with working outcome models $\widetilde m_d$ and true means $m_{d0}$. A conditional calculation shows that the bias is built from products of propensity error and outcome-regression error, divided by propensity terms. If either nuisance error is zero everywhere, the product disappears. If both are modestly wrong, the remaining bias may be second order, but near-zero denominators can amplify even small errors.

This gives a practical tradeoff: high-dimensional flexible models can improve one nuisance prediction while creating unstable extreme weights or overfitting. Cross-fitting and appropriate regularization can help with sampling bias, yet actual conditional exchangeability must still be justified by the study's covariates and timing. Avoid weighting on variables measured after treatment unless the chosen longitudinal causal model explicitly handles them.

**Synthetic bias illustration.** Suppose an abstract bias remainder is proportional to $a b/e$, where the propensity error $a=.1$, outcome-model error $b=2$, and propensity is $.5$. The product term is $.4$; if propensity were $.05$, it becomes 4. The proportionality is intentionally schematic: an actual AIPW bias averages covariate-specific signed terms with their appropriate denominators. The exercise reveals why "robust" does not mean immunity to positivity problems.

Diagnostic reports should show treatment propensity distributions for treated and control units separately and the influence of extreme observations on the augmented score. Report how results change under substantively reasonable overlap restrictions and explain the new target population if units are trimmed. One may use an outcome regression and propensity model with very different complexities; the method's theory does not require the two models to share a functional form.

**Further exercise (solved).** A respondent with propensity $.02$ and outcome residual $1$ contributes $1/.02=50$ to the treated augmentation. Replacing the predicted outcome with a more accurate model reduces the residual and thus the extreme contribution, but no estimator can recover untreated potential outcomes for a subgroup that has literally zero chance of being untreated in the available data without extrapolation assumptions.

