---
slug: sample-selection-models
title: "Sample-selection models: truncation, participation, and observed outcomes"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2000, 2015, 2023]
---

# Sample-selection models: why the observed sample can misrepresent outcomes

**Definition.** Selection occurs when the mechanism deciding whether an outcome is recorded also contains information about that outcome or its unobserved determinants. In wage research, observing wages only for workers is different from observing zeros for nonworkers: the wage offer may be *undefined or latent* outside employment, while earnings may legitimately be zero. A selection model must specify which outcome is meant before estimating anything.

## 1. Selection equation and outcome equation

Write the latent offered wage $Y_i^*=X_i'\beta+\varepsilon_i$ and observation rule $R_i=1\{Z_i'\gamma+u_i>0\}$. The wage is recorded if $R=1$. For a classic parametric construction, assume $u$ standard normal and $\varepsilon$ normal with standard deviation $\sigma$ and correlation $\rho$ with $u$. Then the expected outcome among workers is:

$$
E[Y_i^*\mid X_i,Z_i,R_i=1]=X_i'\beta+\rho\sigma\frac{\phi(Z_i'\gamma)}{\Phi(Z_i'\gamma)}.
$$

The expected disturbance term can be derived from conditional bivariate normality and the mean of a one-sided truncated normal:

$$
E[\varepsilon\mid R=1,X,Z]=\rho\sigma E[u\mid u>-a]=\rho\sigma\frac{\phi(a)}{\Phi(a)},\qquad a=Z'\gamma.
$$

The inverse Mills ratio $\lambda(a)=\phi(a)/\Phi(a)$ is the conditional expectation of a truncated normal disturbance. The correction arises because conditioning on participation changes the mean of $\varepsilon$ when the disturbances are correlated. It does **not** arise simply from including more regressors. A normal-probit first stage followed by an outcome regression with $\widehat\lambda$ is the familiar Heckman two-step approach; standard errors must account for the estimated first stage.

## 2. Why exclusion restrictions matter even in parametric selection

If $Z$ and $X$ contain exactly the same covariates, a nonlinear Mills-ratio term can sometimes yield formal parametric identification through normal functional form. Yet estimates may be driven almost entirely by that shape and extrapolation. A substantively justified $Z$ variable that changes survey response or labor supply without directly changing latent wages can improve identification. Valid exclusion is not established because a variable happens to be insignificant in a wage regression among workers. A spouse's income, for instance, may affect participation but might also correlate with unobserved ability, migration, or job choice.

It helps to separate **selection bias** from ordinary omitted-variable bias, **censoring** (an outcome recorded only above/below a threshold), and **truncation** (the sample excludes some outcome ranges). Each mechanism defines different likelihood contributions and estimands. A tobit model is not a universal remedy for selection. If the policy itself changes participation, comparisons of wages conditional on working can change composition even when no person's wage offer changes.

## 3. Fully worked synthetic cases

At $a=0$, $\Phi(0)=0.5$, $\phi(0)=1/\sqrt{2\pi}$, so $\lambda(0)=\sqrt{2/\pi}\approx0.797885$. If the unselected wage prediction is 30, $\sigma=10$, and $\rho=0.5$, the observed mean among selected workers is $30+5(0.797885)=33.9894$. That 3.9894 premium is **a selection component under this parametric scenario**, not a policy treatment effect. If $\rho=-0.3$ with $\sigma=5$, the component is $-1.1968$ instead: selection need not favor high outcomes.

A second example avoids parametric correction. Suppose employment rises from 60% to 80% after an offer; respondent wage means are 20 before and 21 after. The observed $+1$ comparison is not the wage effect among people employed under both policies. The extra 20% employed can change the worker composition, and the counterfactual wage distribution for the newly employed is unobserved in one regime. See [partial identification](partial-identification.md) for assumptions that bound the always-employed effect rather than fabricating one number.

## 4. Empirical workflow and stress tests

State the latent variable and precisely who is eligible for observation. Show selection rates by treatment, time, and baseline covariates, and study whether the outcome is legitimately missing, zero, or undefined for nonparticipants. Plot the selection propensity and check whether comparable units exist across groups. Report the exact excluded variables and explain how they shift selection without other routes to outcomes. Evaluate normality and functional-form sensitivity: replace the probit or outcome equation with plausible alternatives and report how the estimate moves. If outcomes have finite support, report assumption-light bounds as a companion rather than treating Heckman estimates as uniquely determined by data.

Generated regressor uncertainty, extreme inverse Mills ratios, lack of overlap, clustered sampling, and attrition measured with error can all affect precision. No single observation-level correction handles selection on unobserved post-treatment shocks with arbitrary dependence. Selection modeling is often most valuable as a transparent list of assumptions that let one ask what is recoverable.

## 5. Exercises, counterexamples, and research

**Exercise A.** Compute the correction if $X'\beta=40$, $\rho=.2$, $\sigma=8$, $a=0$: $40+1.6(0.797885)=41.2766$. **Exercise B.** If $\rho=0$, the correction vanishes under joint normality; explain why missingness could still matter for other estimands if the model is false. **Exercise C.** If employment is defined by a policy-dependent eligibility condition that also determines earnings, a participation-only instrument may violate exclusion. List two possible direct outcome pathways and explain why a good first-stage predictor does not settle causality.

**Failure case:** Survey respondents earn more than nonrespondents even after conditioning on observed demographics. Applying inverse-probability weighting based only on demographics relies on the same missing-at-random restriction that the evidence calls into question. Parametric selection, sensitivity analysis, and population bounds represent alternative strategies; none should be selected merely because it yields a smaller $p$ value.

**Primary source:** Heckman (1979), [*Sample Selection Bias as a Specification Error*](https://ideas.repec.org/a/ecm/emetrp/v47y1979i1p153-61.html), and the [NBER working-paper record](https://www.nber.org/papers/w0172). Related: [inverse Mills ratio](inverse-mills-ratio.md), [survey attrition](survey-attrition.md), [missing-not-at-random](missing-not-at-random.md), [2015 survey and demand chapter](../chapters/2015.md), and [2023 labor-history chapter](../chapters/2023.md).

**Provenance:** constructed cases only. The normal selection model is a *restrictive teaching specification*; no original labor dataset is re-estimated and no exclusion restriction has been empirically verified.


## 6. Likelihood contributions and the meaning of a missing wage

A full-information approach specifies the joint distribution of the outcome and selection disturbances and maximizes a likelihood over both observed and unobserved outcomes. For a nonworker, the data contribute a *selection probability*, not an observed latent wage; for a worker, they contribute the joint density of the observed wage and the event of working. Collapsing this into one ordinary wage regression silently conditions on a potentially selected population. This distinction is more than a technicality: it determines whether a parameter describes wage offers, realized earnings, hours, or a subpopulation that would work under multiple policies.

In a two-step approach, the first-stage probit estimates $a_i=Z_i'\gamma$ and the correction term $\widehat\lambda_i=\phi(\widehat a_i)/\Phi(\widehat a_i)$. An observed-outcome regression adds that regressor. Its coefficient estimates the covariance scaling $\rho\sigma$ under joint normality and other regularity conditions. A numerically small correction coefficient is not proof there is no sample selection; low power, limited variation in the correction, or misspecified tails can all mask it. A large correction is not definitive proof of endogeneity either if the functional form is wrong.

Consider a program that increases employment among workers who previously faced high reservation wages. If the new workers have different potential wage offers, an unconditional comparison of respondent wages changes composition. Analysts may instead target total earnings including zeros, average wage offers among people who would always work, or an effect on employment itself. These are distinct estimands, potentially with different signs. A comprehensive report should write their potential-outcome definitions explicitly rather than using the ambiguous phrase "labor-market effect." 

**Exercise (solved).** If $\rho=.4$, $\sigma=6$ and $\lambda(a)=.5$, the selection component is $.4\cdot6\cdot.5=1.2$ wage units. Under the same model, setting $\rho=0$ removes the component. Neither calculation establishes the value of $\rho$ from observed wages alone: identification rests on distributional and exclusion assumptions.

