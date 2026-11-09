---
slug: combinatorial-auctions
title: "Combinatorial auctions"
status: deep-revision-unreviewed
related_prize_years: [1996, 2007, 2020]
last_revised: 2026-11-08
---

# Combinatorial auctions: packages, complementarities and payment design

## 1. Why bidders may need packages rather than isolated objects

An airline may value takeoff and landing slots **together** but not separately; a telecommunications firm may value neighboring frequency licenses in combination; a logistics company may need several route rights to operate a service. A **combinatorial auction** permits bids on subsets $S$ of a set of items $M$. This accommodates **complementarities**, where $v(A\cup B)$ exceeds the value of acquiring the subsets individually, and substitutions, where additional items add little value once one alternative is obtained. An auction permitting bundle bids does not by itself specify how winners are determined, what they pay or whether truthful reporting is optimal.

Let each bidder $i$ have a valuation function $v_i:2^M\to\mathbb R$, often normalized by $v_i(\varnothing)=0$. Bidder $i$ may submit reported package bids $b_i(S)$ for specified bundles. The auctioneer must choose compatible winners: no item may be allocated to two bidders, and a bidder cannot receive inconsistent packages under the bid language. If the objective is maximum reported value, the **winner-determination problem** becomes a discrete optimization problem.

A conventional integer formulation has decision variable $x_{iS}\in\{0,1\}$ indicating whether bidder $i$ wins package $S$:

$$
\max_x\sum_i\sum_{S\subseteq M} b_i(S)x_{iS}
$$

subject to

$$
\sum_{i,S:\,j\in S}x_{iS}\leq1\quad\forall j\in M,\qquad \sum_S x_{iS}\leq1\quad\forall i.
$$

The first constraint prevents allocating an item twice; the second enforces an **exclusive-OR (XOR)** bid language where each bidder wins at most one submitted package. Other bid languages require different constraints. Maximizing total *bids* need not maximize true surplus when participants misreport, when important values are omitted, or when exposure and cost constraints are unmodeled.

## 2. Solved example A: explicit package optimization

Two goods, A and B, are for sale. Three bidders submit XOR bids:

- Bidder 1 wants **both items together** and bids 20 for $\{A,B\}$, zero for the single items.
- Bidder 2 bids 11 for $\{A\}$.
- Bidder 3 bids 12 for $\{B\}$.

There are three relevant feasible choices: allocate the bundle to bidder 1 for reported value 20; allocate A to bidder 2 and B to bidder 3 for $11+12=23$; or leave items unsold / allocate only one, never exceeding 12 in value. The maximizing allocation gives A to 2 and B to 3, with objective **23**. It would be incorrect to sum bidder 1's 20 with either single-item bid because the claimed bundles overlap.

Now suppose bidder 1 increases its bundle bid to 25, all else unchanged. Winner determination gives both goods to bidder 1 because $25>23$. This is a straightforward allocation calculation, not a proof that bidding 25 is a truthful or profitable choice—payments have not yet been specified, and $25$ may not be bidder 1's true valuation.

For large numbers of items and package combinations, the winner-determination problem can be computationally difficult (in general it contains weighted set-packing-like problems). However, specific bid languages, limited bundles or special valuation structure can admit more tractable solutions. Computational intractability in the general class does not imply every small package auction is difficult.

## 3. Solved example B: VCG payments with the same bundle bids

