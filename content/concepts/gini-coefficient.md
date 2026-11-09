---
slug: gini-coefficient
title: "Gini coefficient: inequality measurement, Lorenz curves and inference"
related_prize_years: [1998, 2015]
status: v4.4-new-substantive-first-pass-unreviewed
revision: v4.4
---

# Gini coefficient: inequality measurement, Lorenz curves and inference

**Definition.** The Gini coefficient summarizes the inequality of a nonnegative distribution—often individual or equivalized household income—using the relative mean absolute difference. It ranges from zero for complete equality to an upper bound below one in a finite positive-income sample, approaching one as concentration increases. It is an **inequality** statistic, not a direct measure of poverty, social mobility, living standards or fairness. Meaningful comparisons require common population units, consistent definitions of income or wealth, prices and treatment of zero or negative values.

## The Lorenz curve and the Gini formula

Order incomes $0\le y_1\le\dots\le y_n$ with positive mean $\bar y$. The empirical Lorenz curve shows cumulative income share against cumulative population share. The coefficient is twice the area between the 45-degree equality line and the Lorenz curve, under standard normalization:

$$
 G=\frac{1}{2n^2\bar y}\sum_{i=1}^n\sum_{j=1}^n|y_i-y_j|.
$$

For sorted observations the computationally convenient expression is

$$
 G=\frac{2\sum_{i=1}^n i y_i}{n\sum_{i=1}^n y_i}-\frac{n+1}{n}.
$$

The expressions agree for equal person weights and nonnegative incomes. If household observations have survey weights, treating every record as one equally weighted person is generally wrong; household sizes, equivalence scales and design weights must enter the aggregation. The Gini can be re-expressed as one minus twice the integral of the Lorenz curve, but interpolation and sample adjustments differ by statistical office.

## First worked distribution

Take four households with incomes $10,20,30,40$ and mean $25$. The weighted rank sum is $1(10)+2(20)+3(30)+4(40)=300$. Thus

$$
 G=\frac{2(300)}{4(100)}-\frac54=1.50-1.25=0.25.
$$

Alternatively, the six unordered pairwise differences total $10+20+30+10+20+10=100$; summing both ordered directions yields 200. Divide by $2(4^2)(25)=800$ to obtain $0.25$. The Lorenz cumulative shares at one, two and three quarters of the population are $0.1$, $0.3$, $0.6$, compared with $0.25$, $0.50$, $0.75$ under equality. The exercise verifies that the statistic reflects relative concentration rather than income level.

Suppose a policy redistributes $10$ from the richest to the poorest, producing $20,20,30,30$ at unchanged total income. The six unordered pairwise differences now total $40$, so $G=80/800=0.10$. This particular mean-preserving progressive transfer lowers inequality; real tax policy can also change earnings and other resource outcomes. An equal proportional growth of everyone's income leaves G unchanged, because all differences and the mean scale by the same factor.

## What Gini does and does not say about poverty

The distributions $10,20,30,40$ and $100,200,300,400$ have the same Gini of $0.25$ but potentially very different absolute deprivation. A fall in G can accompany rising poverty if aggregate income collapses or middle-income families lose earnings disproportionately. Compare with the [poverty-gap index](poverty-gap-index.md), which uses a poverty threshold and quantifies shortfall, and [multidimensional poverty measurement](multidimensional-poverty-measurement.md), which records several deprived dimensions. A Gini of 0.30 alone cannot tell whether essential food or healthcare is accessible.

The coefficient is more sensitive to some parts of the distribution than others and is not sufficient to order all pairs of distributions normatively. Lorenz dominance is a stronger statement: if one distribution's Lorenz curve lies everywhere above another's at the same mean, it is more equal under a class of inequality-averse criteria. When Lorenz curves cross, inequality rankings depend on the chosen index and social preferences. Gini alone does not reveal whether inequality mainly arises from the bottom or the top.

## Econometric measurement and comparability

Household surveys may underrepresent high wealth or income, omit informal income, have top coding or nonresponse, and use inconsistent periods. National accounts and tax records can complement surveys but create difficult reconciliation questions. For wealth, negative net worth and very high upper tails require careful definition; the simple 0-to-1 benchmark for nonnegative values can fail. Comparing pre-tax income with disposable income, or household totals with equivalized individual welfare, changes the question. In cross-country work, harmonize purchasing power, price deflators and demographic definitions before interpreting differences.

Inference needs to reflect survey sampling and clustering. A sample Gini is an estimate, with uncertainty from the sample design, imputation and top-tail modeling. Simple bootstrap resampling of individual records may be invalid for a stratified complex survey; use the design-appropriate replicate weights or bootstrap. Trends can also be driven by a methodology break rather than economic change. Always document survey frame, year, unit, income concept and imputation.

## Welfare and distributional decision-making

A planner may want to minimize inequality subject to resource constraints, prioritize poverty reduction, or value rights and agency; these goals are distinct. The [social welfare function](social-welfare-function.md) can implement explicit distributional weights, while [capability approach](capability-approach.md) considers substantive freedom. A tax reducing Gini might raise transaction costs or create new disincentives. Neither the coefficient nor the Lorenz curve estimates those behavioral responses. To evaluate a policy, calculate counterfactual incomes including taxes, transfers and labor supply, then separately measure resulting poverty and opportunity changes.

## Finite-sample normalization and extreme cases

For $n$ equally weighted nonnegative observations, the largest attainable sample Gini under the unadjusted pairwise formula is $(n-1)/n$, reached when one person receives all positive income. For $n=4$, that maximum is $0.75$, not $1$. Some statistical reports apply a finite-sample correction $n/(n-1)$ to rescale the coefficient toward one; analysts must not compare corrected and uncorrected estimates as though they use the same convention. The bound also breaks down for certain definitions involving negative net wealth.

A repeated-panel study of inequality asks a different question from a single-period Gini comparison. Two societies can have identical one-year income distributions while one has persistent disadvantage and the other frequent mobility between income ranks. This is why Gini should be combined with poverty, asset and mobility measures rather than interpreted as an exhaustive account of welfare. Inferences about policy-induced reductions must distinguish mechanical redistribution from behavioral changes in taxable income, household formation and asset valuation. Where survey coverage at the top changes, even an apparently smooth time series may contain a substantial measurement break.

## Exercises with solutions

**1. Scale invariance.** Double all four incomes in the first example. **Solution:** G remains $0.25$, because every absolute gap and mean doubles.

**2. Equality.** All four people earn $25$. **Solution:** every pairwise difference is zero and $G=0$.

**3. Poverty comparison.** All incomes are halved with a fixed poverty line of $20$. **Solution:** G remains $0.25$ but the number below the threshold and their gaps may rise. State explicitly whether people exactly at the line count as poor.

**4. Survey interpretation.** Two surveys have different household-size distributions. **Solution:** compare equivalized income or person-weighted resources consistently before interpreting Gini differences as welfare changes.

## Sources and companion concepts

- [Atkinson (1970), *On the Measurement of Inequality*](https://doi.org/10.1016/0022-0531(70)90039-6): welfare foundations and inequality measures; not the initial invention of the Gini statistic.
- [2015 chapter](../chapters/2015.md), [1998 chapter](../chapters/1998.md), [poverty gaps](poverty-gap-index.md), [consumer welfare](consumer-welfare.md), [multidimensional poverty](multidimensional-poverty-measurement.md).

**Research status:** All distributions are synthetic. Historical priority for Lorenz and Gini predates this teaching exposition; no survey estimates have been independently verified.
