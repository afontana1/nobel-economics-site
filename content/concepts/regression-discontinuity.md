---
slug: regression-discontinuity
title: "Regression discontinuity: local causal effects at a threshold"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2021, 2019]
---

# Regression discontinuity: identifying effects at a threshold

**Definition and estimand.** A regression-discontinuity (RD) design examines an intervention allocated according to a running variable $X$ crossing a prespecified threshold $c$. A *sharp* design sets $D=1\{X\geq c\}$, making the eligibility rule deterministic. The target is a causal effect **at the cutoff**, not necessarily the mean impact of scaling the program across the country. An RD design is not a comparison of all people above and below the threshold: distant observations may differ in important ways. This distinction matters for test-score scholarships, age eligibility, tax brackets and geographic assignment boundaries.

## 1. Potential outcomes and the continuity argument

Write $Y(1),Y(0)$ for potential outcomes and $m_d(x)=E[Y(d)\mid X=x]$. Under consistency, the assignment rule, positive probability density near the threshold on both sides, and **continuity** of $m_0(x)$ and $m_1(x)$ at $c$, the conditional observed means satisfy:

$$
\lim_{x\downarrow c}E[Y\mid X=x]=m_1(c),\qquad
\lim_{x\uparrow c}E[Y\mid X=x]=m_0(c).
$$

Consequently, the discontinuity identifies the cutoff average treatment effect:

$$
\tau_{RD}=\lim_{x\downarrow c}E[Y\mid X=x]-\lim_{x\uparrow c}E[Y\mid X=x]
=E[Y(1)-Y(0)\mid X=c].
$$

Here $x\downarrow c$ means approaching from above and $x\uparrow c$ from below. Continuity of potential-outcome *conditional means* is an identifying restriction, not something the scatterplot alone proves. Units must not sort precisely around the cutoff in ways that induce discontinuous potential outcomes. An effect can be identified even if treatment responses vary wildly across units or away from $c$; external validity remains local.

## 2. Estimation without imposing a global straight line

A common estimator fits a separate local linear regression on each side, weighting nearby observations by $K((X_i-c)/h)$ with bandwidth $h$. For side $s\in\{-,+\}$ choose $(\widehat\alpha_s,\widehat\beta_s)$ minimizing:

$$
\sum_{i:X_i\in s}K\!\left(\frac{X_i-c}{h}\right)
\left[Y_i-\alpha_s-\beta_s(X_i-c)\right]^2.
$$

Then $\widehat\tau=\widehat\alpha_+-\widehat\alpha_-$. A triangle kernel gives higher weights close to the cutoff. A smaller bandwidth reduces reliance on extrapolation but yields less precise estimates. A larger bandwidth increases sample size but may introduce curvature bias. Robust bias correction and bandwidth-aware confidence intervals are important: an ordinary regression standard error with a data-chosen large bandwidth can give misleading coverage. Flexible high-degree polynomials across the entire score range can behave badly at boundaries; local polynomials generally provide a clearer default.

**Fully constructed numerical example.** Scholarship eligibility begins at test score 70. Immediately below 70, the conditional mean enrollment is 40%; immediately above, 52%. Suppose the left local regression is $m_-(x)=.40+.005(x-70)$ and the right is $m_+(x)=.52+.004(x-70)$. The estimated local enrollment effect is $.52-.40=.12$, or **12 percentage points**. At score 60, the right-side curve is not relevant and no causal effect follows from these regressions. A sample-level estimate would additionally need the number of observations, bandwidth, a sampling model and appropriate uncertainty.

## 3. Fuzzy compliance is a different estimand

Sometimes the cutoff changes eligibility, not treatment receipt. Define $Z=1\{X\geq c\}$ and $D$ as actual participation. If $P(D=1\mid X)$ jumps from $.20$ to $.80$, but $E[Y\mid X]$ jumps from 40 to 46, then the fuzzy RD Wald ratio is $6/(.80-.20)=10$ outcome units:

$$
\tau_{FRD}=\frac{\lim_{x\downarrow c}E[Y\mid X=x]-\lim_{x\uparrow c}E[Y\mid X=x]}
{\lim_{x\downarrow c}E[D\mid X=x]-\lim_{x\uparrow c}E[D\mid X=x]}.
$$

