---
slug: multilateral-resistance
title: "Multilateral resistance: general-equilibrium gravity and relative trade barriers"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2008, 1999]
---

# Multilateral resistance: general-equilibrium gravity and relative trade barriers

**Definition.** A bilateral trade barrier matters not only in absolute terms but relative to the cost of buying from all other possible suppliers. Multilateral resistance summarizes this general-equilibrium outside-option effect. A country can trade little with a geographically close partner because other suppliers are even cheaper, or trade intensely with distant partners because alternatives are especially costly. The distinction is crucial to structural gravity, tariff counterfactuals, and [economic geography](economic-geography.md).

## 1. Structural gravity from CES expenditure

Suppose goods differentiated by origin enter a CES expenditure system with common elasticity $\sigma>1$, iceberg bilateral trade friction $\tau_{ij}$, and exporter origin production costs embedded in a price. A theoretical structural gravity expression is

$$
X_{ij}=\frac{Y_iE_j}{Y_W}\left(\frac{\tau_{ij}}{\Pi_iP_j}\right)^{1-\sigma},
$$

where $X_{ij}$ is spending by $j$ on products from $i$, $Y_i$ exporter output, $E_j$ destination expenditure, $Y_W$ world output, and $\Pi_i$ and $P_j$ are *outward* and *inward* multilateral resistance terms. The expression requires consistent accounting, a model for internal trade, trade-cost symmetry or an explicit asymmetric extension, and market-clearing restrictions. Resistance terms are solved jointly, not externally assigned to countries by geography alone.

The $“price-index” interpretation of $P_j$ emphasizes that a buyer compares the imported good with all available sources. The $\Pi_i$ term reflects demand for exporter $i$ across destinations. If every supplier faces an equal proportionate increase in a destination's bilateral barrier, relative competitiveness need not change as a single-pair regression implies.

## 2. Why a bilateral elasticity is incomplete

Holding multilateral terms fixed gives

$$
\frac{\partial\log X_{ij}}{\partial\log\tau_{ij}}=1-\sigma.
$$

But a policy that changes many $\tau_{ij}$ also changes $P_j$, $\Pi_i$, wages and possibly expenditure. Formally, a total derivative includes $(\sigma-1)d\log(\Pi_iP_j)$ in addition to the direct $(1-\sigma)d\log\tau_{ij}$ term. A large tariff applied universally has a different welfare effect from an identical bilateral tariff because outside options adjust.

If we treat exporter income and importer expenditure as unchanged, the ratio of two bilateral flows to the same destination obeys a conditional relative-price prediction. If their other exporter-side resistance terms are identical, increasing cost for one supplier shifts its share toward the other. When exporter resistance differs, comparing $\tau$ alone is insufficient even in this stylized model.

## 3. Numerical thought experiment

Let $\sigma=5$, $\tau_{ij}=1.20$, and *temporarily hold* $\Pi_iP_j=1.10$. The trade-cost multiplier relative to the frictionless-size benchmark is

$$
\left(\frac{1.20}{1.10}\right)^{-4}=\left(\frac{11}{12}\right)^4\approx0.7061.
$$

If the bilateral friction drops to $1.10$ while the resistance product remains $1.10$, the multiplier rises to one; that is a conditional increase of about $41.6\%$ in predicted bilateral spending. Yet it is not a legitimate whole-world counterfactual to fix every resistance term when every pair's cost changes. Inward/outward resistance and the equilibrium goods values must be recalculated. It is particularly misleading to multiply a countrywide tariff reduction by a fixed elasticity and call the result a comprehensive welfare estimate.

## 4. Market clearing and domestic flows

The theory imposes outward and inward expenditure adding-up constraints. In a balanced-trade benchmark, $\sum_jX_{ij}=Y_i$ and $\sum_iX_{ij}=E_j$. Domestic trade $X_{ii}$ is not a nuisance: it anchors how costly importing is compared with purchasing home products. An estimation sample containing only international links can therefore miss important outside options.

