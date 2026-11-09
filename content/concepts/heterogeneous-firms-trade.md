---
slug: heterogeneous-firms-trade
title: "Heterogeneous-firms trade: selection, cutoffs and reallocation"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2008, 2025]
---

# Heterogeneous-firms trade: selection, cutoffs and reallocation

**Definition.** Firms within the same sector differ in productivity, so entry into foreign markets is selective: some export, some only sell domestically, and the least productive may exit. A fall in trade barriers can reallocate sales toward more productive producers and change average industry productivity even when no individual plant improves its technology. This mechanism should be distinguished from mechanical productivity gains caused by making exports easier. See [iceberg trade costs](iceberg-trade-costs.md), [intra-industry trade](intra-industry-trade.md) and the [2008 chapter](../chapters/2008.md).

## 1. A minimal heterogeneous-producer setup

Let a firm with productivity $\varphi$ need $1/\varphi$ units of variable labor per unit of output, pay wage $w$, and face fixed production cost $f_D$. Under CES demand of elasticity $\sigma>1$ and monopolistic competition, the familiar constant markup is $\mu=\sigma/(\sigma-1)$. Domestic price follows

$$
p_D(\varphi)=\frac{\sigma}{\sigma-1}\frac{w}{\varphi}.
$$

Within a fixed destination expenditure and price index, demand-generated revenue satisfies $r_D(\varphi)\propto\varphi^{\sigma-1}$. Constant markup implies variable profit $r_D/\sigma$ and operating profit $\pi_D=r_D/\sigma-wf_D$. A firm exits if the discounted expectation of continuing is below its relevant cost of operating. The entry decision is not free simply because an exporter has positive operating profit; a Melitz-type equilibrium also specifies sunk entry costs, uncertainty about productivity draws, free-entry conditions, and continuing firm exit.

## 2. An export threshold derived from profits

Suppose serving foreign buyers requires iceberg factor $\tau$ and fixed export labor $f_X$. With foreign demand held fixed, export revenue is

$$
r_X(\varphi)=B(\tau w/\varphi)^{1-\sigma},\qquad \pi_X(\varphi)=\frac{r_X(\varphi)}{\sigma}-wf_X.
$$

Here $B>0$ absorbs markup, destination income and the destination price index. Exporting requires $r_X(\varphi)\geq\sigma wf_X$. Solving for the threshold gives

$$
\varphi_X^{\sigma-1}=\frac{\sigma wf_X(\tau w)^{\sigma-1}}{B}.
$$

Therefore a lower variable trade cost tends to reduce the productivity threshold, *conditional on* $B,w,f_X$ staying fixed. In general equilibrium, $B$ and wages are endogenous; the full comparative static can differ. The no-export corner and the export threshold are central distinctions between this model and representative-firm theories of international trade.

## 3. Worked selection case

Construct an industry with $\sigma=4$, an illustrative export revenue $r_X(1)=40$ for a productivity-one firm, export fixed cost $wf_X=12$, and constant destination demand factors. A firm with $\varphi=1.5$ earns $r_X(1.5)=40(1.5)^3=135$. Profits are

$$
\pi_X(1)=40/4-12=-2,\qquad\pi_X(1.5)=135/4-12=21.75.
$$

Thus only the high-productivity firm exports at these values. The break-even threshold is $\varphi_X=(48/40)^{1/3}\approx1.0627$. This is an export profitability comparison, not an equilibrium number of firms or a prediction about actual countries. A firm can also lose money domestically, and we have omitted an endogenous wage, entry mass and aggregate demand.

What happens if $\tau$ falls by 10%? Holding destination expenditure and the index fixed, revenue is multiplied by $0.9^{-3}=1.37174$. The former low-productivity nonexporter now receives $54.87$ in revenue and earns $54.87/4-12\approx1.72$ export operating profit; it enters the foreign market. More firms exporting can coexist with domestic exit if foreign competition lowers domestic market shares.

## 4. Aggregate productivity and reallocation

Suppose two plants have physical productivity levels 1 and 2, output shares 80% and 20%, respectively. Their output-share-weighted average is $1.2$. If the high-productivity plant gains share until the weights are 40% and 60%, the same weighted average becomes $1.6$. No plant changed its technology. Reallocation is not necessarily measured accurately by a simple output-weighted productivity index: prices and product quality can differ, and revenue productivity conflates markups with efficiency.

