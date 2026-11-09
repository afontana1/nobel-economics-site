---
slug: platform-price-structure
title: "Platform price structure: cross-side elasticities, fees and incidence"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2014]
---

# Platform price structure: cross-side elasticities, fees and incidence

## The specific pricing question

Platform price *structure* is the allocation of charges, discounts or subsidies across user groups, as distinct from the aggregate level of charges. The central question is whether shifting a unit of fee from one side to the other changes the volume or value of transactions when the total charge is held fixed. In a two-sided environment, that may happen because participation generates nonpriced spillovers to the other group and bilateral side payments cannot perfectly undo the platform's decisions. The issue is closely linked to, but narrower than, the broader definition of [two-sided markets](two-sided-markets.md).

Rochet and Tirole's 2003 and 2006 work provides a framework for distinguishing a platform's overall business model from the division of prices. Armstrong (2006) shows why homing patterns, including competitive bottlenecks, change which side bears more of the fee burden. A platform may choose a negative effective price on one side if subsidies attract users valuable to the other, but this is a conditional equilibrium, not a defining requirement of platform activity.

## Holding the total fee fixed

Use a deliberately solvable simultaneous membership example. Side A membership is $n_A=10-p_A+0.2n_B$, and side B is $n_B=10-p_B+0.2n_A$. Restrict nonnegative user prices to $p_A+p_B=6$ and write $p_A=3+d$, $p_B=3-d$, $-3\leq d\leq3$. Solving the linear system yields

$$
n_A=8.75-\frac{5}{6}d,\quad n_B=8.75+\frac{5}{6}d.
$$

With no additional per-member costs or revenue, fee receipts are

$$
R(d)=(3+d)n_A+(3-d)n_B=52.5-\frac{5}{3}d^2.
$$

This is a calculation within a stylized model, not a general theorem of optimal price symmetry. It shows why splitting the same total price differently changes membership and aggregate revenue. The precise quadratic coefficient depends on demand sensitivity and cross-side feedback. In particular, the revenue comparison does not establish that equal prices maximize social welfare or remain optimal when one side produces advertising value.

## Solved example 1: skewed and balanced platform fees

At $d=3$, the price vector is $(p_A,p_B)=(6,0)$ and memberships are $(6.25,11.25)$. Revenue is $6(6.25)=37.5$. At $d=0$, fees are $(3,3)$, membership is $(8.75,8.75)$ and revenue is $52.5$. The total fee is six in both configurations, and the change of $15$ in revenue comes from participation responses, not a change in the sum of fees. These synthetic numbers reproduce the conceptual comparison in the companion [two-sided-markets](two-sided-markets.md) page without asserting that real platform memberships follow linear demand.

## Solved example 2: unequal cross-side benefit

Suppose instead that $n_A=10-p_A+0.4n_B$ and $n_B=10-p_B+0.1n_A$. A unit of additional B membership raises A's desired participation by 0.4, whereas a unit of A membership raises B's by 0.1. With fees $(p_A,p_B)=(3,3)$, solving gives $n_A=(7+0.4\cdot7)/(1-0.04)=9.8/0.96\approx10.2083$ and $n_B=(7+0.1\cdot7)/0.96=7.7/0.96\approx8.0208$. Under $(2,4)$, $n_A=(8+0.4\cdot6)/0.96=10.8333$, while $n_B=(6+0.1\cdot8)/0.96\approx7.0833$. This comparison makes clear that stronger external effects on A do not mechanically imply which fee should be lower: direct demand sensitivities, costs, advertiser payments and the value of each transaction also matter.

## Price incidence and pass-through

Platform fees may be collected from merchants and then incorporated into retail prices paid by consumers. A higher merchant fee is therefore not necessarily borne only by merchants; pass-through depends on demand and competition. Some users pay both a membership fee and a per-transaction charge. Others pay with attention or personal data that generate monetization on a separate side. In assessing fee incidence, one must define who remits the charge, who ultimately bears its economic cost, and whether lower prices on one side change participation enough to offset the other side's burden.

