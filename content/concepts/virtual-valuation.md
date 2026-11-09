---
slug: virtual-valuation
title: "Virtual valuation: incentive compatibility and optimal auction revenue"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2007, 2020]
---

# Virtual valuation: incentive compatibility and optimal auction revenue

## Why a seller may prefer less than maximum surplus

**Virtual valuation** is the transformation of a bidder's private monetary value that enters the seller's expected-revenue objective in a regular optimal auction model. Roger Myerson's 1981 analysis shows how incentive compatibility converts the revenue problem into a form resembling welfare maximization, but with **virtual** rather than literal values. Under suitable regularity, the optimal mechanism assigns the object to the bidder with highest nonnegative virtual value; for symmetric independent bidders this yields a reserve-price version of a second-price auction. See [mechanism design](mechanism-design.md), [common-value auctions](common-value-auctions.md), [revenue equivalence](revenue-equivalence.md), **ironing**, the [2007 chapter](../chapters/2007.md), and the [2020 chapter](../chapters/2020.md).

The seller's objective differs from total surplus because making truthful reporting attractive can leave information rents to high-value bidders. A virtual value need not be the bidder's real willingness to pay, a market price, or a social benefit. Its negative values do not mean the person dislikes the item. They indicate, under the model, that allocating the item at that type can reduce expected revenue relative to withholding it.

## Environment and the transformation

Assume a seller has one indivisible item, zero private use value, and risk-neutral bidders with quasilinear utility. Bidder $i$ privately observes value $v_i$ drawn independently from a known continuous distribution $F_i$ with positive density $f_i$ over its support. Bids are reports to a direct mechanism; an allocation probability $x_i(v_i)$ and expected payment $p_i(v_i)$ are induced after averaging over other types. For an incentive-compatible and individually rational mechanism whose lowest type receives zero expected information rent, the envelope condition gives

$$
p_i(v_i)=v_i x_i(v_i)-\int_{\underline v_i}^{v_i}x_i(t)\,dt.
$$

This identity requires a nondecreasing interim allocation rule and normalization of the lowest type's expected utility. To get expected payment, integrate against $f_i$. Changing the order of integration in the second term yields $\int x_i(t)[1-F_i(t)]dt$. Therefore

$$
\mathbb E[p_i]=\int x_i(v)\left[v f_i(v)-(1-F_i(v))\right]dv=\mathbb E[\phi_i(v_i)x_i(v_i)],
$$

with **virtual valuation**

$$
\phi_i(v)=v-\frac{1-F_i(v)}{f_i(v)}.
$$

The term $(1-F)/f$ is the inverse hazard rate: it measures an information-rent adjustment associated with the probability of higher valuations. The identity is a conditional revenue representation, not a universal formula for every auction format or correlated-information setting. If the seller has marginal opportunity cost $c$, the relevant contribution becomes $\phi_i(v)-c$ in a simple model.

## Worked example 1: one uniformly distributed buyer

Let $v\sim U[0,100]$. Then $F(v)=v/100$, $f(v)=1/100$, and $(1-F(v))/f(v)=100-v$. Thus $\phi(v)=2v-100$, which reaches zero at $v=50$. A seller who posts price $r$ sells with probability $1-r/100$, so revenue is $R(r)=r(1-r/100)$. Differentiating yields $R'(r)=1-2r/100$, with maximum at $r=50$. Expected revenue is $R(50)=50(.5)=25$.

A buyer with true value 40 can still value the object positively at a low enough price, yet its virtual valuation is -20. The optimal revenue policy withholds it at posted price 50. This is precisely how revenue maximization can sacrifice feasible gains from trade. A welfare planner concerned with total surplus and no allocation cost would usually allocate to any buyer with positive value, so it pursues a different objective.

## Worked example 2: two independent uniform bidders

With two independent values uniform on $[0,100]$, each virtual value is $2v_i-100$. The optimal regular symmetric mechanism sells to the highest value only if that value is at least 50. It is implementable as a second-price auction with reserve 50: the winner pays the greater of the reserve and the second-highest value. To compute expected revenue, let $M=\max(v_1,v_2)$; its density is $f_M(m)=2m/10000$ on the interval. Myerson's revenue identity gives

