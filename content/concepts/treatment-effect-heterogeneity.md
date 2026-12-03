---
slug: treatment-effect-heterogeneity
title: "Heterogeneous treatment effects, targets, and subgroup inference"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2021, 2019, 2015]
---

# Treatment-effect heterogeneity: who gains and by how much?

**Definition.** Treatment-effect heterogeneity means the causal impact of an intervention varies with individual characteristics, exposure intensity, location or time. Even an internally valid average treatment effect can be misleading for policy targeting if some groups gain greatly and others are harmed. But finding different subgroup means is not automatically evidence of different causal effects; those contrasts need an identified comparison within each group and appropriately adjusted uncertainty. This concept links causal design, program evaluation, welfare and machine-learning prediction.

## 1. Target parameters and decomposition

Let $Y(1)$ and $Y(0)$ be potential outcomes, $X$ pre-treatment covariates, and $\tau(X)=E[Y(1)-Y(0)\mid X]$ the conditional average treatment effect (CATE). The population ATE is an average of CATEs:

$$
ATE=E[Y(1)-Y(0)]=E_X[\tau(X)].
$$

An ATT or a local average treatment effect is averaged over a **different population**. A program that has positive effect for eligible volunteers can have a negative effect for marginally induced participants; there is no contradiction. The observed outcome distribution usually cannot identify the full distribution of individual $Y_i(1)-Y_i(0)$ because the two potential outcomes for each person are never jointly observed. CATE is an average of individual effects within covariate strata; it is not the effect of a particular named individual.

## 2. How randomization identifies conditional effects

If randomized assignment $D$ is independent of both potential outcomes within $X$ and overlap holds, then:

$$
\tau(x)=E[Y\mid D=1,X=x]-E[Y\mid D=0,X=x].
$$

For an observational study, this equality requires conditional ignorability and positivity, not just a flexible regression. The outcome-model approach uses $m_d(x)=E[Y\mid D=d,X=x]$, giving $\tau(x)=m_1(x)-m_0(x)$. Inverse-probability weighting instead models $e(x)=P(D=1\mid X=x)$. Doubly robust influence-function scores combine the two and may protect consistency when one nuisance model is correctly specified under the required identification, regularity and cross-fitting conditions. Machine-learning flexibility can improve nuisance prediction; it cannot repair unmeasured confounding.

## 3. Two numerical examples with distinct estimands

**Example A, equal randomized strata.** Among 100 urban participants the causal effect is +8 points, and among 300 rural participants it is +2 points. The eligible-population ATE is $(100\times8+300\times2)/400=3.5$ points. A report averaging the two stratum effects equally would produce 5 points and implicitly target a population with half urban residents. Target-population weights must be specified rather than borrowed unconsciously from sample sizes.

**Example B, targeting with costs.** Suppose training yields mean benefit 10 for group A (40% of applicants), zero for group B (60%), and costs 4 per person. Treating everyone gives average net benefit $.4(10)+.6(0)-4=0$; serving only A gives net benefit $10-4=6$ per treated person before administrative targeting costs. But group membership may be measured imperfectly, and a score trained on the same data will often exaggerate apparent gains. Evaluate targeting rules on held-out data and include opportunity costs, effects on displaced workers, and equity constraints. Ranking people by predicted baseline outcomes is *not* necessarily the same as ranking them by predicted treatment gains.

## 4. Dynamic and distributional heterogeneity

Effects may vary by exposure duration. Event-study estimands $ATT(g,t)$ separate treatment cohort from calendar time and event horizon. Pooling them with negative or implicit regression weights can create misleading aggregate coefficients. An effect on mean earnings need not describe effects on the median, the lower tail or the probability of unemployment; quantile treatment effects require their own assumptions and interpretations. Comparing treated and untreated outcome quantiles does **not** identify quantiles of individual causal effects. Distributional analysis can evaluate hardship reduction, risk and inequality even when mean outcomes barely move.

An additional identification difficulty arises when outcomes are defined only for surviving or employed people. A pay raise among workers observed in both periods is a contrast for a selected group. If the program changes who works, the wage distribution of observed workers is not the distribution of potential wages among all eligible participants. Selection adjustment or partial identification is needed before labeling the contrast a causal wage effect.

