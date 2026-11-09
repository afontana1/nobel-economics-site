---
slug: core-periphery-instability
title: "Core–periphery instability: increasing returns and geographic concentration"
status: substantive-first-pass-unreviewed
revision: v5.2
related_prize_years: [2008, 1993]
---

# Core–periphery instability: increasing returns and geographic concentration

## The spatial economic question

**Core–periphery instability** describes circumstances in which an initially balanced allocation of mobile manufacturing activity across regions is not self-correcting: a small concentration in one place increases that place's attractiveness, causing more activity to move there. Paul Krugman's 1991 core–periphery model linked this feedback to increasing returns, product differentiation, transport costs and spending by mobile manufacturing workers. The mechanism underpins new economic geography but does not predict that every economy must concentrate all industry in one city. See [market access](market-access.md), [CES preferences](ces-preferences.md), [path dependence](path-dependence.md) and the [2008 chapter](../chapters/2008.md).

The key forces oppose each other. Firms can reach a large local market while economizing on shipping costs, attracting more workers and enlarging demand further. Against concentration, remote consumers must be served at transport cost, immobile buyers remain in the periphery, and competition or land costs may favor dispersion. Stability depends on parameters, institutional frictions and equilibrium wages, not a categorical preference for cities over rural areas.

## The price-index channel

Suppose manufactured varieties have a common elasticity of substitution $\sigma>1$. In a stylized CES market, the cost of purchasing the manufacturing composite in region $r$ can be expressed as

$$
G_r=\left[\sum_s n_s(p_s T_{sr})^{1-\sigma}\right]^{1/(1-\sigma)},
$$

where $n_s$ varieties are produced in region $s$, $p_s$ is their factory-gate price and $T_{sr}\ge1$ is an iceberg trade-cost factor to destination $r$. Greater access to cheap varieties lowers the price index. Because people care about real purchasing power, differences in $G_r$ can influence where mobile workers choose to live. Firms, in turn, choose locations with accessible consumers. This creates a circular-causation channel. The formula is an illustration of the price-index mechanism, not a complete solution of Krugman's wage and location equilibrium.

## Worked example 1: access to differentiated varieties

Take two regions, with three varieties in A and one in B. Suppose all factory-gate prices are 10, trade costs are 1 locally and 2 across the border, and $\sigma=2$. In A, the sum inside the brackets is $3/10+1/20=0.35$, so $G_A=0.35^{-1}\approx2.857$. In B, the sum is $1/10+3/20=0.25$, so $G_B=4$. The manufacturing bundle costs less in A under this normalization, showing how geographic concentration can enhance local market access. Neither index is a price per single variety; it is the CES unit expenditure for the aggregate under the specified preference normalization.

If trade costs fall to 1 everywhere, both regions access the same four varieties at the same delivered price and their CES price indices coincide at $[4/10]^{-1}=2.5$. That removes this particular price-index disadvantage but does not prove spatial wages or firm locations must equalize, because other forces remain. In some models lower trade costs can first increase concentration and later encourage dispersion as conditions change.

## A deliberately reduced-form stability condition

To isolate local feedback, let $x\in[0,1]$ be the fraction of mobile manufacturing workers in region A. Suppose the difference in real reward between A and B is approximated near symmetry by $\Delta(x)=(a-d)(2x-1)$, where $a$ measures agglomeration feedback and $d$ dispersion forces. Adjustment can be written as

$$
\dot x=\mu x(1-x)\Delta(x),\qquad\mu>0.
$$

At $x=1/2$, the system is stationary. If $a>d$, a small positive perturbation makes $\Delta>0$ and draws further workers to A; a negative perturbation draws them to B. The symmetric allocation is locally unstable. If $a<d$, the sign reverses and symmetry is stable. This linearized imitation dynamic is a transparent teaching construction, not the original paper's closed-form breakpoint theorem. A full structural model determines $a$ and $d$ endogenously from demand, technology and geography.

## Worked example 2: the direction of migration

