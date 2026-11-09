---
slug: intergenerational-income-mobility
title: "Intergenerational income mobility: elasticities, ranks and opportunity"
related_years: [1992, 2015, 2023]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Intergenerational income mobility: elasticities, ranks and opportunity

**Core question.** IGE, measurement error, absolute versus rank mobility and causal interpretation. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## A definition with more than one metric

Intergenerational income mobility describes the relationship between the economic positions of parents and their adult children. It is a statistical relationship, not a single moral score. Researchers distinguish *absolute mobility*—whether children have higher real income than their parents—from *relative mobility*—whether parental rank strongly predicts child rank. Income inequality can rise even while the fraction of families switching ranks stays constant. Measures can be sensitive to the ages, income concepts and years observed. A widely used historical source is Gary Solon’s work on the intergenerational correlation, which emphasized that short-run income proxies produce measurement bias.


## Elasticity of child income with respect to parent income

A common reduced-form regression is

$$
 \log Y_{child}=\alpha+\beta\log Y_{parent}+\varepsilon.
$$

The coefficient $\beta$ is the intergenerational elasticity (IGE) under the specified regression and sample. A $1\%$ parental income difference is associated with approximately a $\beta\%$ conditional difference in child income near the observed range. Neither the regression nor $\beta$ alone identifies an inherited causal effect. Family education, residential sorting, wealth, networks, neighborhood institutions and intergenerational transfers may all contribute; omitted determinants can make the conditional association quite strong. Parents and children should have incomes averaged over comparable lifecycle windows to reduce attenuation from transitory shocks.


## Numerical elasticity and its limits

Set $\beta=.4$ in an illustrative log regression and hold the other modeled characteristics fixed. Doubling parent income predicts a child-income multiplier of $2^{.4}\approx1.31951$: roughly a $31.95\%$ increase. It would be incorrect to call this a claim that raising one family’s income through a transfer will causally increase a child’s adult earnings by $31.95\%$. The estimate comes from between-family association, not a policy experiment. At very low or zero incomes the log transformation itself requires additional treatment. Household composition, taxes and regional prices can change the relevant welfare interpretation.


## Measurement error and lifecycle bias

Suppose long-run parent log income has variance $\sigma_p^2$, but the researcher observes one noisy annual proxy $x^*=x+e$ with independent error variance $\sigma_e^2$. In an ordinary regression the slope is attenuated by the reliability ratio $\sigma_p^2/(\sigma_p^2+\sigma_e^2)$. With equal variances, a true association of $0.4$ would be estimated near $0.2$. Averaging repeated years can reduce transitory error; using a single year at a young age may also create lifecycle bias because age-earnings slopes differ. Sample exclusions such as missing tax filers or migration can shift the conditional distribution. These are not minor bookkeeping issues; the main statistic can move materially.


## Relative and absolute mobility are not interchangeable

An economy may become richer while retaining the same percentile relationship between parent and child. Almost everyone can have higher purchasing power than their parents without having much relative rank mobility. Conversely, with stagnant aggregate resources, rank changes are possible even if many children earn less in absolute terms. Deflators, equivalence scales and household income definitions change the absolute comparison. If the research aim is equal opportunity, the ethical argument for minimizing a particular statistical slope must also be stated; a lower slope does not tell us which mechanism created greater opportunity. The [rank-rank mobility](rank-rank-mobility.md) and [inequality persistence](inequality-transitions.md) pages give complementary measures.


## Identification, intervention and environment

Neighborhoods, schools, housing access, family income and peer networks may influence mobility, but correlations across regions are not causal evaluations of any one variable. Mobility estimates based on children born in different regions can be biased by selective moves and unequal local labor markets. Stronger research designs use quasi-random mobility timing, local-policy discontinuities, randomized supports or siblings with differential exposure. Such designs identify effects for specified groups and treatments, not necessarily the overall importance of parental income. The [causal inference](causal-inference.md) and [difference-in-differences](difference-in-differences.md) articles clarify corresponding assumptions.


## Exercises with solutions

**Exercise 1.** If the IGE coefficient is $0.4$, what multiplier is predicted for children when parent income doubles? **Solution:** $2^{0.4}\approx1.3195$. **Exercise 2.** With a true slope $0.4$ and equal signal and measurement-error variances, what is the naive estimated slope? **Solution:** approximately $0.2$. **Exercise 3.** Can rank mobility be unchanged while real living standards rise? **Solution:** yes; a uniform growth factor changes real income levels without changing the ordinal ranking. **Exercise 4.** Is the IGE the direct causal effect of an income transfer? **Solution:** no; it is a conditional association unless additional identification is supplied.


## Sources, scope and links

[Solon (1992)](https://ideas.repec.org/a/aea/aecrev/v82y1992i3p393-408.html) documents the measurement problem in historical U.S. intergenerational income data. [Chetty et al. (2014)](https://doi.org/10.1093/qje/qju022) compare geographic variation in mobility but do not identify all underlying causal mechanisms. Relevant teaching links include [2015](../chapters/2015.md) on welfare and consumption and [2023](../chapters/2023.md) on gendered earnings; the synthetic example is not an empirical estimate from either paper. The research agenda requires sensitivity to multi-year income, lifecycle stage, regional cost adjustments and causal selection.

## Further applications and identification safeguards

### Extension: inequality of opportunity versus persistence

A high parent–child earnings correlation can reflect inherited advantages, enduring discrimination, direct financial transfers, shared preferences, location or measurement of family characteristics. Some of these mechanisms may be of policy concern, but a numerical elasticity does not rank them. If adult children’s income includes spouses’ earnings, a change in marriage patterns can alter measured mobility even when individual career opportunities remain unchanged. Inheritance can also increase wealth persistence independently of labor income. A fuller account must examine education, health, social networks, housing and discrimination without treating their regression coefficients as clean causal contributions. A random income-transfer intervention, even one assigned across families, identifies a particular transfer effect over a specified horizon, not the fraction of all inequality caused by childhood resources.

### Extension: comparability over generations

Comparisons across birth cohorts require consistent accounting for inflation, household size, taxes and the age at which earnings are observed. A shift toward higher female labor-force participation can increase household income while changing how family earnings are measured relative to earlier cohorts. Mobility indexes can change simply because observations at the bottom have zeros, losses, or volatile self-employment income. Researchers can report alternative log transformations or rank methods and show uncertainty bands. When presenting results to policymakers, separate three questions: how correlated are parental and child resources, how much absolute progress has occurred, and what changes would a specific proposed policy cause? These are connected but statistically distinct questions.

## Related concepts and study path

[rank rank mobility](rank-rank-mobility.md) · [inequality transitions](inequality-transitions.md) · [household risk sharing](household-risk-sharing.md) · [human capital](human-capital.md) · [causal inference](causal-inference.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
