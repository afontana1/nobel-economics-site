---
slug: core-selecting-auctions
title: "Core-selecting package auctions: coalitions, VCG and prices"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2020]
---

# Core-selecting package auctions: coalitions, VCG and prices

## 1. The question: when can winners be displaced by a coalition?

A **core-selecting package auction** chooses an allocation and payments such that, relative to the **submitted bids**, a coalition of bidders together with the seller cannot rearrange the goods in a feasible way and make all relevant members better off. Core selection is particularly valuable when two licenses are complements for one operator but are individually useful to other operators. It addresses a drawback of Vickrey–Clarke–Groves (VCG) payments: with complementarities, VCG's externality charges can leave enough money on the table that the seller and losing bidders would jointly prefer a different transaction.

This is not a claim that the auction delivers the true welfare optimum, that it makes truthful bidding dominant, or that core payments must be unique. The **reported-bid core** can differ from the core under actual preferences. A payment-selection rule (minimum revenue, nearest-to-VCG, bidder-optimal in a specified sense) is a substantive part of the mechanism, not cosmetic accounting.

## 2. Bid environment and allocation

There is one seller, set of items $M$, and bidders $i=1,\ldots,n$. Bidder $i$ submits a value $b_i(S)$ for receiving bundle $S\subseteq M$, with $b_i(\varnothing)=0$. In a conventional XOR package-bid interpretation a bidder receives at most one selected bundle. Feasible allocations $x$ assign disjoint bundles and maximize reported surplus

$$
W(N)=\max_{x\in\mathcal F}\sum_{i\in N}b_i(x_i).
$$

A winner's utility at payment $p_i$ is $u_i=b_i(x_i)-p_i$ under reported, quasilinear values, and the seller's utility is $u_0=\sum_i p_i$. Assume for the teaching model there is no seller reserve valuation, disposal cost, tax or outside financing. The allocation is efficient **with respect to bids**, not necessarily true valuations.

For any subset of bidders $S$, the seller and members of $S$ can obtain at most $W(S)$ from a coalition reallocation. A core payoff vector satisfies

$$
 u_0+\sum_{i\in S}u_i\geq W(S)
 \quad\text{for every bidder set }S,
$$

and $u_0+\sum_i u_i=W(N)$ for the efficient outcome, with individual-rationality/nonnegative-utility conditions as appropriate. The inequality is the **coalition constraint**. When packages are complements, it can be stronger than the conditions implicit in individual VCG pivot payments.

## 3. Fully solved example: two local bidders and a global bidder

Two items A and B are sold together or separately. Local bidder 1 values A at 7 and has no interest in B; local bidder 2 values B at 7; global bidder G values the package AB at 10 and no proper subset. Reported welfare is maximized by giving A to 1 and B to 2, totaling 14 rather than 10. Assume no alternative bids.

The VCG pivot payment of bidder 1 is the lost welfare to *other bidders* from admitting 1:

$$
 p_1^{\mathrm{VCG}}=W(N\setminus\{1\})
 - \sum_{j\ne1}b_j(x_j^*)=10-7=3.
$$

Likewise $p_2^{\mathrm{VCG}}=10-7=3$, so the seller collects only 6. Global bidder G loses and pays zero. The seller plus G could instead transact at some price strictly between 6 and 10, making both better off relative to the VCG result. Thus the VCG outcome is outside the core **for the reported bid profile**.

For the coalition consisting of the seller and G **alone**, the core requires $p_1+p_2\geq10$. For the coalition consisting of the seller, G **and local winner 2**, it requires $p_1\geq3$; the symmetric coalition including local winner 1 implies $p_2\geq3$. A seller-plus-local coalition without G does *not* generate these stronger inequalities. Winner individual rationality requires $p_1\leq7$, $p_2\leq7$. Therefore the feasible payment region includes

$$
3\leq p_1\leq7,\qquad3\leq p_2\leq7,
\qquad p_1+p_2\geq10.
$$

The symmetric vector $(p_1,p_2)=(5,5)$ is in this region and raises seller revenue 10; winner utilities are 2 and 2. Any perturbation such as $(6,4)$ with the same total is also feasible, showing that **core selection alone does not pick unique payments**. A minimum-revenue core rule minimizes $p_1+p_2$, giving 10 here; an additional tie-break is needed to distinguish (5,5) from (6,4).

## 4. A second example: substitutability changes the picture

Remove the global bidder, keeping only the two local bidders each bidding 7 for a different item. The efficient allocation still gives A to 1 and B to 2, but now $W(N\setminus\{1\})=7$ and other bidders' allocated value is 7. Thus $p_1^{VCG}=0$ and similarly $p_2^{VCG}=0$. With no competing use of either object, zero payments satisfy the relevant seller-plus-bidder core constraints. Reintroducing the global package bid creates a competitive **coalition** that forces the combined winners to pay at least 10. It is the complementarity and feasible alternative use, not some abstract preference for high seller revenue, that creates the discrepancy.

