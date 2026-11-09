---
slug: economic-geography
title: "Economic geography: increasing returns, transport costs and regional development"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2008]
---

# Economic geography: increasing returns, transport costs and regional development

**Definition.** Economic geography studies the location of production and people, including why some regions become manufacturing cores and others remain peripheral. In the “new economic geography” tradition, increasing returns, transport costs and the geographic distribution of expenditure can create mutually reinforcing location decisions. The approach complements—not replaces—natural-resource, institutional and historical explanations of settlement. See [agglomeration economies](agglomeration-economies.md), [home-market effects](home-market-effect.md) and [institutional persistence](institutional-persistence.md).

## 1. Price indexes and market access

Imagine an economy with $N$ differentiated manufactured varieties, each priced at the mill at $p$, CES substitution elasticity $\sigma>1$, and iceberg shipping factor $\tau>1$ between regions. If region A produces $n_A$ varieties and B produces $N-n_A$, its manufactured price index is

$$
P_A=\left[n_Ap^{1-\sigma}+(N-n_A)(\tau p)^{1-\sigma}\right]^{1/(1-\sigma)}.
$$

The analogous $P_B$ reverses local and remote producer counts. The CES index falls when nearby varieties increase, making the region more attractive in real purchasing-power terms, all else equal. This is a *forward linkage*: residents gain cheaper access to differentiated goods produced locally. Firms may choose the high-expenditure region to reduce shipping costs, a *backward linkage*. When workers' location itself changes expenditure, the two effects reinforce one another.

## 2. Fully worked two-region price-index example

Let $N=10$, $p=1$, $\sigma=5$, $\tau=1.25$, $n_A=8$ and $n_B=2$. The shipping weight is $\tau^{1-\sigma}=1.25^{-4}=0.4096$, so

$$
P_A=(8+2\times0.4096)^{-1/4},\quad P_B=(2+8\times0.4096)^{-1/4}.
$$

Region A's manufacturing index is lower because more varieties avoid the iceberg wedge. This is a **conditional purchasing-power illustration**; it neither proves all workers migrate to A nor solves the full core–periphery model. Nominal wages, land prices, agricultural income and the profits of relocating firms may overturn the apparent advantage. If the traded-goods expenditure share is small, the manufactured-price advantage has limited influence on overall real consumption.

## 3. Circular causation and equilibrium stability

In a complete core–periphery environment, a prospective firm's profit depends on local demand and competition, workers migrate according to real wages, and their migration changes future demand. A schematic adjustment law for the fraction $s$ of mobile labor in A is

$$
\dot s=\kappa s(1-s)\big[\omega_A(s)-\omega_B(s)\big],\qquad\kappa>0,
$$

where $\omega_r$ is the region's equilibrium real reward. Fixed points include corners and any interior allocation with equal real wages. To assess whether an interior point is stable, evaluate the derivative of $\omega_A(s)-\omega_B(s)$ there: positive derivative under this migration law makes it unstable, while negative makes it stable. This local stability result depends on the wage and price systems used to define $\omega$; the schematic migration equation alone does not establish which pattern occurs.

Large enough trade costs can make serving small local markets valuable, sustaining dispersion. Lower but positive trade costs can allow firms to concentrate in one market while serving the other. Nearly frictionless trade can also reduce location incentives because market access is similar everywhere. It is therefore wrong to claim that the least transport cost always produces the most concentration without specifying the rest of the model.

## 4. Transport investments and regional policy

A new railway or bridge changes relative accessibility. Its gains depend not only on lower shipment cost but on induced entry, rents, competition, and worker migration. A region that becomes easier to serve from an existing core may lose local factories even as consumers gain lower prices. Conversely, better accessibility can make remote firms viable exporters. The sign of local employment impact is not guaranteed by the sign of the transport-cost improvement. Aggregate gains and local redistribution should be reported separately.

