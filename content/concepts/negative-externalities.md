---
slug: negative-externalities
title: "Negative externalities: private decisions and social marginal costs"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Negative externalities: private decisions and social marginal costs

**Definition and scope.** A negative externality arises when a marginal action imposes an uncompensated cost on people outside the decision maker's objective. The external cost can be local (noise, particulate pollution), global (greenhouse gases) or intergenerational. The definition is about a missing incentive, not a claim that the activity has no benefit: production can raise household consumption while also degrading health and ecosystems. See [carbon pricing](carbon-pricing.md), [common-pool resources](common-pool-resources.md), and the [2018 research chapter](../chapters/2018.md).

## 1. Derive the wedge instead of assuming it

Consider a price-taking industry with quantity $q$, aggregate willingness to pay $B(q)$, private real production costs $C(q)$, and environmental damages $D(q)$. Transfers such as tax revenue are excluded from resource costs. The planner chooses $q$ to maximize

$$
W(q)=B(q)-C(q)-D(q),\qquad W'(q)=MB(q)-MPC(q)-MEC(q).
$$

Here $MB=B'$, $MPC=C'$, and $MEC=D'$. An unregulated competitive equilibrium with no liability for pollution solves $MB(q^p)=MPC(q^p)$; an interior socially efficient allocation solves $MB(q^*)=MPC(q^*)+MEC(q^*)$. With falling willingness to pay and rising marginal private and external cost, $q^*<q^p$. This conclusion can fail if the chosen instrument also repairs a preexisting distortion or if the activity creates positive external effects; the first-order condition must then include those additional wedges.

For a concrete **synthetic illustration**, take $MB=100-q$, $MPC=20+q$, and $MEC=10+q/2$. Private output solves $100-q=20+q$, hence $q^p=40$. The efficient output solves $100-q=30+1.5q$, yielding $q^*=28$. The marginal damage at the optimum is $MEC(28)=24$, so a per-unit Pigouvian tax of 24 supports the efficient quantity in this static setting. Tax receipts are $24(28)=672$ currency units; this is a transfer from buyers or sellers to government, **not** 672 additional units of social damage.

The efficiency loss of producing beyond 28 is the area between social marginal cost and marginal benefit: $\int_{28}^{40}(2.5q-70)dq=180$. The loss is not the entire external damage and not the tax collected; it is the avoidable net social cost of excess output. Drawing the three curves exposes why an argument based solely on total pollution can miss the economically relevant marginal comparison.

## 2. Policies and equivalence conditions

A corrective emissions tax equal to marginal damage at the target quantity, an enforced emissions cap of the same quantity, and a liability rule pricing damages can sometimes decentralize the same static allocation. Their equivalence requires functioning enforcement, competitive or appropriately modeled market behavior, and the ability to measure the relevant harmful activity. A tax per ton of emissions is not generally interchangeable with a tax per unit of output: emissions intensity can respond to technology, abatement, and input substitution. Under uncertain abatement costs, fixed prices and fixed quantities can produce different realized welfare; see [marginal abatement cost equalization](marginal-abatement-cost-equalization.md).

An emission standard may be better when monitoring is discrete or an irreversible local threshold is likely. A cap-and-trade system can in principle distribute initial permits differently without altering marginal emissions incentives when trading is frictionless, firms are price takers, and no wealth or market-power effects alter allocations. Permit allocation can nonetheless strongly affect rents, entry, and political durability. Regulators also face enforcement limits, baseline manipulation and heterogeneous damages by geography; identical tons of particulate pollution are not identical social costs at different population exposures.

## 3. Incidence, imperfect competition and second-best constraints

Who remits the tax does not determine who bears it. Consumer and producer shares depend on demand and supply elasticities, market structure, and policy recycling. Carbon taxes can raise fossil-energy prices and lower some real wages, yet using revenues to reduce other distortionary taxes or issue transfers may offset part of the burden. A revenue-neutral label alone does not imply distributional neutrality: household energy needs, transport infrastructure, asset ownership, and occupational exposures vary greatly.

