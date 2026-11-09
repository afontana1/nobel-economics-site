---
slug: multidimensional-poverty-measurement
title: "Multidimensional poverty: identification, weighted deprivations and aggregation"
related_prize_years: [1998, 2019]
status: v4.4-new-substantive-first-pass-unreviewed
revision: v4.4
---

# Multidimensional poverty: identification, weighted deprivations and aggregation

**Definition.** Multidimensional poverty measures identify and aggregate shortfalls across several relevant dimensions—such as education, health and living standards—rather than relying on a single income cutoff. The method requires normative choices about indicators, deprivation thresholds, weights, the cross-dimensional poverty threshold, and treatment of missing data. An index measures the dimensions it operationalizes; it is not a full measurement of each person's freedom or a proof that any one program works.

## Research lineage and why one dimension is insufficient

Sen's [capability approach](capability-approach.md) motivates attention to substantive opportunities and achievements, though it does not prescribe one universally correct composite score. Alkire and Foster's [2011 paper](https://doi.org/10.1016/j.jpubeco.2010.11.006) formalized a counting-based identification procedure and an aggregation family designed to accommodate overlapping deprivations. This is distinct from [Foster–Greer–Thorbecke income poverty measures](poverty-gap-index.md), which use an income or consumption threshold and the depth of monetary shortfall. The [1998 chapter](../chapters/1998.md) discusses broader deprivation, while the [2019 chapter](../chapters/2019.md) addresses how to evaluate antipoverty programs causally.

## Two-stage identification

Let $g_{ij}=1$ when person $i$ is deprived in dimension $j$ according to dimension-specific cutoff $z_j$, and zero otherwise. Choose normative weights $w_j>0$ summing to one. Compute each person's weighted deprivation score $c_i=\sum_j w_jg_{ij}$. Choose a poverty cutoff $k\in(0,1]$; classify the person as multidimensionally poor when $c_i\ge k$. The *censored deprivation score* is $c_i(k)=c_i\mathbf 1\{c_i\ge k\}$.

$$
 H=\frac1n\sum_i\mathbf 1\{c_i\ge k\},\qquad A=\frac{\sum_i c_i(k)}{\sum_i\mathbf 1\{c_i\ge k\}},\qquad M_0=H A=\frac1n\sum_i c_i(k).
$$

The intensity $A$ is defined only when at least one person is identified as poor; when no one is poor, set $M_0=0$ and report $A$ as not applicable. The weighted adjusted headcount $M_0$ lies in $[0,1]$ under the stated normalization. It can fall when either the fraction identified as poor or the average intensity among them falls, though interpreting a change requires the underlying dimension data and threshold choices.

## Full numerical example

Consider three equally weighted dimensions: inadequate schooling (S), inadequate health (H) and inadequate housing (D). Four people have deprivation vectors:

- **A:** $(1,1,0)$, hence $c_A=2/3$.
- **B:** $(1,0,0)$, hence $c_B=1/3$.
- **C:** $(0,1,1)$, hence $c_C=2/3$.
- **D:** $(0,0,0)$, hence $c_D=0$.

At $k=2/3$, only A and C are identified as poor. The incidence is $H=2/4=0.5$, intensity $A=(2/3+2/3)/2=2/3$, and

$$
 M_0=0.5\left(\frac23\right)=\frac13\approx0.3333.
$$

Now suppose B also develops a housing deprivation, so B's vector becomes $(1,0,1)$ and score $2/3$. Three people are poor, $H=0.75$, their average intensity stays $2/3$, and $M_0=0.50$. The index rises by $1/6$. This is a hypothetical measurement exercise, not evidence about a real community. If B instead gains one additional deprivation but still remains below $k$, $M_0$ may not change; that is a **censoring property** that should be discussed transparently.

## Threshold and weight sensitivity

Recalculate the original table at $k=1/3$. A, B and C count as poor, so $H=0.75$, total censored score is $2/3+1/3+2/3=5/3$, $A=(5/3)/3=5/9$, and $M_0=5/12\approx0.4167$. The change from $1/3$ to $5/12$ occurs without any real change in deprivation: the normative cutoff alone moved. Weighting health at 50% instead of one third could reorder the severity of individuals' deprivation. Published indexes should show sensitivity to reasonable values of $k$, cutoffs and weights and explain why those values were selected.

## Subgroup and dimensional decomposition

Because $M_0$ is an average of censored scores, it can be decomposed across population subgroups using population shares, under a consistent indicator and cutoff system. For groups $g$ with population shares $n_g/n$,

$$
 M_0=\sum_g\frac{n_g}{n}M_{0,g}.
$$

An analogous decomposition across weighted dimensions quantifies each dimension's contribution to censored weighted deprivation. These contributions are **accounting decompositions**, not causal estimates of what would happen if one dimension were improved. Interventions can have spillovers (education improving later health, or poor housing worsening illness) that a static decomposition does not capture.

## Measuring poverty rather than simply ranking scores

Data quality matters acutely: missed household members, inaccessible survey questions, health measurement error and differences in educational opportunity can change classifications. Household-level indicators assigned to all members may conceal intrahousehold inequality. Defining a household as deprived because its toilet is inadequate does not mean every member experiences the same constraint; age- and gender-specific indicators require thought. Missing observations should be audited rather than set automatically to 'not deprived.' For some populations, administrative data can improve coverage but introduce selection and privacy risks.

One dimensional score can hide crises in a minority subgroup. Report each indicator's distribution, the joint pattern of deprivations and uncertainty bounds, not just $M_0$. The measure may be useful for tracking and targeting, but the cutoff can create incentives to shift resources toward households nearest the threshold while leaving the worst deprived behind. Comparing regions requires common definitions and attention to local relevance of indicators.

## Policy interpretation and causal inference

A decline in the index after a program is not proof that the program caused it. Economic growth, migration, demographic change and data revisions can affect measured deprivation. Credible impact evaluation may use randomized allocation, event studies or carefully constructed counterfactuals, with measurement harmonized across treatment arms. Programs can improve one indicator while worsening agency or privacy; the index should be supplemented with rights-based and qualitative evidence. Compare [cost–benefit analysis](cost-benefit-analysis.md), [entitlement approach](entitlement-approach.md) and [gini coefficient](gini-coefficient.md).

## Decomposition and sensitivity are not optional extras

Suppose a district's adjusted headcount falls after a housing program while childhood malnutrition worsens. The aggregate $M_0$ may improve because the weight and prevalence of housing deprivation dominate the index. A careful report disaggregates deprivation by dimension and population subgroup and audits whether any group deteriorated. Changing deprivation cutoffs between periods can induce an artificial trend; if a school-attainment threshold is raised mid-series, recompute both years using a common definition before attributing changes to poverty dynamics.

A serious sensitivity analysis varies $k$, indicator weights, treatment of missing observations and whether indicators apply to individuals or households. It also examines correlations among deprivations, since improving one dimension can reduce another's risk over time. The accounting decomposition $M_0=HA$ is exact by definition, but it does not show whether health deprivation causes income deprivation or vice versa. Policy design requires a separate causal model and evidence. The capability approach provides a normative motivation for looking beyond cash income; it does not settle which measurable threshold, list or weight should govern every location.

## Exercises with complete solutions

**1. Count at another cutoff.** In the original four-person example use $k=1/3$. **Solution:** poor are A, B, C, so $H=0.75$, $A=5/9$, $M_0=5/12$.

**2. One repair.** At $k=2/3$, remove C's housing deprivation but leave health deprivation. **Solution:** C becomes nonpoor ($c_C=1/3$); only A is poor. Then $H=0.25$, $A=2/3$, $M_0=1/6$.

**3. Interpretation.** A food subsidy lowers the deprivation score of a group already below $k$, but $M_0$ is unchanged. **Solution:** this is consistent with censoring; measure actual nutritional outcomes separately rather than assuming no benefit.

## Source-by-claim map

- Alkire and Foster, [*Counting and Multidimensional Poverty Measurement* (2011)](https://doi.org/10.1016/j.jpubeco.2010.11.006): identification with two types of cutoffs and adjusted aggregation.
- Sen, [*Poverty and Famines*](https://doi.org/10.1093/0198284632.001.0001): deprivation and entitlements, not this particular $M_0$ index.
- [1998](../chapters/1998.md), [2019](../chapters/2019.md), [capability approach](capability-approach.md), [poverty gaps](poverty-gap-index.md), [gini coefficient](gini-coefficient.md).

**Status:** Four-person case and sensitivity calculations are synthetic; no nationally reported MPI estimates have been independently reproduced here.
