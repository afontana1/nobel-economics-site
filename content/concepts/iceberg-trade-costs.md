---
slug: iceberg-trade-costs
title: "Iceberg trade costs: delivered prices and the elasticity of trade"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2008, 1999]
---

# Iceberg trade costs: delivered prices and the elasticity of trade

**Definition.** Iceberg costs represent transportation, information or border frictions as a loss of units between origin and destination: shipping $\tau\geq1$ units delivers one. They are a tractable accounting device, not a literal claim that every trade barrier destroys physical goods. They matter because the delivered price enters both consumer demand and the location decisions of firms. See [comparative advantage](comparative-advantage.md), [multilateral resistance](multilateral-resistance.md), [heterogeneous-firms trade](heterogeneous-firms-trade.md), and the [2008 Nobel chapter](../chapters/2008.md).

## 1. Technology, prices and resource feasibility

If an exporter produces $q_s$ units and only $q_d=q_s/\tau$ reach the buyer, the delivered resource cost per unit is $\tau c$, where $c$ is the factory unit cost. With a constant ad valorem markup $\mu$ over marginal cost, the delivered buyer price is

$$
p_{ij}=\mu\tau_{ij}c_i,\qquad \tau_{ii}=1.
$$

This expression presumes that the margin remains unchanged and that iceberg costs apply to variable production costs. A tariff instead creates government revenue that can be rebated or spent, and an import quota can generate rents. A single $\tau$ cannot reproduce those fiscal consequences. A cost of complying with standards may be fixed rather than proportional. These distinctions matter in welfare accounting and the empirical interpretation of estimated trade-cost parameters.

## 2. CES demand and a transparent elasticity

Consider differentiated varieties with elasticity of substitution $\sigma>1$. For nominal expenditure $E$, the CES price index is $P=[\sum_k p_k^{1-\sigma}]^{1/(1-\sigma)}$. Nominal spending on variety $i$ is

$$
x_i=E\left(\frac{p_i}{P}\right)^{1-\sigma}.
$$

Substituting $p_i=\mu\tau_i c_i$ shows an *own-price conditional* trade-cost elasticity of $1-\sigma$, **holding aggregate expenditure, the factory cost and the overall price index fixed**. In general equilibrium, those quantities respond, so this partial derivative is not the total effect of a trade agreement. Identical-looking changes in bilateral iceberg costs need not produce identical trade responses across all source countries.

## 3. Worked trade-cost counterfactual

Choose a synthetic producer with price $p_i=1$ at the factory, $\tau=1.25$, and substitution elasticity $\sigma=5$. For a fixed import-market index and expenditure, the variety's spending weight relative to an otherwise identical costless-to-ship variety is

$$
\tau^{1-\sigma}=1.25^{-4}=0.4096.
$$

A $10\%$ reduction in $\tau$ takes it to $1.125$. The spending ratio becomes $0.9^{-4}\approx1.5242$ times its former value, **conditional** on the other CES variables remaining fixed. The result is a $52.4\%$ increase in *nominal spending on this variety*, not automatically the same increase in physical imports or aggregate welfare. At a lower delivery price, physical units delivered respond with the quantity elasticity $-\sigma$, whereas exporter quantities additionally include the iceberg shipping factor.

Shipping 125 produced units with $\tau=1.25$ delivers 100; with $\tau=1.125$ the same production delivers $111.11$. Those quantities refer to a fixed shipment, a different counterfactual from a firm's endogenous response to cheaper delivery. Mixing them without specifying the choice variable is an easy modeling error.

## 4. Firm entry, product variety and selection

A CES monopolistic-competition model with a fixed export cost $f_X$ treats a destination as profitable only if operating profit covers $f_X$. With variable elasticity of substitution $\sigma$, a standard constant-markup benchmark has operating profit equal to revenue divided by $\sigma$. Lower $\tau$ raises destination revenue, so some previously nonexporting firms cross the entry threshold. An apparently modest change in delivered prices can therefore induce both *intensive-margin* increases by existing exporters and *extensive-margin* additions of new varieties.

