---
slug: cross-fitting-orthogonal-scores
title: "Cross-fitting, Neyman orthogonality, and double machine learning"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2013, 2019, 2021]
---

# Cross-fitting and orthogonal scores: valid inference with flexible nuisance estimates

**Definition.** Cross-fitting divides observations into folds, fits nuisance functions on complementary training folds, and evaluates an estimating equation on observations not used to fit those nuisance functions. Neyman orthogonality describes a score whose *population expectation* changes only at second order under small nuisance perturbations at the truth. Combined with suitable convergence rates, design assumptions, and sample independence, these ideas can enable approximately root-$n$ inference for a low-dimensional causal parameter while using flexible nuisance learners.

## 1. Why a naive flexible plug-in is vulnerable

Suppose $\theta$ is the target parameter and $\eta$ is a collection of high-dimensional nuisance functions. A naive plug-in estimator solves $n^{-1}\sum_i\psi(W_i;\theta,\widehat\eta)=0$. If $\widehat\eta$ overfits outcomes, the same observation's noise can enter both the nuisance fit and the moment evaluation. Ordinary Taylor expansions contain a first-order nuisance-estimation error that can swamp $n^{-1/2}$ sampling noise. Prediction quality alone does not guarantee valid structural inference, even when a machine learning method predicts outcomes very well.

A Neyman-orthogonal moment satisfies, for sufficiently regular directions $h$:

$$
\left.\frac{\partial}{\partial t}E\big[\psi(W;\theta_0,\eta_0+th)\big]\right|_{t=0}=0.
$$

This removes the linear sensitivity to nuisance errors in the *population score*. It does not make the score indifferent to large nuisance errors or eliminate identification assumptions. A remainder often depends on products of errors, so convergence at roughly $o_p(n^{-1/4})$ for suitable nuisance norms can suffice in common two-nuisance settings, along with other empirical-process and regularity conditions. That rate is an illustration, not a theorem that applies unchanged to every score.

## 2. Cross-fitting algorithm

For $K$ folds, partition observation indices into $I_1,\ldots,I_K$. On all indices except $I_k$, estimate each needed nuisance function $\widehat\eta_{-k}$. For each $i\in I_k$, evaluate $\psi(W_i;\theta,\widehat\eta_{-k})$. Aggregate those held-out scores over all folds and solve their estimating equation:

$$
\frac1n\sum_{k=1}^K\sum_{i\in I_k}\psi(W_i;\widehat\theta,\widehat\eta_{-k})=0.
$$

Repeated cross-fitting can reduce split randomness, but folds must honor the sampling and dependence unit. If treatment is randomized by village, splitting individual residents from the same village across training and held-out folds can leak common shocks and invalidate independence arguments. Prespecified folds, random seeds, nuisance tuning, and inference variance calculations are part of reproducibility.

## 3. A worked residualization example

Take the partially linear outcome equation $Y=\theta D+g(X)+\varepsilon$. The orthogonal score uses $\eta=(m_Y(X),m_D(X))$:

$$
\psi(W;\theta,\eta)=[D-m_D(X)]\,[Y-m_Y(X)-\theta(D-m_D(X))].
$$

For a held-out observation with $D=1$, $Y=7$, predictions $m_D=.4$ and $m_Y=4$, the residualized treatment is $.6$ and outcome is 3. The score is $.6(3-.6\theta)=1.8-.36\theta$. If an entire synthetic held-out sample happened to have score sum $3.6-1.2\theta$, its zero is $\widehat\theta=3$, contingent on the stated nuisance predictions. These arithmetic examples show moment evaluation; they do not validate the underlying conditional exogeneity or variance estimates.

To see orthogonality, perturb $m_Y$ by $a(X)$ and $m_D$ by $b(X)$. Under the true conditional means the first-order effects in the population score involve terms such as $E[(D-m_D(X))a(X)]$ and $E[b(X)(Y-m_Y(X)-\theta(D-m_D(X)))]$. Conditional mean-zero properties make these terms vanish. The remaining leading bias is second order in the estimation errors. This argument breaks if the nuisance predictions target the wrong conditioning variables or if residuals have nonzero conditional means due to structural confounding.

## 4. Correct confidence intervals and difficult designs

