---
slug: matching-with-contracts
title: "Matching with contracts"
status: deep-revision-unreviewed
related_prize_years: [2012, 2020]
last_revised: 2026-11-08
---

# Matching with contracts: stability when terms are part of a match

## 1. From partners to partner–term combinations

In a simple matching market, an assignment pairs an applicant with a school or doctor with a hospital. In a **matching-with-contracts** market, the pairing is not the whole outcome: salary, specialty, duration, insurance terms or location may matter too. A doctor might prefer Hospital X at a higher salary to Hospital Y, and a hospital might prefer a candidate only for a particular contract. Hatfield and Milgrom (2005) developed a unified framework incorporating many-to-one matching, wage markets and related auction structures.

The central insight is that a hospital's behavior must be represented by a **choice function over sets of contracts**, not merely by a ranking of applicants. Existence of stable outcomes and strategy-proofness depend on restrictions such as **substitutability** and a **law of aggregate demand**. They are not unconditional guarantees for any arbitrary choice rule. See [stable matching](stable-matching.md), [strategy-proof matching](strategy-proof-matching.md), [combinatorial auctions](combinatorial-auctions.md), and [2012 Roth–Shapley](../chapters/2012.md).

## 2. Formal market and stability

Let $D$ denote doctors, $H$ hospitals and $X$ feasible contracts. Every contract $x\in X$ names exactly one doctor $d(x)$ and one hospital $h(x)$ and specifies other terms such as pay. Doctor $d$ chooses its preferred contract (or unemployment) from those offered to it; hospital $h$ chooses a subset $C_h(S)$ from any offered contract set $S\subseteq X_h$. A **feasible allocation** $A\subseteq X$ gives each doctor at most one contract; hospital capacity, compatibility and budget conditions are encoded in $C_h$ or explicit feasibility restrictions.

A feasible allocation is **individually rational** if each doctor accepts its assigned contract and each hospital chooses exactly the contracts allocated to it when offered its part of $A$. A **blocking set** consists of contracts outside $A$ that the associated doctors prefer to their assignments and that a hospital would be willing to choose in a feasible renegotiation. When hospitals may simultaneously replace multiple contracts, stability must be defined against the relevant sets, not just single pairs.

An important modeling detail: salary is not automatically a transfer made by a centralized mechanism. If salaries are chosen as part of the contract set, the domain of feasible prices and hospital budgets matter. Ties, couples, minimum staffing requirements, distributional quotas and complementarities may require more complex stability definitions.

## 3. Substitutability and why it drives the algorithms

For hospital $h$, one form of **substitutes** says that if contract $x$ is chosen from a set $T$, it remains chosen after other contracts are removed while $x$ stays available. Formally, for $S\subseteq T$ and $x\in S$, 

$$
x\in C_h(T)\ \Longrightarrow\ x\in C_h(S),
$$

under the appropriate choice-function consistency assumptions. Intuitively, a hospital does not hire a doctor **only because another specific doctor is also available**. This is the key exclusion of complementarity. For example, if a small clinic will employ surgeon A only if anesthetist B is also employed, these two contracts are complements and substitute-based proofs may fail.

The **law of aggregate demand** is another property: when the offered contract set expands, the number chosen does not fall, under its specified domain and choice consistency conditions. It controls some strategic and comparative-static conclusions; being substitutes alone should not be cited as sufficient for *every* incentive theorem.

## 4. Worked example A: contracts with salaries and a rejection chain

Two doctors, Ada and Ben, can sign one of four contracts. Let $x_A=(\mathrm{Ada},X,50)$, $x_B=(\mathrm{Ben},X,60)$, $y_A=(\mathrm{Ada},Y,55)$ and $y_B=(\mathrm{Ben},Y,50)$; salaries are illustrative units. Each hospital has capacity one. Ada ranks $x_A\succ y_A\succ$ unmatched, while Ben ranks $x_B\succ y_B\succ$ unmatched. Hospital X, comparing the available *contracts*, prefers $x_B$ to $x_A$; hospital Y prefers $y_A$ to $y_B$. Every contract is acceptable relative to remaining empty.

Under doctor-proposing cumulative offers: both apply to X first. X holds $x_B$, rejects $x_A$. Ada then offers $y_A$, and Y holds it. The outcome is

$$
A=\{x_B,y_A\}.
$$

This is individually rational. Ada would prefer $x_A$ to $y_A$, but X prefers its current contract with Ben to $x_A$, so that deviation does not block. Ben has his first choice and will not seek Y. The matching is stable in this simple capacity-one example. The salary numbers matter for identifying the **contracts**, but hospital rankings were specified directly; do not infer their ranking from pay alone without hospital productivity and costs.

