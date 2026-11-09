---
slug: cluster-robust-inference
title: "Cluster-robust inference: correlated outcomes and effective sample size"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2019, 2021, 2023]
---

# Cluster-robust inference: why a thousand observations may be only twenty experiments

**Definition.** Cluster-robust inference allows arbitrary error correlation within predesignated groups while relying on sufficient independence (or explicitly modeled dependence) across groups. The central object is the number and structure of independent groups, not merely the count of individuals. It is especially important when treatment varies at school, village, firm, district, or state level and outcomes share common shocks.

## 1. Regression score aggregation by cluster

With $G$ clusters and OLS residuals $\widehat u_g$ for observations in cluster $g$, define $X_g$ as its design matrix and $s_g=X_g'\widehat u_g$ as the cluster score. The cluster-robust sandwich is:

$$
\widehat V_{CR0}=(X'X)^{-1}\left(\sum_{g=1}^G s_gs_g'\right)(X'X)^{-1}.
$$

Unlike HC0, this preserves cross-products between errors of two individuals in the same group. It generally requires many independent clusters for normal approximations, and the cluster definition must match the dependence and assignment processes. Small-sample corrections such as $G/(G-1)$ or degree-of-freedom adjustments do not automatically solve few-cluster problems.

With state-year panel data, for example, clustering at the state level can accommodate arbitrary within-state dependence across years. Clustering at the individual-year level while ignoring shared state shocks is usually inadequate if treatment or policy varies by state. Multiway clustering can address dependence along more than one dimension under suitable independence-overlap conditions, but one cannot simply add two separate standard errors.

## 2. A design-effect calculation

For equal-sized clusters with $m$ members and intraclass correlation $\rho$, a simplified exchangeable-error design effect is:

$$
DEFF=1+(m-1)\rho,\qquad n_{eff}\approx\frac{Gm}{DEFF}.
$$

This approximation is for an exchangeable mean-design setting, not a universal effective sample size for regression with covariates. Take 20 villages with 50 sampled people each and intraclass correlation $.10$. Then $DEFF=1+49(.10)=5.9$, so 1,000 observed people contain mean-estimation precision analogous to roughly $1000/5.9\approx169.49$ independent people under this model. Crucially, identifying policy effects when policy is village-assigned may still be limited primarily by the **20 randomized villages** rather than by 169 independent pseudo-people.

A second simple case has two participants per group and $\rho=.4$. Then $DEFF=1.4$; a nominal 140 observations correspond to 100 independent units for the cluster-mean variance approximation. Negative intraclass correlations are mathematically possible, and clustered standard errors need not always exceed HC standard errors in a particular realized dataset.

## 3. What determines a valid cluster definition?

Use the level of treatment assignment or persistent common shocks as a starting point. If labor-market shocks span counties within states, county clustering can miss state-wide dependence; state clustering may be more defensible. If researchers select school locations randomly but select students within each school, school is often the design unit. For randomization inference, permute assignments at the level assignments were actually randomized, subject to the recorded scheme. Do not permute individual children across whole classrooms if the intervention was randomized by classroom.

A short panel with only ten states is a difficult setting: asymptotic CR0 can over-reject. Wild-cluster bootstrap and randomization inference may help under their own assumptions, but are not guaranteed solutions, particularly with a few treated groups or leverage imbalances. Cluster size heterogeneity and regressor leverage can materially change accuracy. Disclose the number of clusters, number treated, cluster sizes, design strata, and sensitivity to plausible dependence dimensions.

## 4. Common interpretations and failures

If a policy is assigned to 25 districts, counting 75,000 students does not create 75,000 independent policy experiments. The dependent observations can still help estimate district-level averages and heterogeneous effects but not support fictitious assignment randomness. A second danger is changing cluster definitions after seeing significance. Sensitivity analysis is valuable when substantively motivated and prespecified; it becomes specification search when reported only if favorable.

A third danger is *cross-cluster interference*. If treated districts change jobs or prices in neighboring districts, even independent cluster errors may not imply that the treatment-effect estimand is well defined under conventional no-interference assumptions. Estimating a cluster-robust variance does not cure spillovers; that requires a revised exposure model.

## 5. Worked exercises and research

**Exercise A.** Compute design effect for $m=25$, $\rho=.2$: $1+24(.2)=5.8$. **Exercise B.** With 30 clusters of 25 participants and the preceding effect, approximate effective sample size is $750/5.8=129.31$ under the exchangeable mean model. **Exercise C.** Twenty villages are randomized, ten to treatment. Explain why a conventional $t_{998}$ reference with 1,000 villagers is not justified merely by sample size. The number of independent assignment units is 20. **Exercise D.** If outcomes share cross-state regional shocks, state clustering may not account for that cross-state dependence. A spatial or higher-level design may be required.

**Failure case:** A state-level policy panel uses individual robust SEs, leading to a narrow confidence interval. Clustering may widen it considerably, but the point estimate can also be causally biased by differential state trends. Inference and identification are separate problems.

**Key source:** Cameron and Miller (2015), [*A Practitioner's Guide to Cluster-Robust Inference*](https://doi.org/10.3368/jhr.50.2.317); Bertrand, Duflo and Mullainathan (2004), [DiD serial-correlation research](https://doi.org/10.1162/003355304772839588). Continue to [cluster randomization](cluster-randomization.md), [difference in differences](difference-in-differences.md), [heteroskedasticity-robust inference](heteroskedasticity-robust-inference.md), and [2019 field experiments](../chapters/2019.md).

**Scope:** Numerical cases are constructed. Real panel error structures, wild-bootstrap validity and finite-cluster correction guarantees are not independently verified for a particular dataset.


## 6. Dependence structures and the effective number of policy contrasts

A design with many clusters but only a few treated clusters can be difficult even when cluster-robust variance calculations are mechanically feasible. The treatment score is concentrated in a small number of groups, so the distribution of the estimator may be skewed or heavy-tailed in ways a normal approximation does not capture. Similarly, a single enormous cluster may dominate the covariance sum. Report treated and control cluster counts, size distributions, and influential groups instead of quoting only total $G$.

The most defensible clustering dimension follows from the mechanism generating correlated errors and treatment variation. A village-level randomized encouragement with shared village shocks calls for village-aware inference, but there may also be geographical spillovers across nearby villages. A corporate policy that affects every employee at headquarters and regional offices may require firm clustering even if survey staff sampled workers at separate offices. Cross-cutting dependence (for example, firm and year) can require multiway or modeled correlation structures; two unrelated partitions do not automatically justify a two-way correction.

Cluster-randomized trials can sometimes use an analysis based on cluster-level average outcomes and the actual randomization distribution. That approach may make the independent assignment unit transparent, at the cost of potentially losing precision if cluster sizes differ or covariates are handled poorly. Individual-level regression with cluster-robust inference often remains appropriate under the design assumptions, but it should identify whether the estimand weights individuals equally or weights clusters equally. Those are different policy averages when cluster sizes vary.

**Solved weighting exercise.** A program has two districts, the first with 100 students and effect 2, the second with 900 students and effect 4. The average across districts is $(2+4)/2=3$, while the student-weighted mean is $(100\cdot2+900\cdot4)/1000=3.8$. Neither answer is universally correct; the target population and sampling scheme decide. Choosing cluster weights after seeing results changes the estimand as well as potentially its apparent precision.

