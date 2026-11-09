---
slug: pareto-efficiency
title: "Pareto efficiency: feasible improvement, exchange and welfare limits"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1994, 1998, 2007]
---

# Pareto efficiency: feasible improvement, exchange and welfare limits

**Definition.** An allocation is **Pareto efficient** if no *feasible* alternative makes at least one person strictly better off without making anyone else worse off. A move that satisfies this improvement criterion is a Pareto improvement. The definition is ordinal and does not require comparing different people's utility levels. It is a necessary or useful benchmark for avoiding waste, not a sufficient standard for fairness or maximizing a chosen [social welfare function](social-welfare-function.md). See also [public-goods provision](public-goods-provision.md) and [1998 welfare economics](../chapters/1998.md).

## 1. Formal definition and the feasible set

Let $X$ be the set of allocations satisfying resource, technology, legal and other constraints, and let $u_i(x)$ denote person $i$'s preference representation at allocation $x$. An allocation $x^*$ is Pareto efficient when there is no $x\in X$ such that $u_i(x)\ge u_i(x^*)$ for every $i$, with strict inequality for at least one person. Efficiency always depends on what the analyst has included in $X$. A solution can be Pareto efficient within a restricted program but inefficient if a missing trading or risk-sharing opportunity is allowed.

This is different from **Pareto dominance** between two specified allocations. Dominance is a pairwise comparison; efficiency is a global claim about all feasible alternatives. Efficient allocations need not be unique. A new policy can create winners and losers while taking society from one efficient allocation to another; in such cases the Pareto test is silent without compensation.

## 2. Why efficiency alone does not solve distribution

Imagine a fixed endowment of 100 consumption units, two people, strictly increasing utilities $u_1=\sqrt{c_1}$ and $u_2=\sqrt{c_2}$, and feasibility $c_1+c_2\le100$. Every allocation using the full 100 units with $c_i>0$ is Pareto efficient: increasing one person's consumption necessarily reduces the other's. In particular, $(c_1,c_2)=(99,1)$ and $(50,50)$ are both efficient, even though most evaluators would distinguish their distributive consequences.

If a planner maximizes $\sqrt{c_1}+\sqrt{c_2}$ with equal weights, the first-order condition $1/(2\sqrt{c_1})=1/(2\sqrt{c_2})$ yields the equal allocation. If the planner instead uses weights 4 and 1, the condition $4/(2\sqrt{c_1})=1/(2\sqrt{c_2})$ implies $c_1/c_2=16$ and the optimum becomes $(1600/17,100/17)\approx(94.118,5.882)$. Both maximizers are Pareto efficient; different weights select very different points on the same frontier.

## 3. Exchange efficiency and marginal rates of substitution

With two private goods $x,y$ and two consumers at an interior allocation, efficiency of exchange requires that the consumers' marginal rates of substitution coincide. Suppose $u_i(x_i,y_i)$ is continuously differentiable, strictly increasing and locally concave. If person 1's willingness to give up $y$ for another unit of $x$ differs from person 2's, a sufficiently small mutually beneficial trade can be constructed. Therefore the condition is

$$
MRS_1^{xy}=\frac{\partial u_1/\partial x_1}{\partial u_1/\partial y_1}
=\frac{\partial u_2/\partial x_2}{\partial u_2/\partial y_2}=MRS_2^{xy}.
$$

Equality is a necessary interior condition under regularity, not a blanket sufficiency theorem for nonconvex choices. Feasible trade can be blocked by transaction costs, missing property rights, information asymmetry, borrowing constraints or strategic behavior. Real-world outcomes need not be efficient simply because consumers and firms make individually optimizing choices.

## 4. Production efficiency and public expenditure

With competitive production and convex technology, efficiency requires that the rate at which production can transform one private good into another equals consumers' marginal rate of substitution, after accounting for external effects. If the resource constraint is $y=F(x)$ and utility is $U(x,y)$, an interior optimum satisfies $MRS^{xy}=-F'(x)$ under consistent units. An external pollution damage omitted from firms' private costs breaks the equality between private and social trade-offs.