With monopoly, output may already be inefficiently low relative to the social optimum absent pollution. Adding a simple Pigouvian tax to the monopolist's private problem does not automatically implement the social quantity; the markup distortion enters the relevant first-order conditions. Similarly, when emissions are correlated with other unpriced environmental harms, repairing only one wedge will generally leave an imperfect outcome. Estimating net welfare requires measuring behavioral responses and remaining distortions, not simply calculating tax revenue.

## 4. Empirical identification and boundaries

A credible empirical study must distinguish the *physical emissions pathway* from the *economic incidence pathway*. Emissions monitoring reveals released quantities; dispersion modeling and dose-response evidence connect pollution to exposure; economic valuation then translates heterogeneous health and ecological outcomes into social costs. Cross-region price changes can identify demand responses, but policy enactment may correlate with industrial decline or political preferences. Difference-in-differences or instrumental variables require explicit parallel-trend or exclusion assumptions; see [difference-in-differences](difference-in-differences.md).

For climate change, a pulse of CO2 affects a persistent global stock and damages can arrive decades later. The preceding static example therefore illustrates the efficiency wedge, not the appropriate numerical tax on a ton of greenhouse gas. The dynamic counterpart uses [carbon stock dynamics](carbon-stock-dynamics.md) and [the social cost of carbon](social-cost-of-carbon.md). Adaptation, heterogeneous risks, uncertainty, and nonmarket ecosystem damages make a single damage curve difficult to estimate and subject to ethical disagreement.

## 5. Solved assessment and counterexample

**Exercise A.** Suppose $MB=60-q$, $MPC=10+q$, and constant marginal external cost $MEC=10$. **Solution:** $q^p=25$ and $q^*=20$. A tax of 10 supports $q=20$ in the competitive model. Lost surplus under unregulated output is $\frac12(25-20)\times10=25$ because the deadweight-loss triangle has height 10 at $q^p$.

**Exercise B.** A factory cuts emissions by one ton at cost 18 while the marginal external cost of a ton is 25. **Solution:** reduction generates a net gain of 7, provided the damage and cost estimates are in the same currency, year and scope. It says nothing about what the *next* ton would cost to abate.

**Counterexample.** Two factories emit equal quantities of a local toxin, but one is located near a dense population. A uniform emission tax based on average damage may overcontrol the remote source and undercontrol the urban source. Uniform pricing is most defensible for a globally mixed pollutant when marginal damages depend primarily on aggregate emissions, not where the ton is released.

## 6. Research and source-to-claim map

Pigou's [*The Economics of Welfare*](https://oll.libertyfund.org/titles/pigou-the-economics-of-welfare) is a classic foundation of private-versus-social cost reasoning. [Weitzman (1974), *Prices vs. Quantities*](https://doi.org/10.2307/2296698) analyzes instrument choice under uncertainty, a separate proposition from the static tax formula. [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) develops a dynamic carbon-damage estimate; it does **not** validate the invented linear curves above. The examples are uncalibrated teaching constructions, numerically checkable but not empirical replication. Full distributional assessments, incidence estimates, original proof fidelity and policy evaluation remain open scholarly tasks.

## 8. From marginal damage to empirical carbon regulation

For a stock pollutant, the marginal external cost of a current emissions pulse is a discounted **stream**, not just today's marginal local harm. The static Pigouvian result extends only after specifying the carbon cycle, damage function and welfare weights; compare [dynamic carbon shadow prices](dynamic-carbon-shadow-price.md). The distinction matters in a local cap-versus-tax argument because a policy may have negligible near-term damages yet a large long-term social cost. Empirically, an evaluator must specify whether avoided pollution is measured at the smokestack, in ambient concentration, or in affected population exposure. Health-risk effects can be highly nonlinear in baseline exposure; aggregation across neighborhoods conceals unequal marginal damages.

A second complication is that an apparent externality might reflect missing property rights rather than a technological failure. Bargaining can sometimes internalize costs when parties are few, rights are secure, information is shared and transaction costs are small. With millions of emitters and climate victims spanning generations, those conditions are implausible. This is a practical qualification to private bargaining, not a logical proof that every government intervention is well designed. Good policy analysis compares the marginal benefit of correction to enforcement, administrative and behavioral costs, allowing for the possibility of imperfect instruments.
