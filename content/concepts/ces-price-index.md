---
slug: ces-price-index
title: "CES price index: the expenditure cost of differentiated varieties"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2008]
---

# CES price index: the expenditure cost of differentiated varieties

## Why a price index is part of a model

A **constant-elasticity-of-substitution (CES) price index** states the minimum expenditure needed for one unit of a specified differentiated-goods aggregate. It is the **dual** of a CES quantity or utility aggregator, not simply the arithmetic average of store prices. Because the index changes when the set of available varieties changes, it makes explicit a possible *love-of-variety* channel in gains from trade and spatial agglomeration. Its strength is analytical consistency; its weakness is dependence on preference and variety assumptions. Start with [CES preferences](ces-preferences.md), [love of variety](love-of-variety.md), [market access](market-access.md), [core–periphery instability](core-periphery-instability.md), and the [2008 chapter](../chapters/2008.md).

Consider $n$ varieties, positive delivered prices $p_i$, and common elasticity $\sigma>1$. With the unweighted quantity aggregator $Q=[\sum_i q_i^{(\sigma-1)/\sigma}]^{\sigma/(\sigma-1)}$, consumers minimize $\sum_i p_iq_i$ subject to reaching a specified $Q$. The Lagrange multiplier on the aggregate-quantity constraint is the unit expenditure cost. Solving the first-order conditions yields

$$
P=\left(\sum_{i=1}^{n}p_i^{1-\sigma}\right)^{\frac{1}{1-\sigma}},\qquad E=PQ.
$$

The result follows from the homogeneity of the aggregator. A variety with a high price contributes less to $\sum_i p_i^{1-\sigma}$ than a cheap variety when $\sigma>1$. Because the exponent $1/(1-\sigma)$ is negative, adding an accessible variety with finite positive price lowers $P$, holding everything else fixed and treating it as truly new. If a new item is a duplicated label for an existing good, the normative interpretation is not automatic.

## Demand shares and the algebra of changes

Conditional expenditure demand is $q_i=Q(P/p_i)^\sigma$, so the spending share for variety $i$ is

$$
s_i=\frac{p_iq_i}{E}=\left(\frac{p_i}{P}\right)^{1-\sigma}=\frac{p_i^{1-\sigma}}{\sum_jp_j^{1-\sigma}}.
$$

These shares sum to one. For a fixed set of varieties and smoothly changing prices, differentiate $\ln P$ with respect to $\ln p_i$ to obtain $\partial\ln P/\partial\ln p_i=s_i$. This is the exact local cost-share weight within the maintained CES model. A price change for a high-spending variety has a larger first-order impact on the index than a price change for a low-spending variety. As prices change, shares change too, so large-change formulas need to account for substitution rather than hold weights fixed forever.

If all $n$ prices equal $p$, then $P=(np^{1-\sigma})^{1/(1-\sigma)}=p n^{-1/(\sigma-1)}$. This *symmetric variety effect* is a property of the specified normalization and an unweighted count of equally preferred varieties. It should not be combined with a utility normalization that divides the sum by $n$ without explaining why its levels differ.

## Worked example 1: two unequal prices

Let $\sigma=2$, with varieties priced 4 and 8. Since $1-\sigma=-1$,

$$
P=(1/4+1/8)^{-1}=8/3\approx2.6667.
$$

The index is lower than either observed item price, which is not an arithmetic mistake: it prices *one unit of the CES aggregate*, not one unit of a particular product. The spending shares are $(1/4)/(3/8)=2/3$ and $(1/8)/(3/8)=1/3$. If total spending on the composite equals 80, households spend $53.333\ldots$ on the first variety and $26.666\ldots$ on the second. In contrast, the unweighted arithmetic average of prices is 6. The two numbers measure different objects and have different welfare interpretations.

A price rise for the cheap variety affects the index more initially than an equal percentage price rise for the expensive variety because it has two-thirds of spending. As the first price rises, some spending shifts to the other variety; the exact log derivative changes with the new shares. This responsiveness is why a fixed-weight arithmetic index should not be silently substituted for the CES index in a theoretically consistent counterfactual.

## Worked example 2: varieties, trade costs and market access

