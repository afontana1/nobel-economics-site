---
slug: difference-in-differences
title: "Difference-in-differences: counterfactual trends and dynamic policy effects"
status: substantial-revision-unreviewed
related_prize_years: [2021]
revision: v3.4
---

# Difference-in-differences: counterfactual trends and dynamic policy effects

## 1. Economic question, estimand, and historical research

**Difference-in-differences (DiD)** estimates a change induced by a policy by comparing changes in exposed and unexposed groups. It is not a procedure for proving that similar-looking groups would have followed similar trends. The critical counterfactual is the *change that the treated group would have experienced without the policy*. A baseline difference in levels is permitted; a baseline difference in the **untreated change** is not permitted in the elementary design. The distinction connects to [potential outcomes and causal inference](causal-inference.md), [natural experiments](natural-experiment.md), and the [2021 Nobel chapter](../chapters/2021.md).

A well-known application is Card and Krueger's 1994 minimum-wage study, comparing employment changes at fast-food restaurants in New Jersey and Pennsylvania. The study's actual data and interpretation have generated further analysis and debate; no numbers invented below should be confused with its empirical estimates. Later research by Abadie (2005) addresses conditional parallel trends. Goodman-Bacon (2021) analyzes staggered timing in two-way fixed effects; Callaway and Sant'Anna (2021) develop group-time treatment effects with alternative estimators.

## 2. Identification from potential outcomes

Let $G_i\in\{0,1\}$ indicate the group that receives treatment at $t=1$, with $D_{i0}=0$ for both groups and $D_{i1}=G_i$. Write $Y_{it}(d)$ for a potential outcome when the period-specific treatment is $d$. Define the treatment effect on the treated in the post period as

$$
ATT_1=E[Y_{i1}(1)-Y_{i1}(0)\mid G_i=1].
$$

No anticipation implies observed pre-period outcomes equal $Y_{i0}(0)$. **Parallel trends in untreated potential outcomes** is

$$
E[Y_{i1}(0)-Y_{i0}(0)\mid G=1]
=E[Y_{i1}(0)-Y_{i0}(0)\mid G=0].
$$

Add and subtract the treated group's unobserved $E[Y_{i1}(0)\mid G=1]$ and apply this restriction. The observed change among treated units equals $ATT_1$ plus the counterfactual untreated change. The comparison group's observed change identifies that second part, giving

$$
ATT_1=\{E[Y_1-Y_0\mid G=1]\}-\{E[Y_1-Y_0\mid G=0]\}.
$$

This identity additionally needs consistent measurement of treatment and outcomes, stable group definitions, no differential spillovers that change comparison outcomes, and the relevant no-anticipation condition. It does **not** require equal starting levels or a constant individual effect. If group composition changes because of migration or firm exits, one must specify whether the estimand refers to a fixed panel or successive populations.

## 3. Solved synthetic comparison and a decisive failure

Imagine 100 treated shops average 40 worker-hours before a rule and 50 afterward, while 100 comparison shops average 30 and 36. The treated change is $10$, the comparison change is $6$, so the DiD is $10-6=4$ worker-hours per shop. An additive model $Y_{it}=\alpha_i+\lambda_t+\tau G_i1[t=1]+u_{it}$ yields $\tau=4$ in these constructed cell means. The common time effect absorbs an economy-wide rise; fixed group effects absorb permanent baseline gaps.

**Counterexample:** suppose treated shops' untreated outcomes would instead have increased by 9 because a regional employer was expanding, while the comparison area's untreated increase was 6. If actual treatment adds only 1 hour, the observed treated change is 10 and DiD again returns 4. The true ATT is **1**, and the bias is $9-6=3$. Repeating the arithmetic exposes the core weakness: a precise DiD estimate can be causally wrong even with a large sample. A pre-trend graph can reveal some violations but cannot prove post-period parallel trends; an unobserved shock exactly at policy implementation may escape pre-tests.

A second constructed scenario has changes of $+6$ in both groups, producing a DiD of zero. That does not establish no impact if controls themselves gain $+2$ from spillovers; treated units might have gained $+2$ as well. Define the *exposure mapping* before estimating the effect.

## 4. Multiple periods, event studies, and staggered adoption