Bilateral-distance regressions that omit exporter-year and importer-year factors confound geographic frictions with overall access to markets. Fixed effects absorb some multilateral terms in gravity estimation, but they do not automatically solve endogeneity of policy or identify general-equilibrium welfare effects. A tariff may be imposed in response to a trade collapse or lobbying effort, producing reverse causality. Modern evaluations typically require an explicit intervention design or a well specified equilibrium counterfactual that is transparent about identification assumptions.

## 5. Interpretation, empirical practice and caveats

Structural gravity is valuable because it connects observed trade patterns to demand substitution and feasible production. It is less credible when product categories differ markedly in elasticity, customs data omit services or re-exports, or shipment value changes largely reflect exchange-rate valuation. Multilateral resistance in this model is not an observable national index independent of theory. Exact equivalence between fixed effects and the theoretical price indexes also depends on the chosen specification and accounting identities.

The famous international-border puzzle illustrates the danger of ignoring multilateral resistance. Anderson and van Wincoop (2003) argue that omitted relative trade resistance explains exaggerated border estimates in earlier naïve gravity regressions. Their empirical results are not the numerical toy example above. For a policy that changes migration, capital flows and industrial geography, gravity alone leaves out substantial channels. See [home-market effects](home-market-effect.md) and [market access](market-access.md).

## 6. Solved exercises

**Exercise A.** If $\sigma=4$ and cost rises by 10% in a *partial-equilibrium* calculation, what happens to bilateral spending? **Solution:** $1.1^{1-4}=1.1^{-3}\approx0.7513$, or about 24.9% lower, at fixed exporter/destination aggregates and resistance.

**Exercise B.** In the same model, trade costs and the product $\Pi_iP_j$ both double. What happens to the gravity cost factor? **Solution:** the ratio $\tau_{ij}/(\Pi_iP_j)$ is unchanged; conditional on $Y_i,E_j,Y_W$, its trade-cost multiplier does not change. The *general equilibrium feasibility* of the assumed changes would still have to be demonstrated.

**Exercise C.** Why is a regression of bilateral trade on distance with no exporter and importer controls usually inadequate for a structural elasticity? **Solution:** omitted market-size and alternative-partner costs can correlate with distance, so the coefficient mixes trade friction with multilateral resistance. Importer and exporter terms and defensible policy variation are necessary for a causal application.

**Exercise D.** A customs dataset doubles every nominal shipment value after an exchange-rate conversion change. Does this prove a fall in multilateral resistance? **Solution:** no. The units and valuation convention changed, not necessarily the underlying real trade costs or relative price indexes.

## 7. Sources, research boundaries and links

[Anderson and van Wincoop (2003)](https://doi.org/10.1257/000282803321455214) establish the influential structural gravity treatment of multilateral resistance; [Anderson (1979)](https://www.jstor.org/stable/1802501) provides an earlier theoretical gravity foundation. The [2008 prize chapter](../chapters/2008.md) connects trade costs with new trade and geography models. Related pages: [iceberg trade costs](iceberg-trade-costs.md), [comparative advantage](comparative-advantage.md), [heterogeneous firms](heterogeneous-firms-trade.md), [CES preferences](ces-preferences.md). **Status:** the numerical exercise is constructed; original estimates, equilibrium solutions, and historical interpretations require independent specialist evaluation.


## 8. Additional accounting exercise: adding up and interpretation

Suppose an importer spends 100 units on a sector, with bilateral supplier shares 50%, 30% and 20%. A policy simulation that increases the first supplier's predicted nominal shipments by 40 while leaving the other two unchanged and also holding total expenditure at 100 produces shipments totaling 140; it violates the maintained accounting constraint. A coherent conditional-demand exercise must update every market share, for example by normalizing CES expenditure weights so that their sum remains one. Structural gravity likewise must reconcile origin and destination accounting across the full set of countries. If a model is fitted only to foreign trade and omits domestic transactions, the outside-option normalization can be distorted.

A subtle implication is that the same bilateral barrier can have different consequences depending on third countries' costs. If all other suppliers become relatively more expensive, a previously uncompetitive distant supplier may gain share without its own tariff changing. For empirical identification this motivates using exporter and importer time effects and checking whether policy variation is truly bilateral or part of a regional reform affecting many partners. It does not license interpreting these fixed effects as directly measured policy costs; they also absorb economic scale and time-varying unobserved factors.
