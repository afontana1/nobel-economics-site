---
slug: market-access
title: "Market access: reachable demand, trade costs and economic geography"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2008]
---

# Market access: reachable demand, trade costs and economic geography

## The demand available to a location

**Market access** describes how attractive a production location is because it can sell to customers across destinations at feasible costs. A firm in a large nearby consumer market may face lower delivery costs than a distant competitor, but access also depends on the **purchasing power of customers** and the **competition from other producers**. In new economic geography and quantitative trade, market access can enter wage, revenue and location equations. It is not identical to the population of the nearest city or the sum of kilometers to capitals. Related foundations are [CES preferences](ces-preferences.md), [CES price index](ces-price-index.md), [agglomeration economies](agglomeration-economies.md), [core–periphery instability](core-periphery-instability.md), and the [2008 Nobel chapter](../chapters/2008.md).

Historically, economic geography considered transportation, central places and the spatial distribution of economic activity. Krugman's 1991 model showed how increasing returns, mobile demand and transport costs might make industrial activity concentrate endogenously. Subsequent research by Redding and Venables connected structurally measured access to markets and suppliers to cross-country income differences. Their work does not imply that observed income differences have a single geographic cause or that one elasticities formula identifies causal impacts of a road.

## A market-access expression derived from CES demand

Let destination $d$ spend $E_d$ on a manufactured CES composite with elasticity $\sigma>1$, price index $P_d$, and iceberg trade factor $\tau_{rd}\ge1$ for goods shipped from origin $r$ to $d$. A variety produced in $r$ at factory-gate price $p_r$ reaches consumers at $p_r\tau_{rd}$. CES demand gives its destination revenue as

$$
R_{rd}=E_d\left(\frac{p_r\tau_{rd}}{P_d}\right)^{1-\sigma}.
$$

Summing across destinations and factoring out the origin's price term yields

$$
R_r=p_r^{1-\sigma}\underbrace{\sum_d E_d\tau_{rd}^{1-\sigma}P_d^{\sigma-1}}_{MA_r}.
$$

The bracketed $MA_r$ is one **nominal market-access index** under this particular CES and trade-cost setup. Each destination's expenditure is weighted by delivery frictions and the price competition captured by $P_d$. Lower $P_d$ reflects more intense or cheaper competitor supply, reducing a firm's revenue from a given factory price in that destination. In a full model, wages, firm counts, incomes and price indices are determined jointly, so treating them as fixed is only a partial-equilibrium comparison.

The units and scale of $MA_r$ depend on the CES normalization and how prices are measured. Indices can be useful for comparative statics while being incomparable across data definitions. A producer's **market access** measures customers; its **supplier access** or input-sourcing access measures reachable intermediate goods and their effective costs. The latter can raise productivity or lower variable costs even when the producer's own customer market is unchanged.

## Worked example 1: destination size and delivery costs

Suppose there are two destinations with expenditure $E_A=100$, $E_B=80$ and CES price indices $P_A=P_B=2$. Let $\sigma=3$. From producer A, domestic iceberg trade cost is 1 and foreign delivery factor is 2. Market access is $MA_A=100(1)^{-2}(2)^2+80(2)^{-2}(2)^2=400+80=480$. Producer B faces the reversed pattern and has $MA_B=100(2)^{-2}(2)^2+80(1)^{-2}(2)^2=100+320=420$.

Holding its factory-gate price, costs and variety characteristics fixed, producer A would have a larger demand shifter. But this does **not** prove A must have higher equilibrium wages or a larger population: those outcomes depend on production, entry, migration, other goods and housing or land constraints. If $P_A$ or $P_B$ changes in response to firm entry, the initial advantage can shrink or reverse. The arithmetic is intentionally conditional rather than a solved core–periphery equilibrium.

## Worked example 2: a transport improvement

