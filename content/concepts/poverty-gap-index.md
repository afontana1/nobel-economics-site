---
slug: poverty-gap-index
title: "Poverty gaps: depth, severity, decomposition and policy interpretation"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1998, 2019, 2015]
---

# Poverty gaps: depth, severity, decomposition and policy interpretation

**Definition.** The **poverty-gap index** measures the average normalized income or consumption shortfall below a chosen poverty line, counting nonpoor people as having zero gap. Unlike a headcount ratio, it distinguishes someone just below the line from someone far below it. It is part of the Foster–Greer–Thorbecke (FGT) class and complements, rather than replaces, information about vulnerability, capabilities and the causes of poverty. See [social welfare functions](social-welfare-function.md), [Pareto efficiency](pareto-efficiency.md), [capability approach](capability-approach.md) and the [1998 Sen chapter](../chapters/1998.md).

## 1. Defining the FGT family

For $N$ persons with welfare metric $y_i\ge0$, let $z>0$ be a poverty line and define the normalized gap $g_i=\max\{0,(z-y_i)/z\}$. For parameter $\alpha\ge0$, the general index is

$$
P_\alpha=\frac1N\sum_{i=1}^N\left(\max\left\{0,\frac{z-y_i}{z}\right\}\right)^\alpha,
$$

where the zero power is conventionally defined using the poverty indicator: $P_0=N^{-1}\sum_i\mathbf1\{y_i<z\}$. Thus $P_0$ is the headcount ratio, $P_1$ is the poverty-gap index, and $P_2$ gives greater relative weight to the poorest people's shortfalls. The distinction between strict versus weak inclusion at $y_i=z$ must be handled consistently; a person at the line has gap zero in $P_1$ and $P_2$ and is normally treated as nonpoor for $P_0$.

The normalization by $z$ makes gaps dimensionless, but that does not automatically make indices comparable when prices or poverty-line definitions differ across settings. The selected welfare aggregate may be personal income, per-capita household consumption, or an equivalized measure. The interpretation changes when the unit changes.

## 2. A four-person example checked from first principles

Let the synthetic population have incomes $(0,30,60,100)$ and poverty line $z=60$. The normalized gaps are $(1,0.5,0,0)$. Exactly two people are below the line, so $P_0=2/4=0.5$. The poverty-gap index is $P_1=(1+0.5)/4=0.375$. The squared-gap index is $P_2=(1^2+0.5^2)/4=1.25/4=0.3125$.

The *aggregate currency gap* needed to lift everybody to the line, assuming perfectly targeted costless transfers and no behavioral responses, is $(60-0)+(60-30)=90$. Since $Nz=4\times60=240$, the normalized figure $90/240=.375$ is exactly $P_1$. One sometimes reads that the gap index is the “percentage of the poverty line needed to eliminate poverty.” More precisely, it is the total money gap as a fraction of the poverty line multiplied by the **whole population**, not the average shortfall *among the poor*. The latter is $90/(2\times60)=0.75$.

## 3. Why the headcount measure misses severity

Move ten units of income from the richest person to the poorest, changing the distribution to $(10,30,60,90)$. Both the number of people below the line and the poverty headcount remain unchanged at two and 0.5. Yet the normalized poorest gap falls from 1 to $5/6$, so the new gap index is $P_1=(5/6+1/2)/4=1/3\approx0.3333$. The squared-gap index becomes $P_2=((5/6)^2+(1/2)^2)/4=17/72\approx0.2361$.

The example shows that a policy can alleviate deep poverty without pushing anyone across the line, so a headcount-only dashboard could report no improvement. Conversely, a policy concentrating all its resources on households just below the cutoff could reduce $P_0$ markedly while leaving the very poorest in severe deprivation. $P_1$ and $P_2$ provide complementary, not definitive, perspectives: their relative sensitivity to the poorest depends on the parameter $\alpha$ and the selected welfare measure.

## 4. Decomposability and subgroup analysis

A useful property of the FGT family is **additive decomposability** by disjoint population subgroups. If group $k$ has $N_k$ members and its own computed index $P_{\alpha,k}$ using a consistent poverty line and welfare definition, then

$$
P_\alpha=\sum_k\frac{N_k}{N}P_{\alpha,k}.
$$

This identity allows researchers to separate a change in population-wide poverty into within-group measures and population-share changes. If an area experiences in-migration of disadvantaged people, its aggregate poverty rate can rise even if poverty within each original subgroup declines. Likewise, average changes can mask the experience of particular regions or household types. Decomposition is an accounting identity; it does not identify whether a policy caused the subgroup trends.

Weights should reflect people, not automatically households. A household-based index that assigns each household equal weight can differ from a person-weighted index, especially when household sizes vary. Researchers must be explicit about whether the reference unit and poverty line adjust for local living costs, family composition, housing tenure and access to public services.

## 5. Poverty lines, prices and measurement uncertainty

An absolute poverty line can be anchored to a specified consumption standard, updated for inflation and purchasing-power differences. A relative line may be defined as a percentage of median equivalized income, so it changes when the surrounding income distribution changes. Neither choice is value-neutral. A person's living standard is affected by local prices, disability needs, health services, household sharing and security. Survey income can be volatile or underreported; consumption can smooth some income shocks but omit assets and debts.

If the poverty line increases from 60 to 70 while observed incomes stay fixed, the measured incidence and gaps may rise without any deterioration in nominal earnings. A valid time series should disentangle real changes, price-level changes, methodological revisions and shifts in population coverage. Poverty statistics are especially sensitive to nonresponse among the hardest-to-reach households and to missing data in conflict-affected areas.

## 6. Inequality, dynamics and policy counterfactuals

Poverty and inequality are related but different. An economy can reduce absolute poverty while widening relative income gaps, or equalize incomes by making everyone poorer. The FGT index requires an external poverty line; a general inequality measure does not. Also, $P_1$ does not capture short versus persistent poverty. A household that is poor for one month and another poor for ten years can look the same in one cross-section but experience very different lifetime disadvantage.

To evaluate cash transfers, employment support or health interventions, researchers need a no-policy counterfactual and must distinguish transfers received from behavioral effects, financing costs and inflation. A perfectly targeted minimum transfer of 90 in the toy example is a useful lower-bound accounting calculation, not an estimate of the actual fiscal cost of eliminating poverty. Benefit take-up, eligibility verification, stigma, income changes and tax interactions can make actual cost and effectiveness quite different.

## 7. Exercises with answers

**A. Baseline indices.** With incomes $0,30,60,100$ and poverty line 60, compute $P_0,P_1,P_2$. **Solution:** $0.5$, $0.375$, $0.3125$.

**B. Transfer.** After shifting ten from the richest to the poorest, why does the headcount stay fixed? **Solution:** both poor people remain below 60; the depth and severity indices fall, but the number of poor does not change.

**C. Aggregate gap.** What is the theoretical costless cash shortfall in money units for the baseline population? **Solution:** $60+30=90$, equal to $P_1 Nz=.375\cdot240$.

## 8. Research attribution and methodological limits

[Foster, Greer and Thorbecke (1984)](https://doi.org/10.2307/1913475) develop the decomposable poverty-measure family. The Nobel-recognized welfare research of Amartya Sen motivates asking what income-based measures fail to capture; see [1998](../chapters/1998.md) and [entitlement and capability analysis](capability-approach.md). These synthetic four-person calculations do not represent measured poverty in any country. For real comparisons, document data definitions, poverty lines, equivalence scales, survey error, subgroup coverage and confidence intervals. Exact arithmetic is independently verified, but policy impacts and multidimensional welfare interpretations require further research.
