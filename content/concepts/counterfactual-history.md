---
slug: counterfactual-history
title: "Counterfactual economic history: feasible alternatives and social savings"
status: substantial-revision-unreviewed
related_prize_years: [1993]
revision: v3.4
---

# Counterfactual economic history: feasible alternatives and social savings

## 1. Historical interpretation and the missing world

**Counterfactual economic history** asks what a historical economic system would plausibly have produced under a different technology, institution or policy. It rejects the idea that a historical outcome proves the necessity of the path actually taken. Economic historians must describe feasible alternatives and resource constraints, reconstruct their costs, and separate technological contribution from mere historical correlation. Robert Fogel and Douglass North's quantitative economic history, recognized in the [1993 Nobel chapter](../chapters/1993.md), provides key contexts for this approach.

Fogel's research on railroads and growth famously questioned claims of economic indispensability by asking how transport would have developed without railroads. North's study of changes in ocean-shipping productivity illustrates the related challenge of separating technology from institutions and organizational innovation. Counterfactual analysis is not fictional storytelling when it has explicit accounting and behavioral assumptions, but neither is it a randomized experiment. See [counterfactual identification](counterfactual-identification.md).

## 2. Social savings as an accounting counterfactual

Imagine that 10 million ton-miles of freight are transported by rail at a real cost of 2 currency units per thousand ton-miles, while the cheapest feasible water-and-road alternative costs 3.5 units on that same scale. Define a simplified social-savings calculation as

$$
SS=(c_{alternative}-c_{observed})Q.
$$

When $Q$ is measured in thousands of ton-miles, here $Q=10{,}000$. Then $SS=(3.5-2)(10{,}000)=15{,}000$ currency units. This is a **constructed classroom scenario**, not Fogel's historical estimate. It measures a price or cost gap for the observed quantity; it does not automatically measure the full change in GDP or social welfare.

The accounting result holds quantity fixed. If freight demand expands when transport is cheaper, the welfare measure includes the value of extra traffic, and demand elasticities matter. Under a partial-equilibrium demand curve $Q(p)$, the change in gross surplus associated with a price reduction can be represented as

$$
\Delta CS=\int_{p_{new}}^{p_{old}}Q(p)\,dp,
$$

under the maintained assumption that the relevant willingness-to-pay schedule and other markets are held fixed. With a linear demand schedule $Q(p)=100-10p$, lowering transport price from 5 to 3 raises quantity from 50 to 70 and creates an illustrative consumer-surplus gain of $(50+70)(5-3)/2=120$ in consistent units. This is deliberately different from a fixed-$Q$ cost-saving calculation. Neither formula alone captures producers' surplus, fiscal effects or economy-wide reallocation in a general-equilibrium model.

## 3. Feasible substitutes and equilibrium feedback

A serious historical counterfactual asks whether canals, rivers, roads or coastal shipping could expand capacity at plausible cost. If water transport was congested or seasonally frozen, a simple historical tariff comparison may understate the cost of serving areas without rail. Conversely, if a rail network benefited from government subsidies or monopoly pricing, the observed fare may overstate or understate social resource cost. Distinguish price paid, marginal resource cost and capital amortization; the chosen welfare concept determines which matters.

A railway's absence might alter city locations, agricultural specialization, land prices and industrial investment. Some economies could substitute waterways; others might alter cropping patterns or develop new roads. The calculation must state whether technology, population, trade policy and income are fixed or adjust. Fogel-style social savings can be a disciplined bound or component of a broader counterfactual, but it should not be casually interpreted as the total causal impact of all rail-related innovation.

A second complication is **endogenous historical change**. Agents may invent substitute transport methods if rails are unavailable, whereas a static comparison assumes known alternatives. Credible research offers sensitivity scenarios for future innovation, investment and policy rather than presenting one hypothetical path as historical certainty.

## 4. Institutions and North's shipping productivity question