Ausubel and Milgrom's analysis relates Vickrey/core divergence to departures from substitutability and shows why proxy or ascending package formats merit study. Day and Raghavan (2007) present practical payment and constraint-generation approaches; Day and Milgrom analyze core-selecting package auctions and incentive trade-offs. These are distinct mechanisms with distinct strategic claims.

## 5. Implementing constraints at scale

In an auction with many packages, explicitly writing every coalition constraint is usually infeasible because there are exponentially many subsets. A common computational strategy starts with a manageable payment program, solves a **separation problem** to find the coalition with the largest violation, adds the corresponding constraint, and iterates. The winner-determination problem itself is a set-packing or integer-programming problem for typical XOR bids. Numerical stability, tie-breaking, reserve values, communication rules and computational limits can influence outcomes.

One possible second-stage objective is minimizing $\sum_i p_i$ subject to core and participation constraints. Another is minimizing the squared distance from the VCG payment vector subject to core constraints. In the symmetric worked example the latter gives $(5,5)$; in more complex cases, the two objectives may not coincide. Neither automatically creates dominant-strategy truthfulness, even though the underlying VCG vector has that property under its ideal assumptions.

## 6. Incentives and policy application

Core-selecting rules may reduce incentives to split bids across shill identities or to manipulate the seller with coalition threats, but **the mechanism is not universally shill-proof, collusion-proof or fully strategy-proof**. Claims depend on the exact bidding and payment rule. Bidders may shade or reshape package bids in anticipation of the core-payment solver. If a regulator is auctioning spectrum or procurement lots, it must disclose bidder eligibility, package feasibility, budgets, reserve values, tie-breaking, payment methods, and whether post-auction bargaining is allowed.

An empirical evaluation should compare prices, revenue, license use, service coverage, auction duration, participation and post-auction investment, while recognizing that formats attract different bidders. A higher revenue number is neither automatically more efficient nor automatically fairer. Bid data may not identify true values, particularly when bidders face financing constraints or complementarities.

## 7. Exercises with solutions

**Exercise 1: stronger global competition.** Change G's AB bid from 10 to 12. Find the efficient allocation, VCG charges, and symmetric minimum-revenue core payments. **Solution:** locals still win, since $14>12$. VCG charges become $12-7=5$ each, total 10. The core total-payment constraint is $p_1+p_2\geq12$, and symmetric minimum-revenue payments are $(6,6)$; each local winner retains utility 1.

**Exercise 2: infeasible global demand.** If G bids 16 for AB, who wins? **Solution:** the efficient reported-value winner is G at 16, not the two locals at 14. A solver that forces locals to win is no longer reporting the welfare-maximizing allocation; the previous payment inequalities cannot simply be reused.

**Exercise 3: nonunique prices.** In the original example, verify $(6,4)$. **Solution:** payments total 10, both lie between 3 and 7 and hence satisfy all listed coalition/participation bounds. They select a different point from $(5,5)$ even though total seller revenue is identical.

**Exercise 4: reporting caveat.** Can an analyst call the (5,5) allocation “true welfare optimal”? **Solution:** not from bids alone. Efficient **reported** allocation requires truthful preferences, which core-selecting payment rules do not generally make dominant strategies.

## 8. Primary sources, cross-links and open scholarly checks

- [Ausubel and Milgrom (2002), *Ascending Auctions with Package Bidding*](https://doi.org/10.2202/1534-5963.1019): original publication record and Stanford research abstract checked.
- [Day and Raghavan (2007), *Fair Payments for Efficient Allocations in Public Sector Combinatorial Auctions*](https://doi.org/10.1287/mnsc.1060.0662): original INFORMS abstract and metadata checked; computational selection approach.
- [Day and Milgrom (2008), *Core-selecting package auctions*](https://doi.org/10.1007/s00182-007-0100-7): original paper preprint and metadata checked; coalition and incentive properties.

See [VCG](vcg-mechanism.md), [combinatorial auctions](combinatorial-auctions.md), [exposure problem](exposure-problem.md), [revenue equivalence](revenue-equivalence.md), [budget balance](budget-balance.md), [matching with contracts](matching-with-contracts.md), and the [2020 Nobel chapter](../chapters/2020.md). The simple inequalities are checked examples, not a general complete description of all combinatorial-auction cores. Unrestricted full theoretical and empirical review remains pending. **Status: substantial teaching revision, unreviewed.**