The threshold depends on foreign demand, productivity and the fixed export cost; it is not pinned down by $\tau$ alone. See [heterogeneous firms in trade](heterogeneous-firms-trade.md) and [market access](market-access.md). A long-run model also allows wages, prices and the number of firms to change. A model that holds all of them fixed should be described as partial equilibrium.

## 5. What counts as a trade cost empirically?

Empirical studies often infer bilateral trade frictions from trade flows using structural gravity, but these are composite residuals unless cost components are observed independently. Distance, common language, customs enforcement, logistics quality, communication and regulatory differences can all correlate with estimated frictions. Prices of individual goods differ because of quality and firm markups as well as costs. A fitted elasticity may aggregate very different sector-level technologies and elasticities; imposing a single $\sigma$ can distort incidence results.

The trade-cost parameter also cannot be assumed symmetric. Shipping from country $i$ to $j$ can be more expensive than the reverse journey because of port congestion, transit networks or directional regulatory restrictions. Origin-specific shocks can affect relative attractiveness of all suppliers. Changes in the [multilateral resistance](multilateral-resistance.md) price terms mediate these adjustments.

## 6. Solved problems and failure cases

**Exercise A.** $\tau=1.5$. How many units must depart to deliver 80? **Solution:** $1.5\times80=120$ produced units. The 40 lost units are not tax revenue.

**Exercise B.** Set $\sigma=4$ and cut $\tau$ by 20% without changing the price index. What happens to nominal import spending? **Solution:** the conditional ratio is $0.8^{1-4}=0.8^{-3}=1.953125$, a $95.3\%$ increase. This is *not* a general-equilibrium bilateral trade prediction.

**Exercise C.** A tariff collects $10$ per unit on 100 imports. Can a higher iceberg factor reproduce both consumer prices and the government's revenue? **Solution:** it may match the buyer price in a reduced form, but not the $1,000$ fiscal transfer; welfare accounting requires separate tax and resource cost terms.

**Exercise D.** If the export market has a fixed entry expense, does reducing $\tau$ always raise the measured shipments of every incumbent? **Solution:** no. Firm exit, competing varieties, and changes in price indexes or wages can offset a partial-equilibrium increase. The elasticity calculation by itself is not a theorem about each firm in equilibrium.

## 7. Research record and linked reading

[Krugman (1980)](https://www.jstor.org/stable/1805774) uses transport costs in differentiated-product trade, while [Anderson and van Wincoop (2003)](https://doi.org/10.1257/000282803321455214) clarify general-equilibrium trade resistance. [Melitz (2003)](https://doi.org/10.1111/1468-0262.00467) explains firm selection. These are research identities, not claims that the synthetic numbers reproduce published estimates. See [CES price index](ces-price-index.md), [intra-industry trade](intra-industry-trade.md) and [the 2008 prize chapter](../chapters/2008.md). **Status:** substantial first-pass teaching treatment; full empirical calibration and theorem verification remain open.


## 8. Additional calculation: elasticity, units and incidence

Suppose one shipment's factory price is $8$, $\tau=1.25$, and the firm holds its markup at one, purely for accounting. The delivered unit cost is $10$. If trade logistics lower $\tau$ to $1.125$, the delivered unit cost is $9$, a 10% decline. Importers may retain some of this gain if suppliers have market power; consumers need not receive the full $1$ price reduction. The tariff analogue is different: an ad valorem 25% tariff on a factory price of $8$ would also produce a buyer price of $10$, but the importer government collects $2$ per purchased unit instead of resources being absorbed by shipping. A proper welfare simulation therefore breaks delivered prices into factory cost, resource-intensive logistics, markups and tax wedges.

The elasticity $1-\sigma$ refers to *spending* conditional on $P$ and $E$. Quantity per delivered unit has elasticity $-\sigma$: differentiating $q_i=E p_i^{-\sigma}P^{\sigma-1}$ gives $\partial\log q_i/\partial\log\tau_i=-\sigma$ holding other objects fixed. Exporter-side quantity produced is $\tau_i q_i$, whose conditional elasticity is $1-\sigma$; thus it may grow less rapidly than quantity delivered when logistics improve. This separates three quantities that are often casually equated: customs value, foreign consumption and origin production. A careful dataset should state which it actually measures.
