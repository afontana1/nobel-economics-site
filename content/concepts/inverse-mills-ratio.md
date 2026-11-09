---
slug: inverse-mills-ratio
title: "Inverse Mills ratio and sample-selection correction"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2000, 2015, 2021]
---

# Inverse Mills ratio: why observed wages can be selected

**Definition.** The inverse Mills ratio is the normal density divided by a tail probability. It appears in parametric models of outcomes observed only for a selected subset—such as wages among employed people, loan performance among approved applicants, or medical outcomes among those retained for follow-up. In the classic Heckman selection model it converts a distributional assumption about correlated normal errors into an observable correction term. It is **not** a generic test of missing-at-random and not a substitute for credible exclusion restrictions or substantive understanding of selection.

## 1. Outcome and selection equations

Let the latent outcome be $Y_i^*=X_i'\beta+\varepsilon_i$. It is observed only when a selection indicator $R_i=1\{Z_i'\gamma+u_i>0\}$ equals 1. Suppose $(\varepsilon_i,u_i)$ is bivariate normal, $E[\varepsilon_i]=E[u_i]=0$, $Var(u_i)=1$, $Var(\varepsilon_i)=\sigma_\varepsilon^2$, and $Corr(\varepsilon_i,u_i)=\rho$. Write $a_i=Z_i'\gamma$. Conditional on selection, $u_i>-a_i$. For a standard normal variable:

$$
E[u\mid u>-a]=\frac{\phi(a)}{\Phi(a)}\equiv\lambda(a),
$$

where $\phi$ and $\Phi$ are the standard normal density and CDF. Joint normality implies $E[\varepsilon\mid u]=\rho\sigma_\varepsilon u$, so:

$$
E[Y_i^*\mid X_i,Z_i,R_i=1]=X_i'\beta+\rho\sigma_\varepsilon\lambda(Z_i'\gamma).
$$

Omitting $\lambda$ from a regression among selected individuals may cause omitted-variable bias if it is correlated with $X$ and $\rho\ne0$. The correction is a **control-function** term induced by specific normality assumptions. When $\rho=0$, selection can be strongly related to observed $X$ but need not bias conditional mean estimation of $\beta$ in this specification.

## 2. Two-step estimation and identification

The familiar two-step procedure first estimates a probit for selection using the whole sample (selection observed for everyone), obtains $\widehat a_i=Z_i'\widehat\gamma$ and computes $\widehat\lambda_i=\phi(\widehat a_i)/\Phi(\widehat a_i)$ for selected units. The second stage regresses observed $Y_i$ on $X_i$ and $\widehat\lambda_i$. Its coefficient estimates $\rho\sigma_\varepsilon$ under the model. Because $\widehat\lambda_i$ is generated from a first-stage estimate and errors are heteroskedastic conditional on selection, ordinary second-stage least-squares standard errors are not automatically valid; use appropriate asymptotic variance formulas or jointly modeled likelihood.

A credible exclusion restriction uses a variable in $Z$ affecting selection but not the outcome equation conditional on $X$. Examples require care: local childcare availability might affect mothers' labor-force participation but can also change hours, job type or productivity, threatening exclusion. Even with no excluded variable, a parametric model may obtain numerical identification through nonlinear distributional assumptions; this is fragile and should be described as **functional-form identification**, not compelling experimental variation.

## 3. Numerical example

Suppose $a=0$ so $\Phi(0)=.5$ and $\phi(0)=1/\sqrt{2\pi}\approx.39894$. Then $\lambda(0)=.7978846$. If $X'\beta=30$, $\rho=.5$, and $\sigma_\varepsilon=10$, expected selected wage is:

$$
E[Y\mid R=1,X,Z]=30+(.5)(10)(.7978846)\approx33.9894.
$$

The observed-worker mean is almost four units above the latent conditional mean in this synthetic model. That four-unit difference is **not** a treatment effect and does not establish discrimination, bargaining power or the causal effect of employment. If $\rho=-.5$, the same selection threshold would predict approximately $26.0106$ instead. Selection can push observed means up or down depending on correlation between outcome and selection disturbances.

## 4. Separating selection from causal treatment