Let $a=3$, $d=2$, $\mu=1$. At $x=0.55$, the reward difference is $(3-2)(1.1-1)=0.1$ and the rate of change is $0.55(0.45)(0.1)=0.02475$, positive. At $x=0.45$, $\Delta=-0.1$ and $\dot x=-0.02475$, so the small asymmetry grows in the opposite direction. If instead $a=1$ and $d=2$, $\Delta(0.55)=-0.1$ and the same perturbation shrinks. The sign of the net force, not a predetermined preference for the larger city, governs stability in this simplified example.

Such equations can suggest qualitative patterns but do not directly estimate migration rates. An observed regional share may change because of differences in births, firm survival, trade policy, zoning and the classification of manufacturing activities. Empirical work should model the source of mobility and the time scale rather than fit a deterministic adjustment coefficient to arbitrary data.

## The structural research program

New economic geography typically joins increasing returns at the firm level with monopolistic competition, differentiated products, iceberg trade costs and at least one immobile factor or population. A firm's location affects prices and incomes faced by consumers in both regions; migration changes expenditure, wages and variety access. Solving equilibrium requires checking goods-market clearing, labor movement, profit conditions and prices simultaneously. Holding nominal wages fixed while changing the number of firms can generate a suggestive price-index calculation but is not yet a consistent full spatial equilibrium.

Agglomeration forces may create multiple equilibria, hysteresis and sudden changes when costs pass thresholds. Hysteresis means reversing the shock need not immediately reverse the location pattern because the installed base of firms, workers and infrastructure has changed. Yet not every positive feedback delivers permanent lock-in; high local rents, congestion and policy responses can limit concentration. Welfare assessment is particularly complex because gains from variety and productivity can coexist with rising housing costs and regional inequality.

## Empirical and policy limitations

Researchers can investigate trade-cost reductions, transportation-network expansions or demand shocks to test market-access mechanisms. But infrastructure is often built in economically promising corridors, and migration responds to simultaneous amenities and policy changes. A compelling design should distinguish cause from anticipatory investment, use prices as well as quantities, and consider nearby areas affected indirectly. A successful hub is not by itself evidence of an unstable symmetric equilibrium.

Spatial policy may reduce coordination barriers in lagging regions, improve transport links or address congestion in leading cities. However, subsidizing a cluster can merely shift activity from another region rather than increase national productivity. Impacts must be evaluated with housing, environmental costs, worker mobility and the distribution of tax burdens. Failing to include immobile households would miss a central part of the original core–periphery tension.

## Source-to-claim map

- [Krugman (1991), *Increasing Returns and Economic Geography*](https://doi.org/10.1086/261763): original core–periphery mechanism, published in *Journal of Political Economy*.
- [North (1990), *Institutions, Institutional Change and Economic Performance*](https://doi.org/10.1017/CBO9780511808678): complementary historical persistence, not a source of the spatial CES model.
- [Arthur (1989), technology lock-in](https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html): path-dependence analogy, distinct from geographic equilibrium.

## Exercises and worked solutions

**Exercise 1.** With $\sigma=2$ and two local varieties priced 5 with no trade, find $G$. **Solution:** $[2/5]^{-1}=2.5$ under the stated CES normalization.

**Exercise 2.** For $a=2,d=3,\mu=1,x=0.6$, calculate $\dot x$. **Solution:** $\Delta=(-1)(0.2)=-0.2$ and $\dot x=0.6(0.4)(-0.2)=-0.048$; the deviation shrinks.

**Exercise 3.** Does a lower local CES price index prove that all workers will relocate there? **Solution:** No. Nominal wages, housing, immobile households, nonmanufactured goods, migration costs and equilibrium feedback must also enter the location decision.

## Editorial status and provenance

**Version 5.2, unreviewed teaching manuscript (9 November 2026).** All numerical examples are hypothetical teaching constructions, not measured historical observations or results replicated from the cited publications. References support the research question and attribution; checking publisher records is not a full paper audit. Independent scholarly, historical-data and mathematical review is required before treating this article as authoritative.