With repeated observations, dynamic effects can be reported relative to an omitted pre-period. Define cohort $g$ by its first treatment date and $ATT(g,t)=E[Y_t(1)-Y_t(0)\mid G=g]$ for $t\ge g$, under a policy-specific definition of treatment history. Use never-treated or **not-yet-treated** controls when justified; already-treated groups can be invalid controls for later cohorts when effects evolve. The familiar two-way fixed-effects regression may average heterogeneous cohort and calendar-time effects with problematic implicit weights. It is not automatically the desired average of $ATT(g,t)$.

An event-study display of coefficients at event times $-3,-2,-1,0,+1,+2$ should state the omitted reference period. Consider deliberately invented relative effects $(0,0,\mathrm{reference},2,4,5)$. This pattern illustrates dynamic adoption but is not evidence of a real treatment's impact. Pre-event estimates close to zero do not establish the counterfactual restriction without power and substantive reasoning. Simultaneous uncertainty bands are more informative than a sequence of unadjusted individual significance tests.

Conditional DiD instead assumes parallel untreated trends conditional on pre-treatment $X$. Such designs require overlap and justified covariate selection; conditioning on variables affected by policy can induce bias. Inverse-probability weighting can reweight controls toward treated pre-treatment characteristics, but large weights expose poor overlap. Doubly robust approaches combine outcome models with treatment models under their specific identifying conditions; neither method compensates for an absent control group exposed to the same shock.

## 5. Inference, credibility, and empirical protocol

Choose an outcome unit and treatment-assignment unit separately. A policy enacted by state is not independently assigned to thousands of firms: standard errors should account for state-level correlated shocks, with methods suitable for the number of clusters. Serially correlated outcomes make naive unit-period standard errors particularly untrustworthy. Report the number of independently treated policy units, not merely the number of rows.

Pre-specify treatment dates, primary outcomes, meaningful effect sizes, composition restrictions and attrition rules. Plot outcomes in *levels and changes* and estimate plausible placebo dates, while stating why placebo comparisons could or could not detect the relevant violation. Test sensitivity to region-specific trends only if such trends are substantively credible: adding flexible trends after viewing the answer can erase genuine policy effects. For staggered treatment, provide group-time estimates and explicit aggregation weights. Substantive mechanisms and complementary data can support or contradict the parallel-trends story but should not be mistaken for its proof.

The design usually estimates a local effect for particular jurisdictions and dates. Converting it into a nationwide equilibrium prediction requires reasoning about general-equilibrium displacement, prices, enforcement, and policy scale. A policy can change workers' hours, turnover and business entry differently; selecting only surviving establishments can change the population being measured.

## 6. Worked exercises and reading map

**Exercise A.** Treated outcome is $14\to20$; comparison outcome is $12\to16$. **Solution:** $\widehat{ATT}=(20-14)-(16-12)=2$. If the untreated treated-group trend were 5 rather than 4, the true effect would be 1, and DiD bias would be 1.

**Exercise B.** Two cohorts start treatment in 2010 and 2012. Can the 2010 cohort automatically act as an untreated comparison in 2013? **Solution:** no. It may have evolving treatment effects; the relevant untreated counterfactual for 2012 adopters is not the observed treated 2010 cohort.

**Exercise C.** A state-level reform is applied to 10 states with 10,000 workers observed per state. Is there effectively a sample of 100,000 independently assigned reforms? **Solution:** no. Policy variation is at state level, and dependence and small-cluster inference must be considered.

**Source-to-claim map:** The two-period comparison has the identification logic of classical DiD; Card and Krueger (1994) is a real policy application, not the source of the invented examples ([NBER record](https://www.nber.org/papers/w4509)). Abadie (2005) discusses conditional trends ([published paper](https://economics.mit.edu/sites/default/files/publications/Semiparametric.pdf)). Goodman-Bacon (2021) establishes the timing-comparison decomposition ([journal record](https://doi.org/10.1016/j.jeconom.2021.03.014)); Callaway and Sant'Anna (2021) develop group-time estimands ([journal record](https://doi.org/10.1016/j.jeconom.2020.12.001)). These links support attribution and substantive scope; full proof verification, study replication, and original-data auditing remain outstanding.

**Connected:** [Causal inference](causal-inference.md) · [External validity](external-validity.md) · [Natural experiment](natural-experiment.md) · [Cluster randomization](cluster-randomization.md) · [2021 laureates](../chapters/2021.md).

*Provenance: independent educational reconstruction, Version 3.4; all arithmetic examples synthetic; not peer reviewed.*