A Heckman outcome-selection model addresses missing outcomes under particular joint-error assumptions. It does not by itself identify the causal return to receiving treatment when treatment choice also depends on potential outcomes. Using the method to study treatment effects generally requires additional treatment-selection structure, instruments or design-based assumptions. A selection-corrected wage regression for workers is likewise different from the average wage that a policy would induce among people who are not currently employed. Potential wages for nonworkers may be ill-defined without specifying occupation, hours and hiring conditions.

For panel attrition, selection on observed baseline covariates can sometimes be handled with inverse-probability response weights under MAR. This does not require the same joint-normal model as Heckman's correction. Conversely, where missingness depends on unobserved outcome shocks, MAR fails and simple weighting may be biased. Choosing between these approaches is about scientific assumptions, not which estimator produces smaller standard errors.

**Counterexample.** A study predicts hiring decisions using interview scores and uses the fitted inverse Mills ratio in a wage regression, but interview scores directly predict wages through task competence and are absent from $X$. The exclusion restriction fails; the correction term can absorb part of a direct productivity relationship. If the joint error distribution has very heavy tails, a normal-based $\lambda$ may be a poor functional form. An elegant two-step regression cannot rescue invalid model primitives.

## 5. Diagnostics, uncertainty and application

Report selection rates, first-stage model fit, excluded-variable justification, evidence for normality or sensitivity to alternative errors, and how outcomes differ among those observed. Extreme selection probabilities can make $\lambda$ unstable. Bootstrap methods need to respect first-stage estimation and sampling clusters. Compare selection-correction results with design-based bounds when feasible. Especially for wage gaps and labor-force transitions, distinguish selection of workers into the sample from differential returns among employed workers.

**Solved exercises.** (1) At $a=0$, $\lambda=\sqrt{2/\pi}\approx.79788$. (2) With $\rho=0$ what is the selection term? Zero, conditional on the rest of the model. (3) With $\rho=-.3$ and $\sigma_\varepsilon=5$, at $a=0$ the selected mean deviates by about $-1.1968$. (4) Does a significant estimated coefficient on $\lambda$ prove the excluded instrument is valid? No; it is not a test of exclusion and can reflect misspecification. (5) Is it correct to compute $\phi(a)/(1-\Phi(a))$ when selection is $u>-a$? No; the relevant tail has probability $\Phi(a)$.

## Further sensitivity: exclusion and distribution shape

Joint normality is a strong assumption. Heavy-tailed earnings disturbances, heteroskedastic selection shocks, or mixture populations may cause the inverse Mills term to have the wrong shape. Interacting the estimated selection correction with covariates or estimating alternative semiparametric specifications can illuminate sensitivity but is not an automatic fix. If the selection equation contains only variables in the outcome equation, identification relies heavily on the normal CDF's nonlinearity, which may yield fragile extrapolation even with large samples.

When reporting a correction, show the uncorrected and corrected coefficients, their uncertainty, and the magnitude of selection across relevant subgroups. A significant inverse Mills coefficient is neither a direct estimate of a causal program effect nor a proof of sample discrimination. For workers who never seek employment, the model may implicitly extrapolate a latent wage beyond observed market support. A scientific account should say what “potential wage” means and when such an extrapolation could be economically meaningful.


## Source-to-claim map

Heckman (1979), [*Sample Selection Bias as a Specification Error*](https://ideas.repec.org/a/ecm/emetrp/v47y1979i1p153-61.html), establishes the classic parametric correction. Rosenbaum and Rubin (1983), [propensity-score paper](https://doi.org/10.1093/biomet/70.1.41), represents a separate observed-covariate adjustment lineage and should not be confused with Heckman selection. All numeric inputs are synthetic; they do not reproduce either paper's empirical estimates. The joint-normal derivation and simple calculations have been checked in a teaching context, not accepted through external scholarly peer review.

**Connections:** [Survey attrition](survey-attrition.md) · [Inverse-probability weighting](inverse-probability-weighting.md) · [Earnings gaps](earnings-gap.md) · [Adverse selection](adverse-selection.md) · [Causal inference](causal-inference.md) · [2000 Nobel chapter](../chapters/2000.md).
