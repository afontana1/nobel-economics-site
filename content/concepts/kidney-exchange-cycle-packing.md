---
slug: kidney-exchange-cycle-packing
title: "Kidney exchange cycle packing: integer programming and feasibility"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2012]
---

# Kidney exchange cycle packing: integer programming and feasibility

## From a compatibility graph to an optimization problem

In kidney exchange, a directed graph represents potential donations among pairs. **Cycle packing** chooses a collection of vertex-disjoint directed cycles, often subject to an upper bound on cycle length, to optimize a stated objective. The prohibition on reusing a vertex matters because a patient/donor pair cannot participate in two competing exchanges at once. The mathematical problem is related to combinatorial optimization and set packing. It is not the same as simply following the single longest cycle or the largest number of compatible edges. See [kidney exchange](kidney-exchange.md), the [2012 chapter](../chapters/2012.md) and [top-trading cycles](top-trading-cycles.md).

Abraham, Blum and Sandholm studied computational methods for clearing barter and kidney-exchange markets. Their work builds on the economic market-design literature including Roth, Sönmez and Ünver. Algorithmic correctness must be separated from the quality of medical compatibility information and from ethical allocation rules.

## The binary cycle formulation

Let $V$ be a set of pairs, $E$ a set of directed compatible donation possibilities, and $\mathcal C$ the enumerated medically and operationally admissible cycles. For each cycle $c$, define binary choice $x_c\in\{0,1\}$ and value $w_c$ equal to the number of transplants or another carefully defined score. The basic integer program is

$$
\max_{x}\ \sum_{c\in\mathcal C}w_cx_c
\quad\text{subject to}\quad
\sum_{c\ni v}x_c\le1\ \forall v\in V,\qquad x_c\in\{0,1\}.
$$

The vertex inequalities prevent a pair appearing in multiple selected cycles. Additional feasibility constraints can cap length, restrict geography, enforce operating-room capacity or rule out uncertain edges. A transplant-count objective uses $w_c=|c|$ for cycles of paired donors. In a clinical implementation, weights based on expected outcomes require external medical validation; assigning an invented score does not transform it into an ethically endorsed priority.

## Solved example 1: greedy selection is not optimal

Consider five pairs $A,B,C,D,E$ and three feasible cycles: $c_1=(A,B)$ with weight 2; $c_2=(B,C,D)$ with weight 3; $c_3=(D,E)$ with weight 2. The constraints at vertices B and D are $x_1+x_2\le1$ and $x_2+x_3\le1$. All remaining constraints are automatically respected by these choices. A greedy selection of $c_2$ yields total weight 3. Selecting $c_1=c_3=1$ and $c_2=0$ yields weight 4. There is no feasible solution using all three, so 4 is the optimum. The comparison shows why looking for the biggest cycle first can be suboptimal even in a tiny pool.

## Solved example 2: what the linear relaxation can exaggerate

Suppose three two-cycles share vertices pairwise, with each cycle worth 2. Let cycles use $(A,B)$, $(B,C)$ and $(A,C)$. Any integer feasible solution selects at most one, so the maximum is 2. If binary constraints are relaxed to $0\le x_c\le1$, setting $x_1=x_2=x_3=1/2$ satisfies each vertex bound, because each vertex belongs to two cycles and has total use 1. The relaxed objective is $2(1.5)=3$, greater than the feasible integer optimum. Writing the relaxation explicitly,

$$
0\le x_c\le 1\quad(c\in\mathcal C)
$$

A linear-programming bound is not necessarily an implementable medical plan. Branch-and-bound, cutting planes or specialized matching algorithms may be needed to restore integrality.

## Mathematical limits and computational structure

With only two-way exchanges, the model has a close connection to maximum matching in an undirected graph, provided both directed donation edges are present for every selected pair. When cycles of length three or more are allowed, the combinatorics change and the problem can become substantially harder. Length limits make the number of candidate cycles manageable in some instances but do not eliminate combinatorial difficulty at scale. A solver's reported optimality gap and stopping rule are as important as the objective value.

The graph can contain arcs $i\to j$ that pass preliminary tests but fail a later clinical crossmatch. Robust and stochastic variants can represent uncertain compatibility, cancellations and contingencies. Simply multiplying each cycle's weight by an independent success probability can be misleading when failures are correlated or when one failed link collapses a synchronized cycle. A full operations model needs the protocol for replacement edges and whether surgery can be postponed.

## Chains from altruistic donors

An altruistic donor initiating a chain is not a vertex in a closed reciprocal cycle of pairs. Chains can be enumerated as directed paths rooted at an altruistic donor, using each paired vertex at most once, but their execution may be sequential, introducing dropout risk. A combined cycle-and-chain optimization can extend the binary formulation with variables for admissible chains and vertex constraints across both classes. However, the probability of successful execution, donor safeguards, permissible lengths and allocation policy must enter separately; applying cycle weights mechanically to chains is not justified.

## Fairness and operational requirements

A count-maximizing solution can exclude patients with few compatibility opportunities if alternative cycles generate more transplants. Equity objectives may reserve opportunities for highly sensitized patients, prioritize waiting time, or balance geographic access, but any such priority requires explicit ethical and clinical authorization. Optimization does not itself choose which objective is socially legitimate. Hospitals may also face limited operating rooms, transport uncertainty, timing windows, and incomplete donor availability. These constraints create a difference between *graph-theoretic potential* and *transplants actually performed*.

For empirical evaluation, analysts should report pool composition, how compatibility was assessed, the time horizon, the rule for handling failed crossmatches, and realized outcomes. Comparing two algorithms on different graph snapshots without holding those factors fixed can produce misleading conclusions. Computation can determine an optimum under well-specified inputs, but it cannot verify that the inputs encode all relevant human risks or that patients voluntarily consent.

## Source-to-claim map

- [Abraham, Blum and Sandholm (2007), *Clearing Algorithms for Barter Exchange Markets: Enabling Nationwide Kidney Exchanges*](https://www.cs.cmu.edu/~avrim/Papers/ec150abraham.pdf): foundational algorithmic treatment.
- [Roth, Sönmez and Ünver (2004), *Kidney Exchange*](https://doi.org/10.1162/0033553041382157): economic market-design foundation.
- [Roth, Sönmez and Ünver, NBER Working Paper 10002](https://www.nber.org/papers/w10002): public research summary, not the source of these invented integer-program instances.

## Exercises and solutions

**Exercise 1.** In example 1, write the two binding overlap constraints. **Solution:** $x_1+x_2\le1$ and $x_2+x_3\le1$.

**Exercise 2.** Explain the integrality gap in example 2. **Solution:** The integer optimum is 2, the fractional relaxation attains 3, and the gap is 1 in objective units or a ratio of 1.5.

**Exercise 3.** Why not optimize raw candidate edges rather than cycles? **Solution:** Individual edges may not form reciprocal feasible exchanges, and selecting them independently can leave donors or patients without an executable coordinated plan.

## Auditing a solver's claimed optimum

For a small instance, enumerate feasible cycle subsets and verify vertex-disjointness manually. For larger cases, an integer solver should return a feasible selected set, a best known objective value, and when available a rigorous upper bound. If a solver reports four prospective transplants but no bound, the result may be good without being demonstrably optimal. If an upper bound equals the objective, optimality is certified for that mathematical model. This distinction is important when discussing 'maximum' kidney exchange outcomes publicly. Even a certified optimum can change after crossmatching, clinical decisions or updates to the pool; a proof about an input graph is never a proof of eventual surgical success.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Algorithms and examples are synthetic and must not be used to prioritize actual patients or plan surgical operations.