Suppose X instead prefers Ada at salary 50 over Ben at 60. Then the algorithm would keep Ada at X and send Ben to Y; the final assignment changes even though doctors' preferences do not. That is a comparative-statics illustration, not a causal prediction about observed hospital wages.

## 5. Worked example B: complementary staffing defeats substitutes

A hospital obtains value $2$ from employing doctor A alone or doctor B alone, and $12$ from employing both together. Each contract costs $4$. Thus net hospital values are $-2$ for either single contract, and $12-8=4$ for the pair. Its rational choice function rejects both contracts when offered separately but accepts both when offered together:

$$
C(\{x_A\})=C(\{x_B\})=\varnothing,
\qquad C(\{x_A,x_B\})=\{x_A,x_B\}.
$$

This **violates substitutes**: $x_A$ is chosen from the larger set but not from the subset containing only itself. It reflects a genuine complementarity—perhaps a hospital needs a complete on-call team. A procedure that rejects an individual applicant irrevocably before the complementary applicant becomes available can miss an otherwise jointly desirable set. This numerical example does not prove stable allocations never exist with complements; it shows the hypothesis of the standard theorem fails, so one may not apply that theorem automatically.

## 6. Beyond capacity-one hospitals

With hospital quotas and responsive preferences—ranking individual doctors and selecting the top $k$ acceptable doctors—standard deferred-acceptance intuition often extends. General contract terms create more possibilities: two contracts with the same doctor can have different salaries; contracts from the same hospital may interact through budgets; a doctor cannot hold two simultaneously; a hospital may prefer to leave a post vacant rather than hire at an expensive wage. In a market with salary negotiation, money is endogenous and can induce strategic entry or price changes.

Medical matching with couples is particularly important because a couple's joint rankings over pairs of jobs create complementarities. Some matching-with-contracts results may no longer carry over, and existence of stable matches can fail in certain couples markets. Practical systems use additional algorithms, priorities, tie-breaking and sometimes approximate objectives. The mere fact that a system runs a matching algorithm is not evidence of stable, fair or optimal outcomes under the appropriate model.

## 7. Policy evaluation and empirical identification

To evaluate a residency-matching reform, collect doctors' submitted rankings, program preferences, acceptable salary/position contracts, capacity constraints, match outcomes, unmatched rates and subsequent retention. The submitted rankings may not equal true preferences if applicants fear manipulation or prioritize signals from programs. Institutions may prefer a stable allocation because it reduces incentives for private recontracting, but a stable allocation can still have inequitable distributional outcomes, unfilled posts or high search costs. Comparing outcomes across years must control for changes in applicants, program capacity and the job market.

A full welfare measure would incorporate both sides' utilities, contract enforcement and outside options. Stability is a **no-blocking** condition; it is not a statement that total surplus is maximal, that allocations are unique, or that the labor market is competitive in the price-theory sense.

## 8. Exercises with solutions

**Exercise 1.** In worked example A, X switches its preference to $x_A\succ x_B$. What doctor-proposing outcome results? **Solution:** Ada and Ben initially offer X; X holds Ada and rejects Ben. Ben offers Y, which accepts $y_B$. The allocation is $\{x_A,y_B\}$. Neither doctor can switch to a preferred hospital that would accept a blocking contract.

**Exercise 2.** In example B, suppose employing both generates value 7 instead of 12. What changes? **Solution:** the pair's net value becomes $7-8=-1$, and each single contract still generates $-2$. Hospital rejects all offers. No complement-induced hiring occurs, although the production technology remains complementary relative to individual jobs.

**Exercise 3.** Does stable matching imply a hospital cannot gain from hiding one available contract? **Solution:** no general implication follows. Stability is a property of allocation relative to stated choice rules; incentive compatibility of a particular algorithm is a separate theorem requiring additional assumptions.

## 9. Sources and caveats

- [Hatfield and Milgrom (2005), *Matching with Contracts*](https://doi.org/10.1257/0002828054825466): original AER paper; publisher abstract and metadata checked.
- [Hatfield and Kojima (2010), *Substitutes and Stability for Matching with Contracts*](https://doi.org/10.1016/j.jet.2010.01.007): different substitutes refinements and limits; publisher abstract reviewed.
- [Gale and Shapley (1962)](https://doi.org/10.2307/2312726): stable marriage and college-admissions origins, a special case rather than full contracts.

The numerical contract tables are invented. Formal stable-set definitions vary slightly by domain, and the full theorem proof, real matching-system replication, and source comparison require expert review.