Take $\sigma=3$ and four equally preferred varieties with identical delivered price 12. Then $P=12/\sqrt4=6$. If the range increases to nine distinct, equally weighted varieties at the same delivered price, $P=12/\sqrt9=4$. The relative index falls by one-third and, if nominal composite expenditure is unchanged, the modeled attainable CES quantity increases by a factor of $6/4=1.5$. This is a hypothetical welfare comparison with unchanged weights and prices, not a forecast that importing five products will raise real national income by 50%.

Trade costs can be incorporated as delivered prices: $p_{sr}=p_s\tau_{sr}$ for production origin $s$ and destination $r$, with iceberg factor $\tau_{sr}\ge1$. For a simple $\sigma=2$ example, a region with two local varieties priced 10 has $P=(.1+.1)^{-1}=5$. Adding one imported variety with factory-gate price 8 and iceberg trade factor 1.5 yields delivered price 12 and new index $P'=(.1+.1+1/12)^{-1}=60/17\approx3.5294$. Lower $P$ improves access to the modeled composite; it says nothing by itself about changes in local wages, employment, taxes, or the importer's profits.

## Embedding the index in economic geography

Krugman's geographic models combine CES price indices with demand, mobile labor and location choice. A region with many nearby varieties can have a favorable price index; firms also value access to customers, and migrations shift market size. It is tempting to infer that lower consumer prices must make every worker move to the same city. That does not follow: nominal wages, rents, amenities, immobile population, trade costs and the equilibrium distribution of firms matter simultaneously. Price-index arithmetic is a component of a general-equilibrium mechanism, not a complete solution of it.

The trade literature also distinguishes a *consumer* price index from a **producer** market-access term. Consumers value accessible varieties, whereas suppliers value reachable expenditures weighted by transport costs and competitors' delivered prices. Both can involve similar powers of prices, but their variables and economic interpretation differ. This distinction helps prevent misuse of consumer price-index equations as direct measures of firm profitability.

## Data and interpretation boundaries

A statistical agency's price index uses observed expenditures, samples, product definitions, quality adjustment and index-number rules. An estimated CES index, by contrast, assumes a fixed demand system and defines its price weights endogenously through that system. To estimate trade gains or inflation welfare effects, researchers need credible elasticities, a defensible product universe, variety entry and exit measurements, and treatment of product quality. If imports are simply relabeled existing options, mechanical variety gains will be overstated.

With heterogeneous households, there may be no single representative CES index that captures every household's experience. Imported varieties may expand choices for wealthier consumers while tariffs or transport changes hurt others. Different elasticities across goods, nonhomothetic preferences, rationing and network effects all undermine the one-parameter formula. The model remains valuable for disciplined, transparent counterfactuals when such limitations are reported.

## Source-to-claim map

- [Dixit and Stiglitz (1977), *Monopolistic Competition and Optimum Product Diversity*](https://ideas.repec.org/a/aea/aecrev/v67y1977i3p297-308.html): differentiated-variety foundation underlying the CES duality example.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://www.jstor.org/stable/1805774): application to trade under monopolistic competition.
- [Krugman (1991), *Increasing Returns and Economic Geography*](https://doi.org/10.1086/261763): spatial price-index mechanism and location feedback, not a claim that the toy calculations reproduce his equilibrium.

## Exercises and worked solutions

**Exercise 1.** With $\sigma=2$ and two prices of 5, find $P$. **Solution:** $(1/5+1/5)^{-1}=2.5$ under the unweighted CES normalization.

**Exercise 2.** With $\sigma=3$, one variety price 10 and four identical varieties price 10, compare the one-variety and four-variety indices. **Solution:** 10 versus $10/\sqrt4=5$; the proportional decline is 50%, conditional on model assumptions.

**Exercise 3.** Does a fall in $P$ necessarily raise domestic GDP? **Solution:** No. $P$ is a model-specific expenditure index; output, wages, resource costs, price adjustments and distribution require separate equilibrium analysis.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** All calculations are hypothetical. Publication identities and research lineage were checked; empirical product classification, structural parameter estimates and full original-paper proofs remain unreviewed.
