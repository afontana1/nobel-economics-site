---
slug: two-sided-markets
title: "Two-sided markets: participation, cross-group feedback and platform competition"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2014]
---

# Two-sided markets: participation, cross-group feedback and platform competition

## Definition and what is distinctive

A two-sided market connects distinct classes of users whose participation or usage affects the value of participating for the other class. Examples can include cardholders and merchants, gamers and developers, readers and advertisers, or passengers and drivers. **The distinctive feature is not simply that a business has two customer groups.** An economically meaningful two-sided structure requires interdependent demand and frictions that prevent all relevant cross-group effects from being neutralized by straightforward bilateral bargaining. Fees charged to one side can change the participation of the other even when the platform's total revenue per matched pair is unchanged.

Rochet and Tirole (2003) formalized platform pricing and the coordination problem of attracting both sides. Their 2006 progress report distinguishes usage and membership externalities and emphasizes when price *structure*, not only price level, matters. Armstrong (2006) analyzes monopoly platforms, competing single-homing platforms and competitive bottlenecks with multihoming. These models differ in how agents join, interact and pay; they must not be collapsed into a single universal price formula.

## A solvable participation system

Let potential membership on sides A and B obey

$$
n_A=10-p_A+\gamma n_B,\qquad n_B=10-p_B+\gamma n_A,
$$

where $p_A,p_B$ are fees in compatible units, $\gamma\in[0,1)$ measures positive cross-group participation effects, and membership is assumed nonnegative for the chosen parameters. This is an illustrative linear response system, not an estimate of real users. The determinant $1-\gamma^2>0$ ensures a unique interior fixed point:

$$
n_A=\frac{10-p_A+\gamma(10-p_B)}{1-\gamma^2},\quad
n_B=\frac{10-p_B+\gamma(10-p_A)}{1-\gamma^2}.
$$

The system highlights a feedback mechanism: a fee increase on A lowers A's participation, which lowers the value of B membership and may further reduce A membership. If $\gamma\geq1$, this particular unrestricted linear fixed point no longer gives a stable, economically meaningful demand representation without capacity bounds or other nonlinearities. One must specify whether the platform charges for joining, transacting or both, whether users can move across services, and whether network effects saturate.

## Solved example 1: the price split matters

Take $\gamma=0.2$ and a fixed sum of fees equal to six. Under $(p_A,p_B)=(0,6)$, solving the simultaneous equations gives $(n_A,n_B)=(11.25,6.25)$. Total fee revenue is $0(11.25)+6(6.25)=37.5$. Under the equal split $(3,3)$, membership is $(8.75,8.75)$ and fee revenue is $3(8.75)+3(8.75)=52.5$. Total posted fees are equal in the two cases, but participation and revenue are different. Both sets of numbers are hypothetical and abstract from transaction prices, platform variable costs, advertisements and user heterogeneity.

## Solved example 2: symmetric platform pricing

Assume costs are zero in the same toy system and restrict attention to equal fees $p_A=p_B=p$. The fixed point implies $n_A=n_B=(10-p)/(1-0.2)=1.25(10-p)$; revenue is

$$
R(p)=2p\frac{10-p}{0.8}=2.5p(10-p),\quad R'(p)=25-5p.
$$

The unique symmetric revenue maximum is $p=5$, membership $n_A=n_B=6.25$ and total revenue $62.5$. This maximizes the platform's fee revenue under the restriction and constructed demand. It does not generally maximize total welfare, and allowing asymmetric costs, advertising revenue or differentiated tastes changes the optimal split.

## Platform competition, homing and bottlenecks

A user *single-homes* if she primarily joins one platform; she *multihomes* if she joins several. In a competitive bottleneck situation, one group may multihome while another mostly single-homes, giving platforms bargaining leverage over access to the latter group. That can generate high charges on the multihoming side even when platforms compete vigorously for the single-homing side. A free or subsidized membership fee can then be profitable because it increases the attractiveness of the platform to paying users on the other side. However, low fees on one side do not by themselves imply a cross-subsidy: marginal acquisition, servicing costs and monetization must be measured.

