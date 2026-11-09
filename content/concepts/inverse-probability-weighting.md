---
slug: inverse-probability-weighting
title: "Inverse-probability weighting and doubly robust estimation"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2021, 2019]
---

# Inverse-probability weighting: reconstructing target populations

**Definition and use.** Inverse-probability weighting (IPW) reweights observed units by how likely they were to be sampled, treated or observed, with a clearly specified target population. In causal work its most familiar use adjusts for selection on observed covariates. It also appears in survey nonresponse correction, longitudinal marginal structural models and program transport. A weight is not a magical solution to endogeneity: its validity hinges on a credible selection model, overlap and assumptions about potential outcomes that are not validated by predictive accuracy alone.

## 1. The propensity score and inverse weights

Let treatment be $D\in\{0,1\}$, pretreatment covariates $X$ and $e(X)=P(D=1\mid X)$. Under consistency, no uncontrolled interference, conditional exchangeability $\{Y(0),Y(1)\}\perp D\mid X$, and overlap $0<e(X)<1$, the ATE equals:

$$
ATE=E\!\left[\frac{D Y}{e(X)}-\frac{(1-D)Y}{1-e(X)}\right].
$$

To see this, condition on $X$: $E[DY/e(X)\mid X]=E[Y(1)\mid X]$ because $E[D\mid X]=e(X)$ and assignment reveals the corresponding potential outcome. The control term similarly recovers $E[Y(0)\mid X]$. The subtraction followed by expectation gives ATE. The formula establishes identification only if the assumptions are true; a logistic regression for $e(X)$ does not make treatment unconfounded.

The Horvitz–Thompson sample estimator uses raw inverse weights; a normalized Hájek estimator divides treated and control weighted sums by their respective weight totals. Normalization can improve finite-sample stability but has its own ratio-estimator behavior. Alternative stabilized weights alter variance and may correspond to a different target. Distinguish treatment-assignment weights from nonresponse weights; multiplying them requires assumptions for both assignment and observation mechanisms.

## 2. Worked reweighting calculation

Consider a population with two equally prevalent baseline-risk strata. In stratum L treatment probability is $.25$, in H it is $.75$. Treated means are 6 in L and 12 in H; control means are 4 in L and 10 in H. The properly standardized causal means are $E[Y(1)]=.5(6)+.5(12)=9$ and $E[Y(0)]=.5(4)+.5(10)=7$, so ATE is 2. A naïve comparison overweights H among treated and L among controls: treated mean $.25(6)+.75(12)=10.5$, control mean $.75(4)+.25(10)=5.5$. The unadjusted contrast is 5, overstating the constructed causal effect by 3.

With inverse weights, treated observations in L receive factor $1/.25=4$ and H factor $1/.75=4/3$. Controls in L receive $1/.75=4/3$ and H $1/.25=4$. The weighting rebuilds equal shares of L and H in each arm, yielding $9-7=2$. All numbers are synthetic. The calculation shows *how* weighting works, not that L and H capture every confounder in a real policy evaluation.

## 3. Augmentation and double robustness

Let $m_d(X)=E[Y\mid D=d,X]$ be an outcome regression. The augmented IPW (AIPW) influence-function score for ATE is:

$$
\psi(W)=m_1(X)-m_0(X)+\frac{D}{e(X)}[Y-m_1(X)]
-\frac{1-D}{1-e(X)}[Y-m_0(X)].
$$

Under identification, its population mean is ATE if the propensity model is correct **or** both outcome regressions are correct, with regularity requirements. This is called *double robustness*, not immunity to all model misspecification. If unmeasured confounding violates conditional exchangeability, neither correct predictive nuisance model saves causal identification. Cross-fitting can reduce bias from flexible model fitting on the same observations and is often important for valid asymptotic inference.

## 4. Overlap, extreme weights and target changes