$$
\mathbb E[\text{revenue}]=\int_{50}^{100}(2m-100)\frac{2m}{10000}\,dm=\frac{125}{3}\approx41.6667.
$$

Without a reserve, an efficient standard second-price auction with two iid uniform bidders earns the expected second-highest value, which is the expected minimum, $100/3\approx33.3333$. Thus the reserve raises expected seller revenue in this teaching example, although it sometimes prevents trade. The comparison assumes no entry effects, seller value, budget constraints or collusion. It does not predict that reserves raise expected revenue in every market.

## Regularity, ironing and non-symmetric bidders

A distribution is called **regular** in this context when $\phi(v)$ is nondecreasing. Under regularity and independence, choosing the feasible allocation with greatest nonnegative virtual surplus gives the revenue-maximizing rule subject to incentive constraints. If $\phi$ is nonmonotone, mechanically choosing the highest raw virtual value could generate an allocation probability that falls as a bidder's report rises, violating incentive compatibility. Myerson's **ironing** replaces problematic segments with a suitably monotone virtual-value schedule. The resulting optimal mechanism may pool ranges of types.

With asymmetric distributions, the bidder with the highest literal value need not have the highest virtual value. A lower-value bidder from a distribution with a smaller information-rent adjustment can sometimes win. That result concerns the seller's revenue objective and might conflict with allocative efficiency. It should not be taken as a fairness recommendation; many practical auctions are subject to legal and distributional constraints that the baseline model does not represent.

Common-value auctions, correlated private information, repeated procurement and multidimensional bidder types change the incentive problem. Expected seller revenue may no longer be summarized by allocating to a simple independent-type virtual-value ranking. Entry costs can also overturn the effects of a higher reserve on participation. It is incorrect to apply $v-(1-F)/f$ blindly to bidder budgets, market prices or subjective surveys without a justified model of the value distribution and its support.

## Empirical and normative interpretation

Using the formula in a real auction requires specifying an estimable distribution $F_i$ and density $f_i$. Bid data do not always reveal private values directly because strategic bid shading, reserve prices and selection affect observations. Nonparametric estimation near the upper tail can make the hazard-rate adjustment noisy. Mechanism changes can alter bidder entry, information acquisition and collusion. A credible counterfactual must explain how these margins are treated and how uncertainty in the estimated value distribution propagates to revenue projections.

The seller may care about more than revenue: efficient allocation, competition, coverage obligations or the distribution of surplus. A reserve that increases revenue can reduce allocation probability and consumer benefit. Governments selling spectrum or procuring services may face public-interest objectives unlike those of a private seller of one object. Myerson's theorem provides a benchmark that isolates incentives; it does not settle the appropriate social objective.

## Source-to-claim map

- [Myerson (1981), *Optimal Auction Design*](https://doi.org/10.1287/moor.6.1.58): primary characterization of incentive-compatible optimal auctions, virtual values and related regularity conditions.
- [University of Chicago Library, bibliography for Roger Myerson](https://www.lib.uchicago.edu/research/help/bibliographies/econfac/myerson/): independent bibliographic confirmation; not a substitute for mathematical proof verification.
- [Royal Swedish Academy (2020), advanced scientific background](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf): later auction-design perspective, distinct from the origin of the 1981 virtual-value theorem.

## Exercises and worked solutions

**Exercise 1.** For $v\sim U[0,80]$, calculate $\phi(v)$ and the zero-cost optimal one-buyer reserve. **Solution:** $\phi(v)=2v-80$; it becomes zero at $v=40$.

**Exercise 2.** In the single-buyer $U[0,100]$ example, what is expected revenue with price 60? **Solution:** $60(1-.6)=24$, smaller than the optimum 25 at price 50.

**Exercise 3.** Why can a nonmonotone virtual-value function require ironing? **Solution:** Maximizing unadjusted virtual surplus can allocate less often to some higher reports, violating incentive-compatible monotonicity. Ironing restores the needed allocation ordering in the relevant intervals.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** Probability distributions, valuations and expected revenues are synthetic examples, not observed auction data. Core formulas and publication details were verified against the research lineage at an instructional level; no independent specialist proof review, empirical estimation or auction implementation audit has been performed.