With appropriate asymptotic linearity, estimate the score variance using the **held-out** influence contributions and divide by the squared derivative of the mean score with respect to $\theta$. If observations are clustered or serially dependent, the corresponding variance estimate and fold definition must respect dependence. A simple i.i.d. sample-variance formula can be invalid for clustered policies. Near violations of overlap, residualized treatment variation collapses, variance increases, and normal inference may not be informative even if nuisance prediction improves.

Design-aware cross-fitting is not just a computing optimization. Overfitting within treatment strata, aggressive hyperparameter search using held-out outcomes, and poor positivity can undermine coverage. If nuisance models are both badly misspecified, orthogonality only reduces local sensitivity; it does not make the estimator immune to persistent bias. Distinguish the *structural* identifying assumptions (exchangeability, timing, exclusion, interference) from the *statistical* approximation assumptions (rates, moments, dependence, sample splitting).

## 5. Exercises, failure cases, and historical attribution

**Exercise A.** With residual treatment $.5$, residual outcome 2, and candidate $\theta=3$, the score is $.5(2-1.5)=.25$. **Exercise B.** If the pooled held-out score is $2-.4\theta$, solving for zero gives $\theta=5$. **Exercise C.** If both nuisance estimation errors have magnitude $.1$, their product is $.01$, illustrating a second-order term; it is not a universal bound on statistical bias. **Exercise D.** For eight randomized schools with 50 pupils each, why may row-level random folds be problematic? They can share school shocks across training and held-out observations, so use design-aware folds and variance calculations.

**Failure case:** An algorithm achieves high out-of-sample $R^2$ by using a post-treatment covariate that is affected by policy. The causal estimand can be biased even if cross-fitting, orthogonality, and predictive accuracy are impeccable relative to the incorrect conditioning set.

**Research:** Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins (2018), [*Double/debiased machine learning for treatment and structural parameters*](https://doi.org/10.1111/ectj.12097); Chernozhukov et al. (2017), [treatment-effects application](https://doi.org/10.1257/aer.p20171038). Related: [semiparametric estimation](semiparametric-estimation.md), [doubly robust estimation](doubly-robust-estimation.md), [generalized method of moments](generalized-method-of-moments.md), [cluster robust inference](cluster-robust-inference.md), and the [2021 applied-methods chapter](../chapters/2021.md).

**Provenance:** synthetic scores only, no original estimator simulation or replication. Conditions for nuisance rates and valid cluster-adjusted DML intervals remain subject to expert review.


## 6. Scores, influence functions, and orthogonality are separate ideas

An influence function describes the first-order response of a statistical functional to small perturbations of its underlying distribution. A Neyman-orthogonal estimating score is locally insensitive, in expectation, to nuisance perturbations at the truth. Efficient influence functions often supply orthogonal scores, but an arbitrary score written with a residual does not automatically attain semiparametric efficiency. Moreover, orthogonality is defined with respect to a specified model and nuisance tangent directions; an omitted confounder can invalidate the target moment while leaving its formal derivative zero under the wrong model.

Practical cross-fitting uses the entire sample for held-out *score evaluation*, but each observation must receive nuisance predictions trained without using that observation's own outcome. In one fold, a flexible regression may learn from 80% of the data and predict the remaining 20%; cycling folds ensures all observations contribute to the final estimating equation. Nuisance tuning should itself occur inside the training data for that fold. If a researcher tunes the outcome learner using all held-out outcomes, the effective separation between training and evaluation is compromised.

For clustered designs, fold assignment should respect dependence: all individuals from a given independently sampled or randomized cluster may need to remain together. Variance estimation then aggregates influence contributions at the cluster level rather than treating students from one school as independent experiments. Cross-fitting cannot transform five randomized schools into 500 independent assignment units; it reduces overfitting dependence in nuisance estimation, not the correlation induced by sampling.

**Solved orthogonality calculation.** Suppose the residualized treatment is $.6$ and residualized outcome 3 as in the main example. At $\theta=5$, score $.6(3-.6\cdot5)=0$. If the nuisance models are each perturbed by tiny errors $.05$ and $.10$, their product is $.005$, illustrating the order of a common second-order remainder. It does not establish a numerical bias bound without specifying norms, correlations and probabilities. Inspect the estimand, identifying assumptions and score variance before accepting a polished cross-fitted result.