Its interpretation is a **local complier effect** if crossing the threshold changes the outcome only through $D$ (exclusion), does not reduce participation for some people (monotonicity), and satisfies the relevant local continuity and nonzero-first-stage conditions. It is *not* automatically the average effect for every person who receives treatment. Multiple programs changing at the same cutoff threaten the exclusion interpretation.

## 4. Diagnostics are evidence about assumptions, not proofs

A credible design examines the running-variable density near $c$, whether covariates measured before eligibility change discontinuously, whether the cutoff or score could be manipulated, whether observations cluster at rounded scores, and whether there are other regulations using the same threshold. Report alternative bandwidths, functional forms, kernels and data windows; disclose whether the threshold and outcomes were selected after inspecting the results. Placebo cutoffs and negative-control outcomes can reveal suspicious patterns, but passing a placebo test does not verify the unobservable continuity restriction. A density jump could reflect score heaping or administrative censoring rather than strategic sorting; investigate institutional rules before declaring the design invalid.

**Counterexample.** Suppose schools can add two discretionary points to favored students near the score threshold, and parental resources influence both the bonus and the child's untreated college attendance. Continuity of $E[Y(0)\mid X=x]$ may fail at the observed threshold. The observed jump might combine a scholarship effect with sorting. Restricting analysis to $|X-c|<1$ does not remove endogenous sorting when it occurs precisely there. A separate example is a tax threshold that simultaneously changes both benefit eligibility and the marginal tax rate: the sharp RD identifies the combined policy discontinuity, not a uniquely isolated benefit effect.

## 5. Design-dependent interpretation and welfare

RD is especially helpful when the same eligibility formula is administered consistently and high-quality outcomes are observed on both sides. It estimates a local effect for marginally eligible units. If treatment effects vary with baseline income, health or motivation, the cutoff effect cannot automatically be applied to very poor or very rich people. Generalizing requires structural assumptions, repeated thresholds, a transport model, or additional research. Report the running-variable units, the exact cutoff, timing, eligibility exceptions, exclusion windows, uncertainty, and the policy estimand. If outcomes are scarce slots, gains to newly eligible recipients may come at the expense of other applicants; the welfare question exceeds the local outcome jump.

**Solved exercises.** (1) Observed intercepts .63 and .54 imply a sharp effect $.09$ or 9 percentage points, regardless of their estimated slopes. (2) An outcome jump of 8 with a participation jump of .40 yields a fuzzy effect of 20 units *under IV assumptions*. (3) If an enrollment lottery threshold also delivers a cash grant, why is the grant-only effect unidentified? The cutoff shifts two causal channels, so the reduced-form jump cannot separate them absent additional variation.

## Further derivation: local rather than global comparison

A policy discontinuity need not produce a jump in every outcome: a baseline covariate and a placebo outcome should ordinarily be continuous if the institution creates only the intended intervention at the threshold. In practice, different bandwidth choices change the mixture of people whose data anchor the left and right intercepts. Consequently, the researcher should report whether covariates, sample size, and institutional decision rules remain comparable as $h$ shrinks. Forcing identical slopes on the two sides can bias the intercept comparison if trends differ. Likewise, including covariates measured after eligibility can destroy the intended causal interpretation if they are mediators.

For a policy with a score recorded to the nearest integer, an analyst may have only a few unique support points around $c$. Asymptotic local-polynomial uncertainty then needs special care: thousands of observations at a handful of score values do not create a genuinely continuous running variable. Researchers may instead use local randomization assumptions inside a justified window. This changes inferential foundations and should be labeled separately from continuity-based RD.


## Source-to-claim map and scholarly status

Hahn, Todd and Van der Klaauw (2001) provide foundational RD identification and estimation: [Econometrica publication record](https://doi.org/10.1111/1468-0262.00183). Calonico, Cattaneo and Titiunik (2014) develop robust bias-corrected intervals: [publisher record](https://doi.org/10.3982/ECTA11757). These records support historical attribution and general methodological claims; the scholarship and participation numbers here are **synthetic**, not data or estimates from those papers. Formal proofs, bandwidth implementation details and any empirical application still require independent specialist review and replication.

**Connections:** [Natural experiments](natural-experiment.md) · [Local average treatment effects](local-average-treatment-effect.md) · [Counterfactual identification](counterfactual-identification.md) · [Causal DAGs](causal-directed-acyclic-graphs.md) · [2021 Nobel chapter](../chapters/2021.md).