An empirical decomposition must state the measurement concept and treatment of entry/exit. A rise in aggregate value added per worker may reflect capital deepening or shifts in sector composition rather than the selection channel alone. Lost firms have workers, inventories and debt that cannot instantaneously relocate. Transitional welfare is therefore not summarized by the new steady-state productivity average.

## 5. General-equilibrium and causal cautions

A Melitz-style equilibrium typically generates gains from access to foreign varieties, changes in producer selection, and changes in aggregate price indexes. But one cannot read the size of aggregate gains directly from the export cutoff, because wage responses, resource costs of entry and consumer substitution matter. An environmental-intensive exporter may increase measured labor productivity while imposing unpriced local pollution costs. Exporters can appear more productive *before* exporting because of self-selection; an exporter wage premium does not prove exporting causally raised wages.

Evidence needs pre-entry firm productivity, export costs that vary independently of unobserved demand, matched employment records, and an explicit accounting of firm survival. A policy can improve real consumption while creating concentrated local losses, so identifying gains from trade differs from designing compensation mechanisms. See [comparative advantage](comparative-advantage.md), [knowledge spillovers](knowledge-spillovers.md), and [market access](market-access.md).

## 6. Exercises with solutions

**A.** Keep $\sigma=4$ but raise $wf_X$ from 12 to 16. **Solution:** required revenue rises from 48 to 64; the threshold becomes $(64/40)^{1/3}\approx1.1696$. High-productivity firms still export, while some marginal exporters exit. This is partial equilibrium.

**B.** A producer with $r_X=80$, $\sigma=5$ and export fixed cost 18 considers exporting. **Solution:** its operating surplus is $80/5-18=-2$; positive revenue does not suffice to make exporting profitable.

**C.** A dataset shows exporters are 30% larger. Does it identify productivity learning from exporting? **Solution:** no; larger, more productive firms may have selected into export markets. A design identifying learning must separate pre-export differences from subsequent causal changes and allow for survival bias.

**D.** A government grants every exporter a subsidy equal to fixed export cost. Will welfare certainly rise? **Solution:** no. It changes entry incentives and tax financing, potentially subsidizing low-value entry; welfare requires domestic market power, the terms of trade, learning externalities and fiscal costs.

## 7. Primary research and limitations

[Melitz (2003), *Econometrica*](https://doi.org/10.1111/1468-0262.00467) develops the canonical heterogeneous-firm trade model with entry and exit. [Atkeson and Burstein (2010)](https://doi.org/10.1086/653690) show that micro firm adjustments need not determine aggregate innovation/welfare responses. [Krugman (1980)](https://www.jstor.org/stable/1805774) is the benchmark representative-variety antecedent. These sourced records establish the research lineage, not original-model replication. See [economic geography](economic-geography.md) and [the 2008 prize chapter](../chapters/2008.md). **Status:** synthetic calculations checked; published quantitative results and full equilibrium proofs have not been independently reproduced.


## 8. Additional derivation: separating productivity from market size

Holding fixed cost $wf_X$, substitution elasticity $\sigma$, and factory production cost, $r_X(\varphi)$ rises with both destination expenditure and productivity. A larger destination may lower the exporting cutoff *without* improving any manufacturer's physical technology. If a policymaker then interprets the new exporters as “more efficient” because their sales have risen, the conclusion confuses selection with scale. Conversely, a productivity improvement can increase exports even if border friction is unchanged. To distinguish these cases empirically one needs either measured physical output and inputs or defensible instruments for the independent determinants of destination demand and technical efficiency.

The simple revenue scaling in the worked example is conditional on the common CES price index and the markup. With heterogeneous markups or variable demand elasticity, the expression $r_X\propto\varphi^{\sigma-1}$ need not hold. Likewise, plant-level revenue productivity can rise when a firm increases its price even if physical productivity falls. The case for technology diffusion should therefore rest on outcomes such as production quantity per input and credible mechanisms—training, process changes, supply-chain learning—rather than selection-adjusted exporter revenue alone. In a welfare calculation, fixed exporting resources and consumer gains from variety must be accounted for simultaneously.