When $e(X)$ is close to zero or one, a few observations receive enormous weights. This inflates variance, makes estimates sensitive to recording errors and exposes limited knowledge about counterfactual outcomes for some groups. Present propensity score distributions by arm and effective sample sizes; do not only show a point estimate. Trimming or truncating extreme weights may increase stability but can modify the population to which the estimate applies. An average treatment effect among the overlapping population is a legitimate estimand when declared, but is not the original full-population ATE.

**Failure case.** A subsidized job program is available only to people from one district, so $P(D=1\mid X=\text{other district})=0$. No finite inverse weight recovers the treated potential outcome for that district without extrapolation. A computer may still produce a regression-based estimate, but that is model-driven extrapolation rather than nonparametric identification. Another failure occurs when unmeasured motivation affects both enrollment and earnings: balancing all measured covariates need not remove selection bias.

## 5. Survey response weights and dynamic treatment

For survey attrition replace $D$ with response $R$ and model $p_d(X)=P(R=1\mid D=d,X)$; weighting observed respondents by $1/p_d(X)$ can identify full-arm means under missing-at-random and response positivity. If the same units are also nonrandomly treated, treatment and response probabilities both matter. Longitudinal settings with time-varying confounders affected by prior treatment may call for inverse-probability weighting of treatment histories, not simply including those confounders as ordinary regression controls. The information timeline and assumptions must be written out period by period.

**Solved exercises.** (1) A stratum treated with probability .1 contributes weight 10 to a Horvitz–Thompson treated term, showing the variance risk. (2) The treatment-arm mean is 9, control-arm mean 7; ATE is 2, not the naïve 5. (3) If the propensity model is misspecified but both conditional outcome regressions are correct, what does AIPW guarantee in its ideal asymptotic setup? Consistency under the other assumptions. (4) If treatment depends on unmeasured severity, does double robustness establish causal validity? No; both nuisance models can fit observed data and still leave confounding.

## Further derivation: normalization and diagnostics

The raw Horvitz–Thompson treated-arm estimator is $n^{-1}\sum_i D_iY_i/e(X_i)$. In finite samples its weights need not sum exactly to one. A Hájek-style estimate instead divides the weighted outcome sum by $\sum_i D_i/e(X_i)$, making the treated weighted mean more interpretable and often reducing finite-sample noise. But the two estimators have different small-sample properties; the normalization does not fix a biased propensity model or missing confounders.

Balance diagnostics should compare weighted covariate distributions, not merely an omnibus treatment-prediction score. Even perfect balance on measured variables cannot establish conditional exchangeability. In observational data, near-deterministic treatment assignment may be a genuine institutional feature, not a statistical nuisance to eliminate by arbitrary truncation. If policymakers care only about the population where both arms were possible, an overlap estimand can be more credible. The transition from ATE to that target must be stated upfront rather than buried in a weight-trimming footnote.


## Target-population caution

Inverse weighting is meaningful only after declaring whether the target is all eligible units, treated units, or an overlap population. A difference in target can change both the numerical estimate and policy meaning even when the same raw observations are used.

## Target-population caution

Inverse weighting is meaningful only after declaring whether the target is all eligible units, treated units, or an overlap population. A difference in target can change both the numerical estimate and policy meaning even when the same raw observations are used.

## Original research routes and open verification

Rosenbaum and Rubin (1983), [Biometrika](https://doi.org/10.1093/biomet/70.1.41), developed propensity-score balancing. Sant’Anna and Zhao (2020), [Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2020.06.003), derive doubly robust estimators for difference-in-differences with panel or repeated cross-section data; that is a **specific DiD setting**, not a general proof of every AIPW formula. This draft uses the standard static AIPW score as a teaching result. No original dataset is reproduced; both the risk-stratum numbers and potential outcomes are synthetic, and specialist verification of asymptotic assumptions remains pending.

**Related:** [Survey attrition](survey-attrition.md) · [Treatment-effect heterogeneity](treatment-effect-heterogeneity.md) · [External validity](external-validity.md) · [Causal DAGs](causal-directed-acyclic-graphs.md) · [Difference-in-differences](difference-in-differences.md) · [2021 Nobel chapter](../chapters/2021.md).