Take $\sigma=2$ and normalize both destinations' $P$ to 1. A producer has local expenditure 100 at $\tau=1$ and external expenditure 60 initially reached with $\tau=2$. The market-access index is $MA=100+60/2=130$. If a shipping improvement reduces the external factor to $1$, the mechanical index rises to $160$, a gain of $30/130\approx23.08\%$. The cost reduction is partly equivalent to expanding the firm's reachable customer market.

This does not imply a 23.08% rise in real GDP or profits. Shipping infrastructure may have construction and maintenance costs, competitors may use it too, and firms can adjust prices. It might also increase residents' access to imported inputs and final goods, thereby shifting both sides of the market. A rigorous counterfactual needs to update trade flows, factor markets and price indices rather than repeat the static calculation as a national forecast.

## Supplier access, factor mobility and feedback

Imagine an assembler whose variable cost falls when it can buy parts from many producers at low delivered prices. It may prefer to locate near the supplier network even when its final customers live elsewhere. If the assembler moves to the hub, its workers increase local demand, which can attract more suppliers. Positive feedback can support agglomeration, but high rents, congestion, immobile demand and different skill requirements can offset it. In a model with multiple equilibria, history and expectations may select among locations; market access is one mechanism, not a universal deterministic destiny.

A trade-cost reduction can have different spatial consequences at different starting conditions. It may make a peripheral plant viable by allowing access to a core market, or it may reinforce production in the core by extending the core firm's reach. Neither sign is guaranteed without the rest of the structural model. This is one reason why identifying *where* infrastructure is built matters: governments and firms often choose already promising corridors, so a simple regression of wages on roads suffers from selection bias.

## Empirical identification and policy limits

Empirical work can combine bilateral trade flows, transport time, destination expenditure, sectoral prices and firm locations to construct model-consistent access variables. But distance alone does not measure actual logistics costs, customs barriers, reliability or service quality. Estimated trade frictions can also absorb unobserved preferences and historical ties. Price indices are especially difficult to measure in sparsely sampled destinations, where assumptions about the set of available varieties become important.

Credible inference may exploit the timing and route placement of infrastructure, topography, border reforms or transport shocks, while checking the exclusion assumptions and spillovers to other regions. An improvement that appears beneficial locally can displace output elsewhere. A national welfare assessment therefore considers workers who cannot move, housing affordability, environmental costs, government budgets and changes in consumer purchasing power. The fact that a place has high calculated market access is not itself a recommendation to subsidize every firm located there.

A useful counterexample is an isolated resource extraction operation selling valuable output worldwide at high margins despite few local consumers. Its economic viability depends on resource rents and technology, not necessarily dense customer access. Another is a large city with severe port congestion: population alone may exaggerate market access if delivered costs are high. Structural access measures become meaningful only when their assumptions, units and competitor effects are disclosed.

## Source-to-claim map

- [Krugman (1991), *Increasing Returns and Economic Geography*](https://doi.org/10.1086/261763): core–periphery location incentives, demand linkages and transport costs.
- [Redding and Venables (2004), *Economic Geography and International Inequality*](https://doi.org/10.1016/j.jinteco.2003.07.001): empirical structural linkage between geography of demand, input supply and incomes; not a randomized causal design.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://www.jstor.org/stable/1805774): differentiated-goods demand and home-market framework.

## Exercises and worked solutions

**Exercise 1.** In example 1, calculate $MA_B$. **Solution:** $100(2)^{-2}4+80(1)^{-2}4=100+320=420$.

**Exercise 2.** If all else stays fixed, what is market access when two destinations each spend 50, both have $P=1$, $\sigma=2$, and trade factors 1 and 2? **Solution:** $50+50/2=75$.

**Exercise 3.** Why can opening a road reduce one region's manufacturing employment? **Solution:** It also improves access for competing firms elsewhere; prices, wages, input sourcing and entry adjust in general equilibrium. A partial-equilibrium demand shifter does not fix the final sign.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** Examples and geographic quantities are hypothetical. Bibliographic identities were checked, but structural estimation, equilibrium existence, historical causality and infrastructure impact claims require independent scholarly review.
