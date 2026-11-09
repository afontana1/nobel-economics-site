---
slug: semiparametric-estimation
title: "Semiparametric estimation: a finite-dimensional target with an unknown function"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2000, 2015, 2021]
---

# Semiparametric estimation: flexibility without surrendering a clear parameter

**Definition.** A semiparametric model combines a finite-dimensional target parameter with one or more unknown functions. It can avoid imposing a possibly incorrect functional form on nuisance relationships while retaining a theoretically meaningful coefficient or treatment effect. The approach is between fully specified parametric likelihoods and unrestricted nonparametric distribution estimation, but the model still needs identifying restrictions, smoothness conditions, and overlap.

## 1. The partially linear model

Consider the partially linear regression:

$$
Y_i=\theta D_i+g(X_i)+\varepsilon_i,\qquad E[\varepsilon_i\mid D_i,X_i]=0.
$$

Here $\theta$ is the target coefficient and $g$ an unknown regression function. Define $m_Y(X)=E[Y\mid X]$ and $m_D(X)=E[D\mid X]$. Subtract conditional means to remove the unknown function:

$$
Y-m_Y(X)=\theta\{D-m_D(X)\}+\varepsilon.
$$

Multiplying by $D-m_D(X)$ and taking expectations gives an identification formula if there is residual treatment variation:

$$
\theta=\frac{E[(D-m_D(X))(Y-m_Y(X))]}{E[(D-m_D(X))^2]}.
$$

This resembles the Frisch–Waugh–Lovell partialling-out logic, except the projections may be nonlinear. The denominator is a *residual-overlap* condition: if treatment is fully determined by $X$, the coefficient is not identified by this residualized moment. The mean-zero error restriction is stronger than purely predictive correlation; confounding within levels of $X$ can still violate it.

## 2. Calculated illustration with two groups

Construct four equally weighted observations. The covariate group is $X=A$ for two observations and $X=B$ for two. In group A, treatments are $D=(0,1)$ and outcomes $Y=(2,5)$; in B, $D=(0,1)$ and outcomes $Y=(10,13)$. Within each group $m_D=.5$ and outcome means are $3.5$ and $11.5$. The residualized treatments are $(-.5,.5,-.5,.5)$ and outcomes $(-1.5,1.5,-1.5,1.5)$. Their cross-product sum is $3$, squared-treatment-residual sum is $1$, and the partialled-out estimate is:

$$
\widehat\theta=3/1=3.
$$

A regression in levels with arbitrary group effects would give the same slope in this noiseless construction. If the B-group outcome intercept jumped to 100 for both its observations, the within-group coefficient would remain 3: the nuisance group effect is removed. If B treatment were always one, however, its group would provide no within-group treatment variation. This demonstrates identification after nuisance adjustment, not causal assignment validation.

## 3. Nonparametric nuisance estimation and its tradeoffs

If $X$ is high dimensional or continuous, group means become sparse. One may estimate $m_Y$ and $m_D$ by kernel smoothing, series, splines, forests, or regularized machine learning. Flexible fitting reduces functional-form bias but risks overfitting. Estimated nuisance functions enter the coefficient formula, and the resulting plug-in bias can dominate ordinary sampling error unless estimation rates and orthogonality conditions are managed carefully. Leave-one-out, sample splitting, and cross-fitting can limit overfitting dependence in appropriate circumstances.

Kernel bandwidth illustrates the tension: too large a bandwidth erases genuine nonlinear confounding; too small a bandwidth yields unstable local estimates. In high dimensions, simple kernel methods can suffer the curse of dimensionality. Parsimonious structure, overlap, domain knowledge, and prespecified tuning matter more than claiming that a model is "assumption free" because its nuisance part is flexible. Semiparametric efficiency refers to a lower variance bound within a *specified semiparametric model*, not universal efficiency across all data-generating processes.

## 4. Cross-fitting and orthogonal scores

An orthogonal score for $\theta$ takes the form:

$$
\psi(W;\theta,\eta)=\{D-m_D(X)\}[Y-m_Y(X)-\theta\{D-m_D(X)\}],
$$

