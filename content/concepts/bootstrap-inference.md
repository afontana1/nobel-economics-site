---
slug: bootstrap-inference
title: "Bootstrap inference: empirical resampling and its limits"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2000, 2013, 2021]
---

# Bootstrap inference: approximating a sampling distribution by resampling

**Definition.** A nonparametric bootstrap approximates the sampling behavior of a statistic by repeatedly sampling from the empirical distribution of the observed data. It can estimate standard errors, bias, and confidence intervals without an explicit parametric distribution for every observation. Bootstrap validity still depends on the sampling design, regularity of the statistic, and whether the resampling units reproduce the actual dependence structure.

## 1. Empirical distribution as a plug-in model

For independent observations $W_1,\ldots,W_n$ from distribution $F$, the empirical distribution assigns mass $1/n$ to each recorded observation. A statistic is a functional $T(\widehat F_n)$. The ordinary pairs bootstrap draws $W_1^*,\ldots,W_n^*$ with replacement from $\widehat F_n$ and recalculates $T^*=T(\widehat F_n^*)$. Repeating $B$ times approximates the conditional distribution of $T^*-T$. The Monte Carlo bootstrap standard error is:

$$
\widehat{se}_{boot}=\sqrt{\frac{1}{B-1}\sum_{b=1}^B\left(T_b^*-\overline T^*\right)^2}.
$$

A simple percentile interval uses quantiles of $T_b^*$; a basic interval reflects quantiles around $2\widehat T$; studentized and bias-corrected methods use additional approximations. These methods are not equivalent in finite samples, and different targets require different validity arguments. A low number of replicates adds Monte Carlo error; raising $B$ reduces this computational variability but not the underlying sampling bias or invalid assumptions.

## 2. Exact miniature enumeration

For a synthetic sample $(1,3)$, the empirical distribution puts probability $1/2$ on each value. A size-two bootstrap sample has four ordered possibilities: $(1,1),(1,3),(3,1),(3,3)$ with equal probability $1/4$. Their means are $1,2,2,3$, with bootstrap mean 2 and bootstrap distribution variance:

$$
Var_*(\overline X^*)=\frac{(1-2)^2+0+0+(3-2)^2}{4}=\frac12,
$$

so the exact conditional bootstrap standard deviation is $\sqrt{1/2}\approx .7071$. The ordinary empirical sample-standard-deviation estimate for the mean with $n=2$ is $1$; bootstrap plug-in variance uses the empirical distribution with denominator $n$, explaining the difference. Neither number promises reliable 95% coverage when only two independent observations are available.

As a second example, for bootstrap coefficient replicates $1.2,1.4,1.0,1.6$, the replicate mean is $1.3$, squared deviations sum to $.20$, and the ordinary sample standard deviation across these four replicates is $\sqrt{.20/3}\approx0.2582$. Four replicates are dramatically inadequate for percentile-tail inference, even though the arithmetic of the standard error is correct.

## 3. Resample the assignment and dependence design

In a randomized controlled trial, resampling people independently may approximate an i.i.d. superpopulation estimand under certain conditions. But if assignment and outcomes are clustered by school, resample schools as clusters or use a justified design-based procedure rather than reconstructing fictitious independence. For panel data, a block bootstrap may preserve serial dependence if block length and process assumptions are appropriate; resampling individual time points destroys autocorrelation. With stratified samples, the strata and sampling weights may need to be incorporated into each replicate.

A residual bootstrap fixes covariates and resamples estimated residuals; it needs its own variance and independence conditions. A wild bootstrap perturbs residuals using mean-zero random multipliers, useful in some heteroskedastic settings. A wild-cluster bootstrap acts at cluster level. These are *different algorithms* with different guarantees; simply calling any of them "bootstrap" is insufficient for reproducible inference.

## 4. When ordinary bootstrap fails

Non-smooth estimators and boundary parameters can defeat naive resampling. The maximum of a distribution with a finite endpoint, a weak-IV ratio with a near-zero denominator, and a parameter selected by an irregular threshold may have sampling laws that the ordinary $n$-out-of-$n$ bootstrap fails to mimic. Fixed-dimensional sample quantiles often behave well under positive smooth densities at the quantile, but that does not imply all quantile or extreme-value settings are safe. Researchers may need subsampling, $m$-out-of-$n$ procedures, analytic identification-robust methods, or specialized resampling calibrated to the problem.