Return to the bids $(20,11,12)$ and suppose they are also the bidders' true quasilinear values. If a [VCG mechanism](vcg-mechanism.md) chooses the efficient allocation, bidders 2 and 3 win. Bidder 2's pivot payment equals what everyone else could earn without bidder 2, minus what the others actually earn with bidder 2 allocated A. Without bidder 2, bidder 1 can buy both items for value 20 (better than bidder 3's B-only value 12). With bidder 2 in the chosen allocation, bidder 3 earns value 12. So

$$
p_2=20-12=8.
$$

Without bidder 3, bidder 1's bundle value 20 beats bidder 2's single-A value 11. With bidder 3 present and allocated B, bidder 2 earns 11. Thus

$$
p_3=20-11=9.
$$

The total payment is **17**, while reported welfare is 23; winning utilities are $11-8=3$ and $12-9=3$. The losing bidder pays zero. Notice that **winner payments are not their own bids**. They reflect the external harm of each winner's presence to the other bidders under the VCG pivot rule.

The example illustrates a potential tension. Bidder 1's bundle bid is 20, and the winners' combined VCG payments are 17. Under certain coalition and seller-revenue notions, the bundle bidder and seller can potentially propose a rearrangement that makes them better off, demonstrating that a VCG payment outcome need not lie in the cooperative-game **core**. A core-selecting payment mechanism may address some such incentives but generally does not inherit VCG's universal dominant-strategy truthfulness. The appropriate property depends on the precise definition of the seller's value and outside options.

## 4. The exposure problem

Suppose a bidder values A and B *together* at 20 but receives zero value from either alone. In simultaneous separate ascending auctions, the bidder might win A for 11 expecting to win B, then lose B to a rival. Its payoff could be **$0-11=-11$**: the loss is due to exposure to a partial package. A package bid for $\{A,B\}$ can make the bid conditional on winning both items, preventing this particular loss. But package bids may create **threshold** problems when several small bidders together have more value than one big package bidder and must somehow coordinate bids; package auctions exchange one challenge for others.

Combinatorial clock auctions, ascending proxy designs, and sealed-bid VCG mechanisms differ substantially in information disclosure, activity rules, strategic incentives and computation. For example, a core-selecting pricing rule may balance revenue and coalition stability but weaken individual truthfulness. A clock phase can reveal aggregate price pressure without eliciting every valuation; supplementary bids can carry substantial allocation and pricing information. The word *combinatorial* describes bidding on packages, not one uniquely determined set of rules.

## 5. Market design, empirical evidence and distribution

In spectrum policy, a bidder's value may depend on interference, geography, existing holdings, compatibility with infrastructure and rivals' future positions. These are not necessarily fixed private values: some are common-value risks and some are strategic externalities. Regulators can design package restrictions, coverage obligations, spectrum caps, deposit rules and reserve prices; each changes both efficiency and competition. High auction receipts might be inconsistent with downstream investment, yet low receipts do not automatically indicate failure if social objectives include deployment, entry and service quality.

Empirical evaluation uses full bid logs, eligibility, outcomes, subsequent performance and alternative-rule simulations. Simulated true efficiency is often unobservable because valuations are private. Data reveal bidding behavior under the implemented rule, not automatically what participants would have bid under a counterfactual mechanism. Structural identification typically imposes assumptions about risk, information, entry and equilibrium. [2020 Milgrom–Wilson](../chapters/2020.md) discusses package and spectrum auction design, while Ausubel–Milgrom (2002) develops specific ascending package mechanisms; these are related contributions, not an empirical assertion that all ascending package designs dominate alternatives.

## 6. Exercises and full solutions

**Exercise 1.** In example A, change bidder 1's package bid to 24. Which allocation maximizes reported value? **Solution:** the bundle yields 24 and the two singleton bids yield 23, so bidder 1 gets both, assuming no other bidders or constraints. The fact that 24 wins does not tell us bidder 1's payment in a VCG, first-price or core-selecting auction.

**Exercise 2.** In example A, change bidder 3's bid from 12 to 5 while bidder 1 remains 20 and bidder 2 remains 11. **Solution:** two singletons total 16, below package 20, so bidder 1 wins. Neither good should be allocated to a competing bidder along with bidder 1 because packages overlap.

**Exercise 3.** If bidder 1 has true package value 25 and bids 25, what is the VCG pivot payment when bidder 1 wins against singleton bids 11 and 12? **Solution:** without bidder 1, other bidders can jointly realize 23; with bidder 1 allocated both, others realize zero. Payment is 23 and bidder 1's utility is $25-23=2$.

## Original research routes and editorial provenance

| Claim | Primary/institutional source | Scope of check |
|---|---|---|
| Ascending package bidding with core and proxy designs | [Ausubel and Milgrom (2002), *Ascending Auctions with Package Bidding*](https://doi.org/10.2202/1534-5963.1019) | Publisher and university abstract checked; not a replication |
| Auction theory and practical market design | [2020 Nobel advanced background](https://www.nobelprize.org/prizes/economic-sciences/2020/advanced-information/) | Institutional research synthesis |
| Optimization, pivots and exposure examples | Original two-item synthetic teaching instance | Offline numerical/combinatorial test; not FCC auction data |

**Status:** substantial unreviewed teaching revision, 8 November 2026. Related: [VCG mechanism](vcg-mechanism.md) · [exposure problem](exposure-problem.md) · [core-selecting auctions](core-selecting-auctions.md) · [simultaneous multiple-round auctions](simultaneous-multiple-round-auctions.md) · [common-value auctions](common-value-auctions.md).