Agglomeration can persist because investment is sunk and supplier networks take time to rebuild. Historical industrial location therefore matters, but persistence alone does not prove path-dependent multiple equilibria: a location may remain productive because its first-nature attributes are genuinely durable. Institutions, housing supply, education and public infrastructure interact with market access. [Institutions](institutions.md) and [knowledge spillovers](knowledge-spillovers.md) are complements to geography, not rival one-factor explanations.

## 5. Evidence and identification

An empirical researcher should distinguish employment concentration from productivity, and nominal earnings from local real income. Infrastructure investments may target growing locations, creating reverse causality. Long-run migration adjusts the composition of the workforce; controlling for population after a policy can block a causal channel rather than remove confounding. Spatial spillovers also violate assumptions of independent treatment across neighborhoods: a factory relocation affects both the source and destination regions.

A credible transport-policy evaluation needs travel-time changes, firm location histories, rents and land prices, worker and consumer outcomes, and a specified comparison region. [Synthetic control](synthetic-control.md) and [difference-in-differences](difference-in-differences.md) can help in particular designs, but neither eliminates simultaneous nationwide trade shocks or interference automatically.

## 6. Solved problems and counterexamples

**A.** With the sample prices above, what is the price-index ratio? **Solution:** compute $(8.8192)^{-1/4}/(5.2768)^{-1/4}=(5.2768/8.8192)^{1/4}$; it is below one, meaning manufactured goods are cheaper at A conditional on unchanged mill prices.

**B.** If $\tau=1$, does the number of local varieties matter to the index? **Solution:** $P_A=P_B=(Np^{1-\sigma})^{1/(1-\sigma)}$. When varieties are freely traded and priced equally, location alone does not create a manufactured-price advantage in this expression.

**C.** Suppose real-wage advantage near $s=0.5$ is $\omega_A-\omega_B=0.3(s-0.5)$. Is an equal split locally stable? **Solution:** no; a small positive shock to $s$ makes A even more attractive, so the migration rule amplifies the deviation.

**D.** A city grows after a port expansion. Has a forward linkage been proven? **Solution:** not from population growth alone. The effect could operate through trade, construction employment, land speculation or an unrelated productivity trend. One needs measured prices and plausible identification of the mechanism.

## 7. Sources and scope

[Krugman (1991), “Increasing Returns and Economic Geography”](https://doi.org/10.1086/261763), provides the canonical core–periphery framework; [Fujita, Krugman and Venables (1999)](https://doi.org/10.7551/mitpress/6389.001.0001) synthesize locations, cities and trade. [The 2008 Nobel chapter](../chapters/2008.md) develops the broader theoretical setting. The numerical CES example is a teaching construction, not an empirical replication of industrial geography. See [home-market effects](home-market-effect.md), [iceberg trade costs](iceberg-trade-costs.md), and [market access](market-access.md).


## 8. Extra problem: interpreting an observed real-wage advantage

Let the CES manufactured price index be $P_A=.58$ and $P_B=.66$ for a toy comparison, while nominal manufacturing wages are $w_A=100$ and $w_B=108$. The manufactured-goods purchasing power ratio is $(w_A/P_A)/(w_B/P_B)=(100/.58)/(108/.66)\approx1.054$. Despite lower nominal wages, A offers about 5.4% more *manufactured consumption* per unit of wage. This would not be the overall real-wage ratio if agriculture, services, housing and amenities differed. In practice, measured wage differences may be compensating for commuting, risk or local disamenities. This is a reason not to identify migration pressure directly with a single product price index.

A more complete empirical exercise would construct a cost-of-living index containing nontraded housing and services, then compare wages for observationally similar workers and follow movers. If firms relocate, the change in supplier access also alters intermediate-input prices rather than just final consumption. These general-equilibrium linkages can change the sign of a regional employment result. A targeted transport subsidy should be evaluated with both consumer and producer linkages and its financing cost, not solely the number of new factories near the investment.
