---
slug: public-goods-provision
title: "Public goods: collective benefits, voluntary provision and efficiency"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 1998, 2007, 2009]
---

# Public goods: collective benefits, voluntary provision and efficiency

**Definition.** A pure public good is **non-rival** in consumption (one person's use does not reduce what remains for another) and **non-excludable** at feasible cost. Flood warnings, some scientific knowledge and a national defense service approximate these properties; parks and congested roads often do not. Publicness is a property of the consumption technology and exclusion institutions, not a synonym for anything government supplies. This distinction matters because competitive private pricing often fails to aggregate willingness to pay for a service consumed jointly. See [negative externalities](negative-externalities.md), [common-pool resources](common-pool-resources.md), [Lindahl pricing](lindahl-pricing.md) and [1998](../chapters/1998.md).

## 1. A collective resource-allocation problem

Consider $n$ households. Household $i$ consumes private numeraire $x_i$ and a common quantity $G$ with quasi-linear benefit $b_i(G)$: $u_i=x_i+b_i(G)$. Assume benefits are differentiable, increasing and concave, and that the real resource cost $C(G)$ is increasing and convex. When private transfers can redistribute the numeraire, a utilitarian planner who ignores distributional weights chooses $G$ to maximize the sum of benefits minus the real cost:

$$
S(G)=\sum_{i=1}^n b_i(G)-C(G),\qquad S'(G^*)=\sum_{i=1}^n b_i'(G^*)-C'(G^*)=0.
$$

This is the **Samuelson condition**: add different people's *marginal* willingness to pay vertically because everyone receives the same $G$. With a private good, by contrast, consumers choose different quantities at a common market price. The condition describes interior efficiency under known preferences, transferable income and no unmodeled externalities. It is not an algorithm for discovering hidden valuations or an argument that government can perfectly implement the solution.

## 2. One transparent numerical economy

Take two consumers with $b_1(G)=12\ln(1+G)$ and $b_2(G)=8\ln(1+G)$, and a linear resource cost $C(G)=4G$. The marginal benefits are $12/(1+G)$ and $8/(1+G)$. Efficiency requires $20/(1+G)=4$, hence $G^*=4$. The combined gross benefit is $20\ln 5\approx32.189$ and cost is 16, leaving total surplus about 16.189. At $G=2$, combined benefit is $20\ln3\approx21.972$ and cost is 8, leaving surplus about 13.972. Thus underprovision wastes approximately 2.216 units of numeraire relative to $G=4$; the loss is an **area between curves**, not a missing amount of spending.

A policymaker may compare these quantities only after clarifying the units of the good and money, the horizon of benefits and the counterfactual. An additional warning siren or annual inspection is not necessarily a divisible continuous quantity. For a discrete project, the correct criterion compares total incremental willingness to pay with total incremental cost, rather than imposing an interior derivative condition.

## 3. Why voluntary contributions can be too low

Suppose individuals can contribute directly toward $G$ at a constant resource cost of 4 per unit, and the benefit from everyone's contribution is shared. Individual $i$ considers her own $b_i'(G)$ but not others' benefit. If person 1 alone provides, her optimum satisfies $12/(1+G)=4$, yielding $G=2$. At that quantity, person 2's marginal value is $8/3<4$, so she does not want to start a positive contribution at the prevailing total quantity; person 1 is also content at her margin. The Nash outcome $G=2$ is privately stable but falls below the social optimum $G=4$.

This example uses continuous voluntary contributions, complete information and no altruism. Strong reciprocity, repeated interaction, social sanctions, selective benefits, or property-based fees may support greater contributions. Nor does non-excludability make *all* private provision impossible: charities, clubs and philanthropy may supply considerable amounts. The analytical prediction is a wedge between private and total marginal incentives, not a universal zero-provision theorem.

## 4. Financing the common quantity

A uniform head tax of 8 on each person would finance $C(4)=16$ in the numerical economy, but uniform funding is a **distributional** decision, not an implication of the Samuelson condition. Person 1 enjoys higher marginal benefits than person 2 at every $G$; a financing rule could instead charge differentiated shares. The [Lindahl-pricing](lindahl-pricing.md) article constructs personalized prices $2.4$ and $1.6$ per unit that sum to 4. At $G=4$, each person's private marginal benefit then equals the personalized price.

This personalized-price solution is a benchmark for efficient cost allocation with known values. It does not resolve incentive compatibility: people who can influence their own assigned price may understate benefits. A [VCG mechanism](vcg-mechanism.md) can elicit valuations truthfully under a quasi-linear model, but its transfers need not balance the public project's real cost. Hence allocative efficiency, truthful reporting and budget balance are separate constraints, as the [budget-balance](budget-balance.md) article demonstrates.

## 5. Public goods versus other collective problems

A common-pool fishery is often **rival and difficult to exclude**: one catch reduces the fish available to others. A public television broadcast can be non-rival but excludable behind a digital paywall. A bridge may be non-rival when empty and rival through congestion during rush hour. A neighborhood school is typically congestible and may create external benefits but is not a pure public good. These cases require different first-order conditions, financing mechanisms, and governance institutions. Classification should follow the specific margin being studied.

A club good can be priced to cover costs because access is controlled; congestion tolls can ration a crowded facility. An open-access resource may require harvest rights, monitoring or local rules. Government expenditure is a budget category, not a sufficient economic classification. If positive spillovers from vaccination are modeled as externalities, subsidizing individual vaccinations and directly supplying a public health service can both be relevant, but their benefit accounting must not count the same effect twice.

## 6. Distribution, uncertainty and political implementation

The total-surplus criterion assumes a unit of money has the same social value for each person. With income effects or unequal welfare weights, maximizing monetary willingness to pay can favor richer beneficiaries. In a full welfare problem, marginal valuation enters the planner's objective multiplied by the appropriate social marginal welfare weight. A project may pass a cost–benefit test while harming a vulnerable minority; feasibility of compensating that minority does not prove that compensation actually occurs.

Valuations are also uncertain and sometimes nonmarket. Surveys may overstate hypothetical willingness to pay, while observed donation amounts can understate social benefit because of free riding. Public procurement can suffer cost overruns, lobbying and weak accountability. A responsible evaluation reports benefit ranges, sensitivity to the discount rate, implementation costs, distributional incidence and a credible no-project counterfactual. Political selection and information constraints are part of the economics rather than details to append after deriving efficiency.

## 7. Exercises with solutions

**A. Samuelson provision.** With $b_1(G)=6\ln(1+G)$, $b_2(G)=9\ln(1+G)$ and $C(G)=3G$, find the efficient amount. **Solution:** $(6+9)/(1+G)=3$, so $G=4$. Each household values the last unit differently, but marginal values together equal the marginal resource cost.

**B. Discrete project.** Three households value a project at 7, 4 and 2; it costs 12. Should a surplus-maximizing planner build? **Solution:** total value 13 exceeds cost 12, so yes if there are no additional costs or constraints. That does not determine who should pay the 12.

**C. Voluntary provision.** Using the main example, explain why person 2 does not add a unit when person 1 funds $G=2$. **Solution:** her marginal benefit is $8/3\approx2.667$, below the marginal contribution cost 4. This is a private incentive comparison, not evidence that the extra unit is socially wasteful.

## 8. Research provenance and verification limits

[Samuelson (1954)](https://doi.org/10.2307/1925895) establishes the classic pure-public-expenditure efficiency benchmark. [Lindahl's essay](https://doi.org/10.1007/978-1-349-23426-4_11), published in an English-language collection in 1958, addresses personalized tax shares; its ideas predate that translation. [Green and Laffont (1979)](https://green.scholars.harvard.edu/publications/incentives-public-decision-making) study preference revelation and public decisions. These sources are not claims that the numeric logarithmic example comes from any historical study. This article is an unreviewed teaching reconstruction: the arithmetic and stylized Nash conditions are checked by the release script, while empirical magnitudes, welfare weights and implementability remain open to case-specific research.