## 5. Why subgroup hunting fails

If an analyst searches 100 subgroups, some differences will appear large by chance. Reporting only the largest treatment-control contrast produces selection bias in the *reported evidence*, even with genuine random assignment. Prespecify key effect modifiers, publish the full family of comparisons, use multiplicity adjustments or honest sample splitting, and provide confidence intervals. Cross-fitting for causal forests uses separate observations for splitting and estimation to reduce overfit; the output still depends on overlap, data quality and correct identifying assumptions. Small subgroups may have unreliable estimates despite very accurate predictions of ordinary outcomes.

**Failure case.** Suppose an observational survey shows training participants with low education earning 15 more than untreated low-education workers, while the high-education gap is 3. If more motivated low-education workers self-select into training, the 15-point contrast may be entirely selection bias. Stratification on education does not establish ignorability within each education group. The correct report distinguishes an association from a CATE and specifies which unobserved factors could invalidate the comparison.

## 6. Evaluation and exercises

A complete study should disclose target population, units and treatment versions, the covariates used for effect modification, within-stratum overlap, group sample sizes, clustering, missing outcomes and sensitivity to multiple testing. Report whether heterogeneity was prespecified or discovered and how targeting would change costs and equilibrium behavior. A treatment with large gains for one subgroup could create externalities for others; private CATE and social net benefit are not synonyms.

**Solved problem 1.** A population contains 20% of type A with effect 12 and 80% of type B with effect $-1$. ATE is $.2(12)+.8(-1)=1.6$ units. **Solution:** targeting A only might improve average benefit per recipient but may require costly identification. **Problem 2.** If A and B share the same observed untreated outcome distribution, are individual effects identified? **Solution:** no; without joint potential-outcome observations or stronger structure the distribution of $Y(1)-Y(0)$ is not identified. **Problem 3.** Why might an event-study average at horizon 5 differ from horizon 1 even if within-cohort effects never change? **Solution:** the set of cohorts contributing at each horizon may differ.

## Further discussion: policy learning versus personalized prediction

A model trained to predict $Y$ in untreated data tells policymakers who is likely to have good outcomes without a program; it does not reveal who benefits from it. Estimating $\tau(x)$ requires treatment variation within relevant covariate strata and careful separation of training, nuisance estimation and evaluation. If strata are chosen after examining estimated treatment effects, apparent top-benefit groups may be statistical winners selected from noise. An honest targeting evaluation should compare the learned decision rule with a prespecified benchmark on independent data, with uncertainty for the net welfare improvement.

Fairness is not automatically satisfied by maximizing average predicted effect. A policy could disproportionately exclude an underserved subgroup if recorded covariates proxy for historical disadvantage or if the model extrapolates poorly where data are scarce. Report benefits and harms, not merely aggregate gains, and consider alternative policy constraints explicitly. When spillovers affect outcomes, the effect of treating one individual depends on how many other people are also treated; a static individual CATE is not a complete scale-up parameter.


## Source-to-claim map

Rosenbaum and Rubin (1983) set out propensity-score adjustment under selection on observables: [Biometrika record](https://doi.org/10.1093/biomet/70.1.41). Athey, Tibshirani and Wager (2019) develop generalized random forests for heterogeneous moment estimation: [Annals of Statistics record](https://doi.org/10.1214/18-AOS1709). Callaway and Sant'Anna (2021) analyze dynamic heterogeneous group-time effects: [journal record](https://doi.org/10.1016/j.jeconom.2020.12.001). The hypothetical strata are **synthetic**. This article does not reproduce machine-learning convergence proofs or empirical case studies, and none of its examples have received scholarly peer review.

**Related:** [External validity](external-validity.md) · [Event-study design](event-study-design.md) · [Inverse-probability weighting](inverse-probability-weighting.md) · [Earnings gaps](earnings-gap.md) · [2019 Nobel chapter](../chapters/2019.md) · [2021 Nobel chapter](../chapters/2021.md).