Platforms may also set rules governing information, ranking, payment processing, interoperability and disputes. Such governance can reduce fraud and search costs while potentially limiting alternative distribution channels. A simple price vector misses these decisions. It is therefore dangerous to treat all online marketplaces as interchangeable versions of a card network, or all cross-group participation as beneficial: congestion, harmful advertising and data misuse can generate negative cross-side effects.

## Counterexamples and model boundaries

If buyer and seller can bargain frictionlessly and transfer money freely, some platform fee reallocations may be neutralized by adjustments in bilateral prices, making a claim of two-sided pricing effects less compelling. With nontransferable benefits, cash constraints, price regulation or fixed membership decisions, neutrality may fail. A platform serving only one meaningful group but selling two products is not necessarily two-sided. The simple linear equations also cannot describe adoption thresholds, tipping or multi-equilibrium network dynamics without substantial modification.

## A necessary distinction: transactions versus membership

Membership count and completed matches are not interchangeable. Two platforms can have the same number of registered merchants and buyers but different search efficiency, fraud prevention, matching rates and volume. A model in which each extra participant benefits all participants uniformly can exaggerate gains when demand is congested or matches are geographically constrained. For a ride service, an additional driver in an already saturated district may have little value while a driver in an underserved district may materially reduce waiting time. For a payment system, wide acceptance and actual payment frequency can respond differently to fixed and usage fees. Researchers should model each margin before attributing welfare changes to participation alone.

## Evidence and policy implications

Testing two-sided demand requires linked information on participation, interactions, fees on both sides, quality, multihoming and outside options. A price cut often follows anticipated growth, so naive before–after correlations can overstate the causal effect. An instrument or experiment on one side should track responses on both sides, including substitution away from competing platforms. Estimating only the paying side risks neglecting welfare on the subsidized side. Nonprice harms such as ranking bias, self-preferencing and privacy loss require additional evidence, not automatic extrapolation from fees.

Regulatory remedies can include transparency, interoperability or access requirements, but imposed price symmetry may reduce participation when cross-side externalities differ. Evaluation should compare total participation and welfare with feasible, enforceable alternatives and distributional consequences for smaller merchants, new developers and users with few switching options. See [market power](market-power.md), [platform price structure](platform-price-structure.md), and [vertical foreclosure](vertical-foreclosure.md); the broader Nobel connection is the [2014 chapter](../chapters/2014.md).

## Primary research and attribution

- [Rochet and Tirole (2003), *Platform Competition in Two-Sided Markets*](https://doi.org/10.1162/154247603322493212): platform competition and price allocation; the linear equations here are our own teaching example.
- [Rochet and Tirole (2006), *Two-Sided Markets: A Progress Report*](https://doi.org/10.1111/j.1756-2171.2006.tb00036.x): structure-versus-level distinction and types of externality.
- [Armstrong (2006), *Competition in Two-Sided Markets*](https://doi.org/10.1111/j.1756-2171.2006.tb00037.x): single-homing, multihoming and bottleneck analysis.

## Assessment with solutions

**Exercise 1.** If $\gamma=0$, what happens to cross-group price effects? **Solution:** $n_A=10-p_A$ and $n_B=10-p_B$; in this particular model participation feedback vanishes, though other transaction links could still exist.

**Exercise 2.** With $\gamma=0.2$ and $p_A=p_B=2$, compute membership. **Solution:** $n_A=n_B=(10-2)/0.8=10$.

**Exercise 3.** Can a free side have welfare losses from a platform policy? **Solution:** yes. Lower quality, exclusion of alternatives, data extraction and limited choice can harm it even with a zero monetary fee; identify and measure these channels separately.

## Editorial and verification limits

These are **not peer-reviewed** teaching notes; all numerical examples are constructed, not research replications. Platform classification, homing assumptions, causal identification, pass-through and legal implications require independent specialist examination before web publication.
