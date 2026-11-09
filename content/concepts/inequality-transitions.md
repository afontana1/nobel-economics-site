---
slug: inequality-transitions
title: "Inequality transitions: distribution dynamics, mobility matrices and persistence"
related_years: [1998, 2015, 2023]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Inequality transitions: distribution dynamics, mobility matrices and persistence

**Core question.** Markov transitions, stationary distribution and income-level distinction. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## A distribution changes through flows and shocks

A cross-sectional inequality measure records the dispersion of resources at one date. Inequality *dynamics* asks how that distribution evolves as people enter, leave, move between income groups, face shocks, or accumulate wealth. A high Gini index can coexist with either high or low individual mobility. Even stable top income shares may conceal complete turnover among the people who occupy the top. Conversely, a stable mobility matrix can coexist with growing gaps between the incomes attached to each rank. It is essential to distinguish time-series trends in inequality from panel measures of transitions by individuals and families.


## A two-state mobility matrix

Let the current income class be lower L or higher H. A deliberately simple transition process is

$$
 P=\begin{pmatrix}0.8&0.2\\0.3&0.7\end{pmatrix},
$$

where the entry in row $i$, column $j$ is $P(S_{t+1}=j\mid S_t=i)$. Each row sums to one. If $q_t$ is the current share in H, next period’s high-class share is $q_{t+1}=0.2(1-q_t)+0.7q_t=0.2+0.5q_t$. A stationary share solves $q=0.2+0.5q$, hence $q^*=0.4$ and the lower-class share is $0.6$. The convergence coefficient is $0.5$, so deviations of $q_t$ from $0.4$ halve each period. These are probabilities in an illustrative Markov chain, not estimated national mobility rates.


## Transition and inequality can tell different stories

The matrix above says nothing about the dollar incomes in L and H. Suppose L earns $20$ and H earns $40$. At the stationary class shares the mean is $0.6(20)+0.4(40)=28$. If instead the top-class income rises to $80$ but transition probabilities stay unchanged, the stationary high-class share remains $0.4$, yet income dispersion and mean income increase. Conversely, policy could increase upward transition probability while the within-class wage gap widens. A researcher should report at least the transition rates, income levels and the sampling period; one scalar mobility or inequality statistic cannot substitute for the joint distribution.


## Earnings trajectories, wealth and composition

Income transitions may reflect age-earnings profiles, health shocks, job changes, retirement, family formation or reclassification at a percentile threshold. Wealth transitions often involve capital gains, inheritance, housing and leverage, not merely current wages. A cross-sectional top share can rise because capital returns at the top increase without any change in transitions between occupations. Changes in tax reporting can create artificial time-series breaks. Researchers should differentiate household income from equivalized disposable income and financial wealth from net worth. Piketty and Saez reconstructed historical top-income shares, not the particular two-state matrix developed here.


## Estimation and counterfactual pitfalls

Panel surveys may lose mobile or low-income respondents at different rates; administrative files can omit informal work, nonfilers, and emigrants. Left and right censoring at poverty or top-coding thresholds change observed transitions. A Markov assumption says next state depends on the current state rather than the full history; this may fail when human capital or accumulated debt carries long memory. Structural simulations must separate estimated transitions from hypothetical changes under a tax, transfer or labor-market intervention. A regression of inequality on a policy date without a credible counterfactual does not establish a causal effect. The [Gini](gini-coefficient.md) and [rank mobility](rank-rank-mobility.md) articles are complementary.


## Policy mechanisms and ethical evaluation

Progressive taxes, education, neighborhood access, employment insurance and antidiscrimination policy can affect both the distribution within a period and transitions across periods. Their effects may arrive at different horizons. A change that lowers inequality through temporary transfers may not change intergenerational mobility, while improved child education may change future rank probabilities without affecting this year’s Gini. Distributional weights and fiscal costs must be specified before selecting a preferred transition matrix. A stable distribution is not necessarily socially optimal; it might reflect durable exclusion, but it can also reflect predictable lifecycle composition. Causal interpretation requires finer data and design.


## Solved examples

**Exercise 1.** Verify the stationary high-income fraction. **Solution:** $q=.2+.5q$ gives $q=.4$. **Exercise 2.** If $q_0=.8$, compute $q_1$ and $q_2$. **Solution:** $q_1=.6$, $q_2=.5$, converging toward $.4$. **Exercise 3.** Does a doubling of high-group income change the transition matrix? **Solution:** not by definition; income levels and transitions are separately specified. **Exercise 4.** Can two economies with the same Gini have different mobility? **Solution:** yes; the Gini depends on a one-period distribution, not individual state transitions over time.


## Research boundaries

[Piketty and Saez (2003)](https://doi.org/10.1162/00335530360535135) is a foundational source on long-run top-income shares. The constructed Markov model here should not be misattributed to those historical data. Connections to [1998](../chapters/1998.md) and [2015](../chapters/2015.md) illuminate welfare implications, while [intergenerational mobility](intergenerational-income-mobility.md) treats cross-generation persistence. Full empirical work would integrate repeated income measures with inflation adjustment, composition correction and uncertainty estimates.

## Further applications and identification safeguards

### Extension: stationarity is not equality

The stationary calculation for the two-state process tells us the long-run proportions under unchanged transition probabilities; it does not establish that resources are distributed equally or optimally. The higher state could receive nearly all income while representing only forty percent of people. Conversely, a large number of people might cycle between equally paid occupations without meaningful welfare changes. A distributional analysis should therefore examine movement across levels, persistence of deprivation, long-run poverty and the duration of unemployment. A Markov chain can be enriched with age and education, but this increases the number of states and raises identification challenges for sparse panels. Long-run numerical forecasts are especially fragile when transition behavior changes with policy or economic crises.

### Extension: decomposition and empirical design

An aggregate Gini can change because of within-group dispersion, shifting group sizes, or changing between-group gaps. Similarly, the top-income share may rise because high earners gain more labor income, wealth income increases, tax filing changes, or executive compensation patterns shift. These mechanisms imply different interventions. Researchers should repeat estimates using pre-tax and post-tax incomes, consistent households and individual units, with bootstrap uncertainty where appropriate. Comparing a transition matrix before and after a new benefit does not by itself establish the program’s effect; the business cycle and composition may also have changed. A controlled design or transparent structural model is needed for policy attribution. When showing a long-run forecast, state the assumption that transition probabilities remain fixed and explain why this may be implausible.

## Related concepts and study path

[gini coefficient](gini-coefficient.md) · [rank rank mobility](rank-rank-mobility.md) · [intergenerational income mobility](intergenerational-income-mobility.md) · [poverty gap index](poverty-gap-index.md) · [causal inference](causal-inference.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
