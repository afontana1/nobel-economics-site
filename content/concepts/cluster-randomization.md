---
slug: cluster-randomization
title: "Cluster-randomized trials: dependence, spillovers, and design effects"
status: substantial-revision-unreviewed
related_prize_years: [2019]
revision: v3.4
---

# Cluster-randomized trials: dependence, spillovers, and design effects

## 1. Why assign groups rather than individuals?

**Cluster randomization** assigns treatment to groups—schools, villages, firms, classrooms or geographic areas—instead of independently to each person. This can match how a program is delivered, reduce contamination or allow measurement of network spillovers. The statistical danger is that hundreds of people exposed to the same school-level assignment do not provide hundreds of independent policy assignments. Their outcomes may share teachers, local shocks and social links.

The [2019 Nobel chapter](../chapters/2019.md) highlights field experiments in development economics, where delivery mechanisms frequently involve schools or communities. Moulton (1990) documented the broader pitfall of treating micro observations as independent when regressors vary only at aggregate levels. Miguel and Kremer (2004) illustrate the substantive importance of treatment externalities in school-based deworming research. See [RCT](randomized-controlled-trial.md) and [external validity](external-validity.md).

## 2. A simple intracluster model and variance inflation

Let group $g$ contain individuals $i=1,\ldots,m$ and let $Z_g$ be random assignment. Suppose the untreated outcome is $Y_{ig}(0)=\mu+u_g+e_{ig}$, where $u_g$ is a shared group shock and $e_{ig}$ an individual shock, independent of $u_g$. Then two distinct people in the same group have covariance $\mathrm{Var}(u_g)$ and intraclass correlation

$$
\rho=\frac{\mathrm{Var}(u_g)}{\mathrm{Var}(u_g)+\mathrm{Var}(e_{ig})}.
$$

With equal cluster size $m$, under simple exchangeable correlation the variance of a cluster mean is $\sigma^2[1+(m-1)\rho]/m$. Relative to treating every person as independent, the familiar **design effect** is

$$
DEFF=1+(m-1)\rho.
$$

The resulting effective-size heuristic is $n_{eff}\approx n/DEFF$. It is a planning approximation with equal cluster sizes and uncomplicated treatment allocation, not an exact universal formula. Unequal cluster sizes, cluster-size-dependent effects, stratification and heterogeneous treatment effects change the precision calculation. For few clusters, asymptotic cluster-robust standard errors can be unreliable even if many individuals are observed; finite-sample methods or randomization inference may be necessary.

## 3. Worked precision and effect examples

Suppose 40 schools with 50 students each are randomized, so the dataset has $2,000$ student outcomes. If the intraclass correlation is $\rho=0.10$, then $DEFF=1+49(0.10)=5.9$. A rough independent-observation equivalent is $2000/5.9\approx338.98$, not 2,000. If $\rho=0$, design effect is 1, but the same school treatment can still require attention to the randomization mechanism and limited cluster count. Increasing within-school sample size may add less information than adding independent schools.

Now imagine 20 treated schools average 75 points and 20 controls average 70; the assignment effect is 5 points. A simple cluster-level analysis would calculate the distribution of school means and compare them by assigned arm. It should not declare an extremely precise effect from the 2,000 pupil-level records without accounting for between-school variation. If teacher quality differs across schools, a shared shock raises the variance of a program effect even if pupils were measured with great individual precision.

A second construction compares cluster sizes. With $m=10$ and $\rho=0.1$, $DEFF=1.9$. With $m=100$ the design effect becomes $10.9$. When assignment is at cluster level, sampling extra pupils in existing schools yields diminishing gains under positive correlation, while recruiting more schools expands independent treatment variation.

## 4. Interference and the correct estimand

Individual potential outcomes may depend on the fraction of neighbors treated, not just own assignment. Let $Y_{ig}(z_g,s_{-g})$ denote an outcome under own cluster assignment and outside-cluster exposure $s_{-g}$. If all spillovers stay within clusters and treatment is assigned by cluster, a trial can estimate a **cluster-level total policy effect** even though each person's outcome depends on classmates' participation. It does not necessarily distinguish direct drug effects from reduced infection risk. If spillovers cross cluster borders, control clusters can be indirectly treated and the simple contrast estimates something different from a full-rollout effect.

Miguel and Kremer (2004) explicitly study externalities from school-based deworming. The study is an empirical example of why spillovers are part of the substantive question, not just a nuisance in standard errors. Correct clustering of standard errors **does not fix bias caused by contamination or exclusion violations**. The causal estimand must reflect the assignment saturation and exposure network.

## 5. Planning and reporting a clustered experiment

Before randomization, decide whether to form school-level blocks by baseline achievement or geography, whether cluster sizes are expected to vary, and whether cluster size is itself changed by treatment. Pre-specify whether the estimand weights schools equally or weights pupils equally: a 20-student school and a 500-student school contribute very differently under these two estimands. For each analytic choice explain why that weighting answers the policy question.

Record the complete cluster assignment list, number of clusters per arm, attrition by cluster, spillover opportunities, baseline balance and observed cluster size distribution. Avoid pseudo-replication: the number of independent assignment units is often close to the number of clusters, not the number of individuals. Use design-consistent standard errors, cluster-level estimators or randomization-based tests; for very few groups conventional large-cluster approximations may fail. Distinguish statistical significance from substantial program impact and provide cost per treated cluster as well as per person when implementation has fixed costs.

## 6. Assessment and original-source map

**Problem A.** 60 villages contain 30 households each with $\rho=0.05$. **Solution:** $DEFF=1+29(0.05)=2.45$; the heuristic effective size of 1,800 observations is about $1800/2.45=734.69$.

**Problem B.** A vaccine program is randomized by village but mosquitoes travel among villages. Does clustering standard errors by village solve contamination? **Solution:** no. Cluster-robust errors address some dependencies; contamination changes the relevant potential outcomes and the treatment contrast.

**Problem C.** Why distinguish school-weighted from student-weighted treatment effects? **Solution:** unequal school sizes can be correlated with resources or treatment impacts; the weights change the target population average.

**Research ledger:** Moulton (1990) documents dependence with aggregated regressors ([publication metadata](https://ideas.repec.org/a/tpr/restat/v72y1990i2p334-38.html)); Miguel and Kremer (2004) investigate deworming externalities ([research page and original paper route](https://emiguel.econ.berkeley.edu/research/worms-identifying-impacts-on-education-and-health-in-the-presence-of-treatment-externalities/)); Duflo, Glennerster and Kremer (2007) discuss field randomization and design choices ([Handbook chapter](https://www.sciencedirect.com/science/article/pii/S1573447107040612)). The design-effect and school-score numbers are constructed demonstrations and not reported estimates from those publications. Independent empirical replication and peer review remain pending.

**Related:** [RCT](randomized-controlled-trial.md) · [ITT](intention-to-treat.md) · [External validity](external-validity.md) · [Experimental economics](experimental-economics.md) · [2019 Nobel chapter](../chapters/2019.md).

### Cluster size as part of the intervention

Cluster size need not be pre-treatment and fixed. A school program may change enrollment by attracting new students, creating an informative denominator. If researchers weight schools according to endline enrollment, they may inadvertently give extra weight to successful treatment-induced expansion. An estimand based on the original pupils answers a different question from one about all enrolled pupils after the reform. Specify whether the target is a mean per original individual, per current individual or per school, and design enrollment tracking accordingly. Spatial spillovers and unequal cluster sizes should be modeled rather than silently absorbed into a standard-error formula.

*Provenance: educational reconstruction, Version 3.4; unreviewed.*