Transport costs can decline without changes in ship design. Reduced piracy, improved insurance, more reliable contracting, greater port coordination, better information and more predictable legal enforcement can raise productivity by reducing idle time and losses. North's work on ocean shipping encourages analysts to consider such institutional and organizational channels alongside purely mechanical innovations.

A decomposition might write total cost per successful delivery as

$$
C=\frac{C_{voyage}+E[L]}{P(\text{successful delivery})},
$$

where $E[L]$ is a stylized expected loss measure expressed consistently with voyage costs. This is a simplified teaching accounting ratio, not an equation from North's paper. If a safer route reduces expected losses from 20 to 10 currency units, voyage operating cost stays 100, and success probability rises from 0.8 to 0.9, the ratio falls from $120/.8=150$ to $110/.9\approx122.22$. The improvement is about 18.52% of the initial cost-per-successful-delivery measure. A historical analysis would need evidence for losses, timing, fleet utilization and prices, not invented inputs.

## 5. Research design, archival data, and robustness

Construct an explicit comparison technology and document its feasible scale in the relevant year. Separate observed data from assumptions: freight volumes, rate tables, seasonal accessibility, storage costs, operating expenses and the value of time. Explain sampling and survivorship: archives may overrepresent large profitable routes, and routes never built might have very different marginal cost. Use sensitivity ranges over transport elasticities, demand, missing routes and timing of alternative infrastructure.

Historical identification can come from comparative cases, archival natural experiments, geographic discontinuities or structural modeling, but each imposes different restrictions. Quantitative economic history is strongest when the counterfactual is falsifiable or transparent about what cannot be learned from available records. Avoid projecting modern technology backward without constraints and avoid confusing institutional description with a causal counterfactual.

## 6. Worked assessment and source map

**Problem A.** Freight quantity is 20,000 units, alternative cost 8 and observed cost 6. **Solution:** fixed-quantity social saving is $(8-6)(20{,}000)=40{,}000$ currency units, conditional on the alternative's feasibility and consistent units.

**Problem B.** A transport reform lowers price from 10 to 8 and linear demand rises from 30 to 50. **Solution:** trapezoid consumer-surplus gain $=(30+50)(10-8)/2=80$, ignoring broader equilibrium changes.

**Problem C.** Does a low counterfactual savings ratio imply a technology never mattered? **Solution:** no. Savings are conditional on modeled alternatives and can omit distributional, dynamic, network or innovation effects.

**Source-to-claim map:** Fogel's counterfactual railroad research is discussed in the [1993 Nobel chapter](../chapters/1993.md); North's *Sources of Productivity Change in Ocean Shipping, 1600–1850* is documented in the [original publisher record](https://www.journals.uchicago.edu/doi/abs/10.1086/259462). A methodological contrast with modern potential-outcome identification appears in [Angrist and Imbens (1994)](https://www.nber.org/papers/t0118). Freight and voyage examples here are synthetic and do not reproduce Fogel's social-savings estimates or North's historical calculations; source-by-equation verification and archival replication remain outstanding.

**Connected:** [Counterfactual identification](counterfactual-identification.md) · [Cliometrics](cliometrics.md) · [Natural experiment](natural-experiment.md) · [External validity](external-validity.md) · [1993 chapter](../chapters/1993.md).

### Sensitivity envelope for a technological substitute

Instead of presenting one assumed substitute cost, calculate a low, central and high-cost scenario based on plausible archived freight rates, capacity constraints and time costs. If alternative-unit cost were 2.5, 3.5 or 5.0 in the synthetic example, fixed-quantity savings against observed cost 2 would be 5,000, 15,000 or 30,000 currency units. This threefold-to-sixfold variation in the claim is generated entirely by alternative-cost assumptions. A careful historian would ask what archival observations could bound each rate and whether capacity expansions would raise marginal costs. Scenario transparency is more informative than spurious precision in one historical counterfactual.

*Provenance: constructed teaching material, Version 3.4; unreviewed.*