For a payment intermediary, a transaction fee can change both card usage and merchant acceptance, unlike a membership fee that mainly affects who joins. A platform can use membership fees to screen for low-value participants or to recover fixed costs; transaction fees then influence marginal usage. Combining the two requires assumptions about the frequency and value of interactions. Counting members alone may miss that the platform makes money when members actually transact.

## Counterexamples: why price structure can be irrelevant

Imagine two firms that trade at a freely negotiable total price, can transfer money without restrictions and can both fully observe platform fees. If the platform raises the buyer's charge and lowers the seller's by the same amount, the parties might simply adjust their bilateral transfer so that final behavior does not change. This illustrates a neutrality boundary, not a universal Coase theorem for actual platforms. Search frictions, tax rules, liquidity constraints, private information, participation decisions, network expectations and prohibitions on surcharge can all prevent offsetting transfers.

The total-fee comparison also loses meaning when the platform charges proportional fees to sellers and flat fees to buyers. One dollar per participant and one dollar per transaction are different objects; they must be converted into comparable expected marginal payments before announcing that the total price has been held constant.

## Fee design as a constrained choice

A platform commonly faces additional constraints: a minimum service quality, consumer protection obligations, a risk budget, and possible restrictions on surcharges or tying. Solving an unconstrained revenue maximum and then calling it a practical recommendation omits these constraints. A merchant may also respond to higher platform fees by encouraging buyers to use a competing payment channel. Such steering changes not just platform revenue but the entire pattern of transactions. Price incidence must therefore follow money transfers and consumer behavior along the full sequence, from platform pricing through merchant decisions to buyer payment and ultimately to the allocation of fixed costs.

## Testing, governance and welfare

A valid empirical model should track prices and nonprice burdens on both sides, cross-group responses, switching, multihoming and the underlying number of matches. Platform experiments that randomly change one group’s fee can inform the participation effect but may create equilibrium spillovers to the untreated group. Testing requires specifying the experimental unit and whether users interact across treated and control markets. Observed merchant fee pass-through also depends on margins, shopping frequency, contract terms and market structure. The economic effect can vary greatly across small and large participants.

Fee regulation can protect one group while reducing participation on the other; this is not a reason to avoid regulation, but a reason to model the two-sided counterfactual. Access and interoperability rules may alter the externality itself rather than simply the fee split. See [market power](market-power.md), [vertical foreclosure](vertical-foreclosure.md), and the [2014 chapter](../chapters/2014.md) for wider context.

## Sources and research boundary

- [Rochet and Tirole (2003)](https://doi.org/10.1162/154247603322493212): equilibrium platform fee structure.
- [Rochet and Tirole (2006)](https://doi.org/10.1111/j.1756-2171.2006.tb00036.x): usage, membership and the structure-versus-level definition.
- [Armstrong (2006)](https://doi.org/10.1111/j.1756-2171.2006.tb00037.x): competing platforms and homing assumptions.

## Exercises and complete answers

**Exercise 1.** For the first model at $d=1.5$, compute revenue. **Solution:** $R=52.5-(5/3)(1.5)^2=48.75$.

**Exercise 2.** For $d=-3$, find both prices and memberships. **Solution:** $(p_A,p_B)=(0,6)$ and $(n_A,n_B)=(11.25,6.25)$, so revenue is $37.5$.

**Exercise 3.** Does the fee-paying side always bear a higher economic burden? **Solution:** no. Fee pass-through and participation responses can shift the incidence; nonprice burdens, merchant price adjustments and cross-subsidies must be accounted for.

## Editorial status

This is a **not peer-reviewed** mathematical teaching article. Its reduced-form membership equations are not estimated demand curves, and neither the optimal policy nor the original authors' proof has been independently replicated. Source records establish attribution and research scope, not complete empirical verification.
