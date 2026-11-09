---
slug: household-risk-sharing
title: "Household risk sharing: state-contingent insurance and consumption comovement"
related_years: [1992, 1998, 2019]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Household risk sharing: state-contingent insurance and consumption comovement

**Core question.** State contingent efficient risk sharing, insurance test and aggregate risk. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Insurance without an insurance company

Households can reduce consumption volatility by sharing income risk with relatives, neighbors, employers, community groups or formal insurers. A risk-sharing network can transfer resources from those experiencing favorable shocks to those facing adverse shocks. In the ideal full-insurance benchmark, a person’s consumption depends on total resources available to the pool rather than solely on their own realized income. This is a strong testable restriction, not a claim that every observed village or household actually achieves complete insurance. Enforcement problems, limited commitment, hidden income, social norms and correlated disasters all restrict feasible sharing.


## Pareto allocation across states

Consider two households with identical expected-log utility. A planner with equal welfare weights allocates state-dependent consumption subject to $c_A(s)+c_B(s)=Y_A(s)+Y_B(s)$. The date-state problem is

$$
 \max_{c_A(s),c_B(s)>0}\;\log c_A(s)+\log c_B(s)\quad\text{subject to}\quad c_A(s)+c_B(s)=Y(s).
$$

The marginal-utility condition $1/c_A(s)=1/c_B(s)$ gives $c_A(s)=c_B(s)=Y(s)/2$ in every state. With unequal Pareto weights or risk aversion, consumption shares need not be equal, but the full-insurance condition equalizes weighted marginal utilities. This result presumes that transfers can be monitored and enforced across states.


## Numerical two-state insurance example

Suppose state one brings incomes $(120,40)$ and state two brings $(40,120)$, each with probability one-half. Total pooled income is $160$ in either state. Without sharing, household A consumes $120$ or $40$ and its mean consumption is $80$ with variance $1600$. Under equal-weight full sharing, each household consumes $80$ in both states. In log utility, household A’s no-sharing expected utility corresponds to a certainty-equivalent consumption of $\sqrt{120\times40}\approx69.282$, compared with $80$ under pooling. The resulting certainty-equivalent gain is about $10.718$ per period for this synthetic binary example. Transfers are $40$ from the lucky household to the unlucky one in each state.


## Aggregate risk cannot be diversified away locally

Suppose instead both households have income $120$ in a good state and both have income $40$ in a bad state. Their pooled resources are now $240$ and $80$ respectively, so equal sharing gives each household $120$ or $40$. The pool cannot eliminate shared aggregate risk; it can only redistribute resources within each state. This is why the empirical full-insurance restriction conditions on village or group aggregate consumption. Systemic economic downturns, droughts and synchronized unemployment limit mutual aid, even in highly cooperative communities. External savings or actuarially fair outside insurance may still hedge some aggregate risk.


## Testing the full-insurance implication

One empirical test models individual consumption growth as a function of aggregate village consumption growth and own idiosyncratic income growth. Under full insurance and appropriate utility assumptions, after conditioning on aggregate resources, the own-income coefficient should be zero. Yet own income may be correlated with household-specific preferences, durable purchases or measurement error. Researchers need panel consumption, shocks, transfers and network membership, with careful control for aggregation. Townsend’s [1994 study](https://ideas.repec.org/a/ecm/emetrp/v62y1994i3p539-91.html) reported that the full-insurance model was statistically rejected but provided a useful benchmark in its village setting; simplistic claims of perfect insurance would be inaccurate.


## Informal contracts, commitment and poverty

Repeated interaction can sustain risk sharing when future exclusion is costly, but a household enjoying a large positive shock may prefer not to transfer if commitment is weak. This creates limited-commitment insurance with state-dependent sharing and occasional renegotiation. Monitoring problems also make voluntary transfer schemes vulnerable to hidden income. More formal financial products may improve insurance but introduce fees, collateral requirements and regulation issues. Poorer households may experience less sharing precisely because their ability to reciprocate is limited. The [collective household bargaining](collective-household-bargaining.md), [liquidity constraints](liquidity-constraints.md) and [common-pool resources](common-pool-resources.md) pages cover different enforcement and bargaining issues.


## Worked questions

**Exercise 1.** In the independent-shock example, calculate household A’s mean consumption under no sharing. **Solution:** $(120+40)/2=80$. **Exercise 2.** Calculate its variance. **Solution:** $[(120-80)^2+(40-80)^2]/2=1600$. **Exercise 3.** Under full insurance, how much does A receive in its bad state? **Solution:** it gets a $40$ transfer and consumes $80$. **Exercise 4.** If both households are poor in the same state, can two-household insurance restore $80$ consumption each? **Solution:** no; total available resources would be only $80$.


## Sources and extension limits

The empirical benchmark is [Townsend (1994)](https://ideas.repec.org/a/ecm/emetrp/v62y1994i3p539-91.html), which examines rural risk sharing and its departures from complete insurance. The examples above are newly constructed two-household states, not Townsend’s data. Related material appears in [2019](../chapters/2019.md), [1992](../chapters/1992.md) and [1998](../chapters/1998.md), with additional connections to [permanent income](permanent-income-hypothesis.md) and [consumption Euler restrictions](consumption-euler-equation.md). Any policy claim requires attention to the pool’s aggregate risk, membership, enforcement and financing.

## Further applications and identification safeguards

### Extension: contracts and limited commitment

In a two-household repeated game, voluntary transfers can be sustained if the expected benefit of maintaining future insurance exceeds the one-time gain from defecting after a favorable shock. A high-income household may transfer less when the chance of future punishment is low or when it anticipates leaving the community. This illustrates why insurance can break down for households with migration, asymmetric monitoring or limited social ties. Informal networks may respond to well-observed illness but not private earnings fluctuations. Formal insurance can cover private risks with a premium, yet adverse selection and moral hazard can affect its viability. The mathematical full-insurance allocation is an efficiency benchmark; it does not describe the whole institutional environment required to implement transfers.

### Extension: empirical evidence and measurement

To test risk sharing, measure consumption and income at comparable intervals and distinguish aggregate shocks from idiosyncratic shocks. A single annual food-consumption survey may miss seasonal transfers, durable consumption and gifts in kind. If one household’s income shock also raises local prices, consumption may change even after adjusting for aggregate income. Networks can change endogenous membership after a shock. Panel analysis should control for household fixed effects, village-time shocks and selective attrition, but these adjustments cannot solve every identification problem. Consider both welfare metrics and risk exposure: perfect contemporaneous sharing of available income can be insufficient if everyone faces a common drought. Savings, migration and external insurance may provide additional intertemporal or spatial hedges.

### Additional diagnostic check

Full insurance also cannot be inferred from observing transfers flowing toward households that suffered losses. Such transfers might be too small to equalize weighted marginal utilities or might be loans that will later reverse. The timing and implicit repayment obligation matter. A risk-sharing test should distinguish gifts, credit, remittances, reciprocal labor, public relief and insurance claims. These arrangements may provide partial protection but not perfect risk pooling. The relevant empirical question is how much consumption sensitivity to idiosyncratic income remains after accounting for aggregate resources and institutional constraints.

## Related concepts and study path

[collective household bargaining](collective-household-bargaining.md) · [liquidity constraints](liquidity-constraints.md) · [permanent income hypothesis](permanent-income-hypothesis.md) · [common pool resources](common-pool-resources.md) · [cost benefit analysis](cost-benefit-analysis.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