where $\eta=(m_D,m_Y)$. At the true nuisance functions, small perturbations affect the expected score only at second order under the maintained model. Estimating nuisances on one portion of data and evaluating the score on another can help recover approximately normal inference under appropriate rate and complexity conditions. It is not enough to print a cross-validated prediction score: causal identification and sufficient nuisance convergence remain prerequisites.

This logic is closely related to [doubly robust estimation](doubly-robust-estimation.md) and [cross-fitting with orthogonal scores](cross-fitting-orthogonal-scores.md), but the partially linear score and the ATE efficient influence function are different objects. Calling both "double machine learning" does not make their estimands interchangeable.

## 5. Failure cases and solved exercises

**Exercise A.** For the four observations above, compute treatment residuals and the slope: denominator 1, numerator 3, so $\widehat\theta=3$. **Exercise B.** If every group has a constant treatment, the denominator is zero and the effect is not identified, even if an algorithm perfectly predicts $Y$. **Exercise C.** If $D$ is conditionally correlated with $\varepsilon$ despite controlling for $X$, partialling out cannot remove confounding. **Exercise D.** A flexible regression fits treatment almost perfectly for every observation, leaving near-zero residual variation; the resulting estimate can be unstable and its standard errors inaccurate.

**Failure case:** A sophisticated flexible estimator is interpreted causally because it includes thousands of controls. If post-treatment mediators or collider variables enter $X$, flexibility can amplify rather than repair bias. The proper conditioning set is a substantive causal question.

## Primary research and connections

Robinson (1988), [*Root-N-Consistent Semiparametric Regression*](https://ideas.repec.org/a/ecm/emetrp/v56y1988i4p931-54.html); Chernozhukov et al. (2018), [double/debiased ML](https://doi.org/10.1111/ectj.12097). Related: [generalized method of moments](generalized-method-of-moments.md), [inverse-probability weighting](inverse-probability-weighting.md), [causal DAGs](causal-directed-acyclic-graphs.md), and [2021 natural-experiments chapter](../chapters/2021.md).

**Provenance:** numeric data are constructed for teaching. Full semiparametric efficiency theory and empirical replication need specialist review; a flexible nuisance fit is not proof of identification.


## 6. What is being estimated, and under what smoothing assumptions?

A semiparametric estimator distinguishes the structural target from the nuisance functions used to isolate it. The unknown $g(X)$ in a partially linear model need not have a known polynomial form; the target is still one slope $\theta$ with a causal interpretation only if the conditional-mean restriction is credible. If $X$ includes a variable affected by treatment, residualizing it can remove part of the effect or create collider bias. Thus flexible smoothing does not eliminate the need for a causal diagram and a defensible timing argument.

Consider a local kernel estimator of $m_Y(x)=E[Y\mid X=x]$. It averages outcomes near $x$ with larger weights for nearby observations. A smaller bandwidth reduces smoothing bias under regularity conditions but uses fewer effective observations, increasing variance. A larger bandwidth pools more data but can smooth across sharp changes in the true regression. For moderate-dimensional $X$, the number of observations near a particular point may shrink rapidly as the dimension grows; researchers often use dimension reduction or structural restrictions rather than hoping more computation will solve this statistical scarcity.

In the partially linear model, the coefficient is identified by variation in $D$ remaining after projecting it on $X$. With a nearly deterministic treatment rule, the residual variance denominator is small and inference can be unreliable even if the nuisance functions are estimated nearly perfectly. This links semiparametric estimation to the broader theme of *identification strength*: the best machine-learning forecast does not create counterfactual treatment variation.

**Solved extension.** Suppose residualized data have cross-product sum 12 and squared residual-treatment sum 4, so the coefficient is 3. Doubling all residual outcome values while holding treatment residuals fixed doubles the coefficient to 6; adding a group-specific intercept to raw outcomes that is correctly removed by residualization leaves the coefficient unchanged. These checks express the moment formula's dependence on within-covariate variation, not its causal validity.

