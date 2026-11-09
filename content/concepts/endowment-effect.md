---
slug: endowment-effect
title: "Endowment effect: reference points, exchange and experimental design"
related_years: [2002, 2017, 1992]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Endowment effect: reference points, exchange and experimental design

**Core question.** WTA/WTP comparison, reference-dependent trade and design identification. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## What ownership can change

The endowment effect is the finding that people sometimes demand more to surrender a good they own than they would pay to acquire the same good. Under stable preferences with negligible income effects and transaction costs, willingness to accept (WTA) and willingness to pay (WTP) should often be close for small stakes. Observed differences motivate models of reference-dependent preferences, but a gap does not uniquely identify loss aversion. Limited market experience, price uncertainty, strategic misreporting, imprecise value elicitation, and trade frictions can also matter. An experiment must therefore be designed to separate ownership from changes in information or expected social obligations.


## Reference-dependent utility model

Write utility as ordinary consumption value $v(x)$ plus a gain/loss term $g(x-r)$ relative to reference endowment $r$. A simple piecewise-linear value function is

$$
 g(z)=\begin{cases}z,&z\geq0,\\\lambda z,&z<0,\end{cases}\quad\lambda>1.
$$

This is a local teaching approximation, not the full cumulative-prospect-theory model of uncertain outcomes. If surrendering a mug feels like a loss of 8 units and acquiring it gives a gain of only 5 units, the owner’s minimum cash compensation may exceed the nonowner’s bid. The example captures a possible asymmetry in reference-dependent valuation, but ownership might also alter subjective product information or beliefs about scarcity.


## Numerical exchange calculation

Imagine fifty initial mug owners each requiring at least $8$ and fifty initial nonowners each willing to pay at most $5$. No mutually beneficial bilateral trade is possible because the highest modeled bid is below the lowest modeled ask. The WTA/WTP ratio is $8/5=1.6$. This is a **synthetic homogeneous-valuation illustration**, not a claim about average experimentally observed ratios. With heterogeneity, some trades may still occur even when average WTA exceeds average WTP. Without a randomized initial allocation, sellers may have inherently greater tastes for mugs than buyers, producing a gap that has nothing to do with reference dependence.


## How the canonical experimental comparison works

In an experimental market, randomly assigning an object changes endowment without deliberately changing ordinary preferences. Participants then state bids or asks under an incentive-compatible mechanism. The original Kahneman–Knetsch–Thaler study used exchange settings and induced-value market checks; interpreting its results requires attention to how trade is elicited, whether participants understand payments, and whether the object is a consumption good or an induced-value token. The null of efficient trading under the standard benchmark requires more than the abstract assertion that any random allocation must lead to exactly half the objects trading. That count depends on the design and distributions of valuations.


## Evidence, learning and external validity

Market experience is an empirically important moderator. List’s [2003 field experiment](https://doi.org/10.1162/00335530360535144) examined experience and endowment anomalies in actual marketplaces, with a subsequent [2011 exogenous-experience design](https://doi.org/10.1257/aer.101.3.313). None implies the endowment effect vanishes in every context. Experienced traders, inexperienced consumers, housing transactions and medical decisions differ in stakes, information, social norms and learning. Researchers should vary endowment, reference framing, payment mechanism and familiarity separately. A WTA–WTP gap may also be affected by risk preferences and the budget consequence of losing versus gaining a good.


## Policy applications without overclaiming

Endowment effects can influence opt-in defaults, property-right assignments, bargaining, and willingness to accept environmental losses. Yet policy cost–benefit analysis should not automatically pick whichever valuation, WTP or WTA, happens to favor a preferred intervention. Reference-dependent estimates can be sensitive to how rights are assigned and understood. One must also account for objective costs, equity, compensation rules and whether the reference point is morally or legally appropriate. The [consumer welfare](consumer-welfare.md) and [behavioral welfare](behavioral-welfare.md) entries clarify why a positive descriptive anomaly alone is not a welfare criterion.


## Problems with solutions

**Exercise 1.** In the homogeneous $8$ ask, $5$ bid example, find the maximum number of mutually beneficial trades. **Solution:** zero under those assumptions; any price acceptable to buyers is below sellers’ minimum. **Exercise 2.** If half the sellers instead have asks of $4$, are all trades ruled out? **Solution:** no; buyers with WTP $5$ can trade with those sellers at a price between $4$ and $5$. **Exercise 3.** If owners received their mugs through self-selection rather than random assignment, what threatens inference? **Solution:** owners may simply like the object more before ownership.


## Sources and replication limits

The primary source is [Kahneman, Knetsch and Thaler (1990)](https://doi.org/10.1086/261737), relevant to [2002](../chapters/2002.md) and [2017](../chapters/2017.md). The WTA and WTP values above are constructed teaching numbers, not a replication. Further analysis should check elicitation incentives, participant comprehension, demand artifacts, and design-specific trade benchmarks. The [behavioral field experiments](behavioral-field-experiments.md) article separates randomization from causal mediation claims.

## Further applications and identification safeguards

### Extension: design and interpretation of laboratory markets

Consider two elicitation procedures: one directly asks for a stated selling price; the other implements a random transaction price and makes it optimal for subjects to report the true minimum acceptable price. The procedures need not produce identical behavior because misunderstanding and hypothetical bias vary across formats. Researchers should show evidence that participants understand the mechanism and know payments are real. In an endowed-object market, assignment must be random if the target is ownership rather than prior tastes. Repeated trading rounds provide a way to study learning, but they may also change the subjective value of the object or create wealth effects. A null difference after repeated rounds is not evidence that inexperienced consumers never experience an initial reference effect.

### Extension: environment and welfare

The reference point can be an owned object, a previously quoted price, a default entitlement or an expected future outcome. Not all reference points are chosen voluntarily. A rent-control entitlement, for instance, may change the tenant’s perceived losses from moving while also changing financial incentives and supply. The researcher should model the objective budget and reference component separately. Assigning property rights can generate different initial welfare distributions even if markets eventually clear. A compensation measure based on WTA may be ethically relevant when an established right is removed, but it cannot automatically replace explicit legal and distributional analysis. Questions about willingness to accept and the broader quality of life may disagree if respondents misunderstand long-run consequences, making measurement and consent central to policy appraisal.

## Related concepts and study path

[behavioral field experiments](behavioral-field-experiments.md) · [behavioral welfare](behavioral-welfare.md) · [consumer welfare](consumer-welfare.md) · [present bias](present-bias.md) · [choice architecture](choice-architecture.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