The bootstrap cannot identify a causal effect without an identifying design. If a regression's treatment variable is confounded, resampling it one million times produces an exquisitely estimated distribution around a potentially biased target. Nor do bootstrap confidence intervals validate exclusion restrictions, common trends, no interference, or nonresponse assumptions.

## 5. Worked exercises, workflow, and evidence

**Exercise A.** With $B=5$ bootstrap estimates $(2,3,2,4,4)$, mean 3 and squared deviation sum 4, the bootstrap SE is $\sqrt{4/4}=1$. **Exercise B.** If a sample contains 10 villages with 100 participants each and villages were randomized to treatment, which resampling unit is defensible? The village, not an isolated resident, subject to the intended inference. **Exercise C.** Why can 10,000 bootstrap replications leave first-stage identification unresolved? They resample an almost-zero denominator rather than provide new instrument relevance. **Exercise D.** State the difference between a percentile interval and an identified set: a percentile interval estimates sampling uncertainty for an identified statistical target under its regularity assumptions; a partial identified set encodes population ambiguity under maintained restrictions.

**Practical checklist:** freeze target and sample restrictions; document random seeds, number of replicates, rejected or nonconvergent fits, whether nuisance models are re-estimated in every draw, resampling unit, and treatment-assignment scheme. Quantify Monte Carlo precision of tails when needed. Compare resampling results to sandwich or randomization-based inference and explain substantive discrepancies rather than choosing the narrowest interval.

**Sources:** Efron (1979), [original bootstrap article](https://doi.org/10.1214/aos/1176344552); Cameron and Miller (2015), [clustered inference and resampling discussion](https://doi.org/10.3368/jhr.50.2.317). Related: [cluster-robust inference](cluster-robust-inference.md), [randomized controlled trials](randomized-controlled-trial.md), [partial identification](partial-identification.md), [weak instruments](weak-instruments.md), and [2021 Nobel chapter](../chapters/2021.md).

**Provenance:** all small numerical examples are exactly enumerable synthetic constructions. This entry does not certify resampling validity for any original dataset or empirical estimate.


## 6. Bootstrap algorithms are hypotheses about sampling

A bootstrap replicate is not an additional real observation; it is a hypothetical draw under an estimated sampling model. In the ordinary pairs bootstrap that model is the empirical distribution of independent observations. In the residual bootstrap, the model fixes covariates and resamples regression residuals, which can fail under heteroskedasticity unless adapted. A parametric bootstrap instead simulates from a fitted distribution and inherits the parametric model's assumptions. Every algorithm should specify exactly what is held fixed and what is resampled.

The distinction between sampling and randomization distributions matters. In a randomized experiment with a fixed set of eligible units, assignment randomness can provide exact or design-based tests of sharp null hypotheses. Resampling units with replacement is not the same operation as enumerating treatment assignments. A permutation test that ignores the original blocked or cluster randomization can be invalid even when it has the superficially appealing label "nonparametric." For a cluster-assigned policy with only a few clusters, a carefully specified randomization test may be more informative than an ordinary row bootstrap.

Bootstrap confidence-interval methods solve different approximation problems. The percentile method takes quantiles directly from bootstrap estimates and is invariant under monotone parameter transformations, but may have coverage issues from bias and skewness. A studentized method attempts to estimate the distribution of an approximately pivotal standardized statistic and may require nested variance estimation. The bias-corrected and accelerated approach modifies quantile locations based on estimated bias and acceleration; numerical complexity is not automatically greater validity for a nonsmooth estimator.

**Solved enumeration extension.** The $(1,3)$ sample yields bootstrap sample means $(1,2,2,3)$ as shown. The percentile endpoints at nominal 2.5% and 97.5% would be drawn from an extremely discrete distribution with only four outcomes and cannot approximate genuine tail coverage well. Increasing $B$ to one million would merely estimate this four-point bootstrap distribution more precisely. Only adding actual sample information or justified modeling assumptions could address its fundamental thinness.

