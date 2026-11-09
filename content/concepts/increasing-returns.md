---
slug: increasing-returns
title: "Increasing returns: technology, scale economies and market structure"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2008]
---

# Increasing returns: technology, scale economies and market structure

## Definitions that must not be conflated

Increasing returns to scale in production mean that multiplying **all relevant variable inputs** by a common factor raises feasible output by more than that factor over a specified range. Economies of scale in cost mean that average cost falls as output increases. They are connected in many models but not identical in every environment: input prices, fixed operating requirements, congestion, capacity, learning and product mix determine whether the two concepts align. External economies of scale arise when one firm's cost falls as the industry or locality expands, whereas internal economies accrue within a particular firm.

Classical trade models emphasized differences in productivity and factor endowments. Krugman's 1979 and 1980 research showed how internal increasing returns, imperfect competition and differentiated goods can generate gains from exchange even when countries are otherwise similar. The concept also matters for market organization and agglomeration, but an observed large firm is not by itself evidence of an increasing-returns technology.

## A production-function definition

For a technology $Y=f(K,L)$ with capital $K$ and labor $L$, local returns to scale can be explored by comparing $f(tK,tL)$ with $t f(K,L)$ for $t>1$. For a Cobb–Douglas example,

$$
Y=AK^{\alpha}L^{\beta},\qquad
f(tK,tL)=t^{\alpha+\beta}f(K,L).
$$

If $\alpha+\beta>1$, output expands more than proportionally when both inputs are scaled. At $\alpha+\beta=1$ returns are constant and below one they are decreasing. This calculation assumes the production function accurately represents the chosen range. A high observed production elasticity may reflect selection, factor-quality variation, unmeasured capital or market power rather than a literal technological law.

## A fixed-cost illustration and the cost benchmark

A different, tractable model has cost $C(q)=F+cq$ for $q>0$, with $F,c>0$. Marginal cost is $MC=c$ and average cost is

$$
AC(q)=\frac{F}{q}+c,\qquad \frac{dAC}{dq}=-\frac{F}{q^2}<0.
$$

Thus average cost declines while a fixed setup expense is spread across more output. If producing at two separate plants requires paying $F$ twice, a single plant that can serve the full output at the same marginal cost saves one fixed cost. The economic advantage depends on its capacity, geography, transport cost and reliability constraints. A highly concentrated plant may be cheaper to operate but create supply-chain vulnerabilities.

## Solved example 1: spreading fixed cost

Take constructed $F=100$ and $c=5$. At $q=10$, total cost is $150$ and average cost is $15$. At $q=20$, total cost is $200$ and average cost is $10$. Scaling output by two increases cost by only $200/150=4/3$, not by two, because the original setup is used more intensively. This demonstrates scale economies across these two quantities, not a claim that all productive inputs can be scaled freely or that a real firm can double production without new equipment.

## Solved example 2: one plant versus two plants

Suppose each of two independent plants would produce ten units using the same cost function. Total separate cost is $2(100+5\cdot10)=300$. One plant producing 20 units costs $100+5\cdot20=200$, a saving of $100$. If serving the second location adds $120$ in transportation or congestion expense, the single-plant alternative costs $320$ and is no longer cheaper. Cost subadditivity must therefore be evaluated using the full production-and-delivery technology, not just factory accounting.

## Internal returns and international trade

Internal economies can create a cost advantage to specializing in a subset of varieties. If two countries integrate their markets, firms may produce at larger scale while consumers gain access to foreign varieties. A standard monopolistic-competition model gives each firm a markup to finance fixed costs and generates trade in different brands even when comparative advantage is absent. The result requires sufficient openness, manageable trade costs, demand for variety and a stable equilibrium with viable entry. It does not mean every small country will specialize beneficially, nor that production concentration is equally valuable when transport and environmental costs are high.

External economies instead create location or industry spillovers: supplier networks, pooled labor skills and shared knowledge can lower many firms' costs. When the source is external, an individual firm may face a price-taking environment even though aggregate production has increasing returns. Path dependence and spatial concentration may then be important, but coordination failures and policy tradeoffs differ from those for a single fixed-cost bottleneck.

## Counterexamples and welfare risks

Scale economies can disappear when production exceeds optimal plant capacity, distribution becomes expensive, managerial attention is strained or capital must be renewed. If all inputs double while output merely doubles, technology is constant returns, even if one accounting line classified as overhead remains fixed in the short run. A firm may possess high markups because entry is prohibited rather than because costs fall with scale. Conversely, open competition between differentiated products can persist despite fixed costs and positive markups.

Scale effects create a tradeoff between productive efficiency and pricing power. A single provider can minimize cost yet restrict output; splitting infrastructure can sacrifice productive scale but improve resilience or competition. Network access regulation and wholesale tariffs may separate the monopoly production stage from retail rivalry. See [natural monopoly access](natural-monopoly-access.md), [market power](market-power.md), and [monopolistic competition](monopolistic-competition.md).

## Evidence and methodology

Researchers estimate cost curves using plant-level quantity, input prices, fixed and variable expenditures, capital vintage and plant utilization. Output and productivity are endogenous: better firms grow, and demand shocks change measured utilization. Separating scale economies from learning-by-doing, technological change, product quality and price discrimination requires explicit identification. Multi-product producers need cost allocation methods that do not simply assume every product shares the same fixed-cost pool. Cross-country evidence should consider exchange rates, logistics, tariffs and whether firms choose which markets to serve.

The resulting welfare questions are distributional as well as aggregate. Larger markets may offer consumers cheaper goods while local producers and workers bear adjustment costs. Industrial policies intended to nurture scale economies can encourage protected inefficiency when support is indefinite or selection is politically distorted. Empirical evaluation should distinguish long-run productivity gains from transfers, rent seeking and short-run plant closures.

## Sources and further reading

- [Krugman (1979), *Increasing Returns, Monopolistic Competition, and International Trade*](https://doi.org/10.1016/0022-1996(79)90017-5): trade with scale economies and product differentiation.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://ideas.repec.org/a/aea/aecrev/v70y1980i5p950-59.html): additional mechanisms for trade patterns.
- [2008 Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/2008/krugman/lecture/): award-linked research context; not a substitute for checking the formal articles.

For applications, follow [intra-industry trade](intra-industry-trade.md), [love of variety](love-of-variety.md), and the [2008 research chapter](../chapters/2008.md).

## Assessment with worked solutions

**Exercise 1.** For $Y=K^{0.7}L^{0.5}$, what is the factor when both inputs double? **Solution:** $2^{1.2}\approx2.297$, exceeding two, so this specified production function has increasing returns to scale.

**Exercise 2.** With $F=80$, $c=4$, compute average cost at $q=20$ and $q=40$. **Solution:** $AC(20)=8$ and $AC(40)=6$.

**Exercise 3.** Does one existing supplier automatically imply natural monopoly? **Solution:** no. Entry may be blocked by regulation or conduct; cost subadditivity must be evaluated over relevant output and delivery alternatives.

## Editorial boundary

The calculations are constructed and **not peer-reviewed**. Production-function elasticities, distinctions among plant and sector returns, and cited original proofs require expert review. No real-world case for tariffs, subsidies or concentration follows from fixed-cost arithmetic alone.
