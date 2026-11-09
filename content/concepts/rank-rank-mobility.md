---
slug: rank-rank-mobility
title: "Rank-rank mobility: percentiles, upward chances and regional comparisons"
related_years: [1992, 2015, 2023]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Rank-rank mobility: percentiles, upward chances and regional comparisons

**Core question.** Rank slope, conditional bottom-to-top mobility and region-selection risks. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Percentile outcomes make a different comparison

Rank-rank mobility relates a child’s percentile in the national adult-income distribution to the percentile of the family in which the child grew up. A rank measure reduces sensitivity to income inflation and scale transformations, and can be more robust than log incomes near the bottom of the distribution. But it also discards information about absolute dollar differences, real consumption and poverty thresholds. Rank regressions are descriptive summaries of a joint distribution and require consistent cohort definitions. Chetty and coauthors used administrative data to investigate mobility across U.S. commuting zones; geographical associations in that study should not be converted casually into causal effects of specific local institutions.


## Linear conditional rank equation

Write a population regression

$$
 E[R_c\mid R_p=p]=a+bp,\qquad 0\leq p\leq100,
$$

where $R_p$ and $R_c$ are parent and child income percentile ranks. The slope $b$ measures the predicted change in child rank for a one-percentile change in parent rank. A lower slope indicates a weaker average rank relationship over the specified population, but mobility also depends on the intercept, conditional dispersion and transition probabilities. For some purposes a nonlinear model or full transition matrix is necessary. Ranks are bounded; applying a linear regression outside the observed range can yield nonsensical predictions.


## Numerical rank example

Suppose a synthetic model is $E[R_c\mid R_p]=32+0.35R_p$. For a parent at percentile 20, the predicted child rank is $39$; at percentile 80, it is $60$. The difference is 21 percentile points, not 21 percent of income. The resulting rank slope is $0.35$. A second region could have the same slope but a higher intercept due to different normalization or sampling; if national rankings and sample weights are consistently used, comparisons must account for corresponding population identities and feasible rank means. These numbers are instructional and do not represent any measured city.


## Upward mobility and transition probabilities

The conditional mean child rank for parents at percentile 25 is only one statistic. A policy analyst may instead ask $P(R_c>80\mid R_p<20)$, the probability of reaching the top fifth from the bottom fifth. Two regions can have the same mean rank conditional on low parent rank but very different probability mass in the extreme tails. A full transition matrix or conditional distribution better represents those differences. Rank outcomes are also sensitive to who is included in the population and when adult income is measured. A child who is a student at age 22 may later have very different earnings and rank.


## Spatial sorting and the ecological fallacy

An area with high upward mobility may have high-quality schools or low segregation, but a regression across areas does not tell us which mechanism caused the mobility association. Families select neighborhoods based on income, networks and expectations. Migration creates an especially difficult distinction between *place effects* and the characteristics of residents. Later exposure designs can use variation in age at move, but even those require assumptions about family selection, exposure and stable treatment pathways. The [intergenerational income mobility](intergenerational-income-mobility.md) page describes alternative elasticities; [causal inference](causal-inference.md) explains how different identifying variation changes the question being answered.


## Mechanisms and equity interpretations

Mobility can depend on school access, housing supply, child health, parental job stability, discrimination, childcare, incarceration and labor-market matching. An estimated correlation between one factor and rank mobility is not automatically a useful policy lever. Some interventions move children’s ranks by improving productivity; others may redistribute positions while leaving aggregate living standards unchanged. If equality of opportunity is the target, the welfare case depends on what forms of advantage are considered unfair and how opportunity costs are distributed. Rank mobility and the level of inequality should therefore be reported together rather than as substitutes.


## Exercises and pitfalls

**Exercise 1.** For $a=32$, $b=.35$, predict rank at parental percentiles 20 and 80. **Solution:** $39$ and $60$. **Exercise 2.** If a policy raises all adult incomes by ten percent but does not change their ordering, how do national ranks change? **Solution:** they do not; absolute income improves but ranks remain fixed. **Exercise 3.** Can two groups have the same rank slope but different bottom-to-top mobility? **Solution:** yes; the slopes summarize conditional means and not the entire conditional distribution. **Exercise 4.** Why should local mobility comparisons use consistent cohorts? **Solution:** labor-market conditions and age effects change ranking and sampling.


## Research references and limits

The primary source is [Chetty, Hendren, Kline and Saez (2014)](https://doi.org/10.1093/qje/qju022), which develops detailed geographic descriptive measures. The study explicitly cautions that regional correlates are not causal mechanisms. The examples here are synthetic, not reproduced administrative data. See [2015](../chapters/2015.md) and [2023](../chapters/2023.md) for adjacent welfare and labor-market themes. A comprehensive scholarly review should compare rank definitions, sampling and exposure estimates before making local policy claims.

## Further applications and identification safeguards

### Extension: accounting identities and sampling weights

If child and parent ranks are each defined nationally on complete populations with consistent weights, both unconditional mean ranks are near 50. This imposes restrictions on a national linear rank regression with an intercept, but not on arbitrarily selected local subsamples. A local region's child-rank distribution need not have mean 50; comparing local intercepts thus depends on whether national or local ranks were used. Analysts should not mix the two definitions and then interpret an intercept gap as an unambiguous place effect. The empirical population must also specify birth cohorts, family definitions and income averaging. Rank regression estimates have sampling variability and may be unstable for very small local areas.

### Extension: heterogeneity beyond the conditional mean

A low parental-rank slope could arise from a broad distribution of children’s ranks, but it might also reflect highly nonlinear patterns that happen to average out. Report conditional deciles and transition probabilities, especially the chances of crossing a meaningful threshold. A binary indicator for reaching the national top quintile captures a different target from the expected child rank. Regional comparisons may also be affected by people moving during childhood. Distinguishing an area’s effect from its residents’ unobserved characteristics requires a credible identification strategy rather than simply conditioning on observed income. Strong policy statements about schools or segregation should be justified by separate designs that isolate those mechanisms, with transparency about which families and exposure periods they represent.

## Related concepts and study path

[intergenerational income mobility](intergenerational-income-mobility.md) · [inequality transitions](inequality-transitions.md) · [causal inference](causal-inference.md) · [gini coefficient](gini-coefficient.md) · [human capital](human-capital.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