For a shared public good $G$, the criterion changes fundamentally: when all households consume the same quantity, **sum** marginal rates of substitution in units of the private good. With quasi-linear utilities $x_i+b_i(G)$, the [Samuelson public-goods condition](public-goods-provision.md) is $\sum_i b_i'(G)=C'(G)$. The distinction between horizontal summation of private demands and vertical summation of public-good valuations is essential. A statement such as “competition always yields Pareto efficiency” ignores public goods, market power and incomplete information.

## 5. First and second welfare theorems: what is actually assumed

The **first welfare theorem** states, under a familiar set of assumptions including local nonsatiation and complete competitive markets, that a competitive equilibrium allocation is Pareto efficient. This is not a theorem about any policy labeled pro-market. It presumes price-taking behavior and well-defined markets for relevant goods, states and external effects. The **second welfare theorem** additionally uses convexity and other regularity conditions to support suitable efficient allocations with a price system after appropriate redistribution of initial wealth.

That second theorem is sometimes paraphrased as “redistribute endowments, then let markets allocate efficiently.” In reality, lump-sum redistributions may be politically or informationally infeasible, and production technologies may be nonconvex. The first and second theorems are different logical claims: one concerns properties of equilibrium given endowments, while the other concerns supportability of alternative efficient allocations. Neither states that market outcomes are equitable.

## 6. Potential compensation and the Kaldor–Hicks test

Cost–benefit analyses often label a project desirable if winners' willingness to pay exceeds losers' compensation requirements. Such a **potential compensation** or Kaldor–Hicks test can rank changes that are *not* Pareto improvements, because compensation need not occur. It also relies on monetary valuation and may be sensitive to the initial distribution of wealth: an additional dollar can have different welfare significance for different households.

Consider a project that creates a gain of 15 for one group and a loss of 10 for another. Aggregate willingness-to-pay arithmetic suggests a net gain of 5. Without an implemented transfer, however, the losing group is worse off and the project fails the strict Pareto-improvement test. With an actual costless transfer of 12 from the winner to the loser, the former retains 3 and the latter gains 2, so the compensated move is Pareto-improving. Administrative costs, liquidity constraints and legal obstacles can prevent this apparently simple transfer.

## 7. Exercises with solutions

**A. Feasible allocation.** With total consumption fixed at 100 and both utilities increasing, is $(70,30)$ efficient? **Solution:** yes, within this particular fixed-endowment two-person economy; making either person better off in their own consumption necessarily deprives the other. Efficiency says nothing about how equal the split is.

**B. Weighted planner.** Maximize $4\sqrt{c_1}+\sqrt{c_2}$ subject to $c_1+c_2=100$. **Solution:** the first-order conditions give $c_1=16c_2$, so $(c_1,c_2)=(1600/17,100/17)$.

**C. Compensation.** A reform benefits A by 8 and harms B by 5 in transferable money terms. Is it a Pareto improvement as implemented without transfers? **Solution:** no. If a costless transfer of 6 from A to B is implemented, both gain: A retains 2 and B gains 1.

## 8. Empirical and ethical boundaries

Pareto comparisons need reliable predictions of the feasible alternatives and individuals' consequences. Distributional weights, rights, procedural fairness and environmental thresholds are separate dimensions. The welfare frontier can itself be estimated with error, while future generations and nonhuman impacts may not have revealed market preferences. Welfare analysis should therefore not declare a reform “unambiguously efficient” merely because aggregate output rises.

The distinction between efficiency and normative ranking belongs to the classic welfare-economics tradition of [Bergson (1938)](https://doi.org/10.2307/1881737), while [Samuelson (1954)](https://doi.org/10.2307/1925895) derives a special condition for public goods. The numerical distribution examples here are synthetic; their point is logical rather than empirical. For the explicit choice among efficient allocations, consult [social-welfare functions](social-welfare-function.md), [poverty measurement](poverty-gap-index.md) and [social choice](social-choice.md). This remains an unreviewed pedagogical account, not a complete proof of general-equilibrium welfare theorems.
