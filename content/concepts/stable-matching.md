---
slug: stable-matching
title: "Stable matching"
status: deep-revision-unreviewed
related_prize_years: [2012]
last_revised: 2026-11-08
---

# Stable matching: blocking pairs, deferred acceptance and the limits of stability

## 1. The matching problem

In some markets, the choice of *partner* matters and monetary prices alone do not determine allocation. Students rank schools, residency applicants rank programs, and potential transplant partners must satisfy compatibility constraints. A matching is a collection of permissible pairs (or assignments with capacities). **Stability** is a specific absence-of-profitable-deviation property: there should be no unmatched pair whose members would both prefer to be matched to one another rather than accept their present assignments. Stability does not mean that all agents are happy, that every desirable match is feasible, or that the assignment maximizes summed welfare.

For a one-to-one two-sided market with disjoint sets $M$ and $W$, each agent has a strict ranking over the opposite side and remaining unmatched. A matching $\mu$ assigns at most one partner to each agent, satisfies reciprocity, and may leave some unmatched. A matching is **individually rational** if nobody is assigned a partner below being unmatched. A pair $(m,w)$ blocks $\mu$ if both strictly prefer one another to their current assignments:

$$
w\succ_m\mu(m)\quad\text{and}\quad m\succ_w\mu(w).
$$

A stable matching is individually rational and has **no blocking pair**. This condition is relative to submitted or true preference profiles as explicitly specified. A blocking pair is not the same as a coalition involving many actors, and the notion of stability changes in markets with contracts, couples or transferable utility.

## 2. Deferred acceptance: algorithm and stopping rule

In the applicant-proposing Gale–Shapley **deferred acceptance (DA)** algorithm, every unassigned applicant with untried acceptable programs proposes to their most preferred program not yet rejecting them. Each program tentatively holds its favorite applicant up to its capacity and rejects the rest. Rejected applicants propose again in subsequent rounds. Programs may replace tentative occupants when better applicants propose. Once no rejected applicant has an untried acceptable option, tentative assignments become final.

For the one-to-one finite case, each applicant can propose to each program at most once, so the number of proposals is at most $|M||W|$. Termination follows directly. Program holdings weakly improve according to each program's rankings: it never replaces a held applicant with a less-preferred one. An applicant's proposals move monotonically **down** its own list. These two monotonicity facts supply the core stability argument.

**Proof sketch of stability.** Suppose the final assignment has a blocking pair $(m,w)$. Because $m$ prefers $w$ to its assignment, $m$ must have proposed to $w$ before proposing to its final, less-preferred match (or before exhausting its list). If $m$ is not matched to $w$, then $w$ rejected $m$ at some stage—immediately or after tentatively accepting. From then onward, $w$ retains a partner it prefers to $m$, since tentative matches only improve for $w$. Thus $w$ cannot strictly prefer $m$ to its final partner. Contradiction. The proof assumes strict, correctly reported rankings and the ordinary DA rejection procedure.

**Proposer optimality** is a stronger theorem: among all stable matchings for the given strict preference profile, every proposer gets its most preferred stable partner. The accepting side receives its least preferred partner among stable partners in the one-to-one complete-list setting. This is an ordering over **stable** outcomes, not over every conceivable assignment; a proposer might prefer an unstable matching. With capacities, analogous results need the relevant responsiveness or substitutes assumptions. No generic proposition says that truthful reporting is dominant for **both** sides of DA. Applicant-proposing DA is strategy-proof for applicants in standard one-to-one settings, not for all participants.

The foundational paper is Gale and Shapley (1962). The [2012 Nobel chapter](../chapters/2012.md) connects algorithmic existence to Roth's work on actual matching institutions.

## 3. Solved example A: two stable outcomes and proposer advantage

Two applicants $a,b$ rank programs $x,y$ as follows:

| Agent | First choice | Second choice |
|---|---|---|
| Applicant $a$ | $x$ | $y$ |
| Applicant $b$ | $y$ | $x$ |
| Program $x$ | $b$ | $a$ |
| Program $y$ | $a$ | $b$ |

Under applicant-proposing DA, $a$ applies to $x$ and $b$ applies to $y$. Neither program has a competing offer, so the matching is $\mu_A=\{(a,x),(b,y)\}$. Each applicant gets its first choice. It is stable because neither applicant wants to leave.

Under **program-proposing** DA, $x$ proposes to $b$ and $y$ to $a$, giving $\mu_P=\{(a,y),(b,x)\}$. Is it stable? Applicant $a$ prefers $x$ but $x$ currently has $b$, whom it ranks above $a$. Applicant $b$ prefers $y$ but $y$ prefers its current $a$. Neither pair blocks. These are two distinct stable matchings, with opposing sides preferring different ones. **Stability alone does not select a unique matching.** Nor does the claim of proposer optimality imply that applicants automatically receive their first choice in larger markets; that happens in this deliberately simple case.

## 4. Solved example B: rejection chains and a blocking-pair check

Let applicants $a,b,c$ and programs $X,Y,Z$ have strict preferences:

- Applicants: $a:X\succ Y\succ Z$; $b:X\succ Z\succ Y$; $c:Y\succ X\succ Z$.
- Programs: $X:b\succ a\succ c$; $Y:a\succ c\succ b$; $Z:c\succ b\succ a$.

Round 1: $a$ and $b$ propose to $X$; $X$ holds $b$ and rejects $a$. Simultaneously, $c$ proposes to $Y$, which holds $c$. Round 2: $a$ proposes to $Y$; $Y$ prefers $a$ to $c$, holds $a$ and rejects $c$. Round 3: $c$ proposes to $X$, but $X$ holds $b$ whom it prefers to $c$, so $c$ is rejected. Round 4: $c$ proposes to $Z$ and is held. Final matching: **$(a,Y)$, $(b,X)$, $(c,Z)$**.

Check nonmatched pairs. Applicant $a$ prefers $X$ to $Y$, but $X$ prefers current $b$ to $a$. Applicant $b$ has top-choice $X$. Applicant $c$ prefers $Y$ and $X$ to $Z$, but $Y$ prefers $a$ and $X$ prefers $b$ to $c$. No pair blocks. It is stable, although $c$ ends with its third choice. This is a **synthetic** example for teaching the algorithm.

## 5. Why 'stable' does not mean 'fair' or 'efficient'

Stable matchings can privilege a proposing side and can be sensitive to priority rules and submitted preferences. In a school assignment system, program rankings may represent administratively defined priorities rather than utility; stability relative to these priorities is not a distributive-justice theorem. Stability typically uses **ordinal rankings** and does not by itself identify willingness to pay or cardinal welfare. One cannot add rank positions and claim to calculate social surplus without an additional justified welfare model.

A centrally designed process can reduce incentives for early contracting or reneging, but it may also encode inequalities in eligibility, geographic access or interviewing. Efficiency, representation, equity and assignment stability are distinct objectives. Markets with couples and complementary positions can lack a stable matching under classical definitions. Kidney exchange adds directed donor-recipient compatibility, feasible cycle lengths, surgery logistics and patient health: that is not an ordinary two-sided marriage market.

The existence proof relies on preferences responsive enough for the algorithm's rejection logic. In many-to-one settings with nonresponsive preferences over *sets* of students, a program may prefer two applicants as a package even though it ranks each individually below another. Ordinary DA and its proof may no longer apply, and stable outcomes may not exist. Ties introduce their own choices of weak, strong and super-stability; breaking ties silently can affect allocation.

## 6. Data, institutional design and causal inference

Matching-market researchers evaluate market design using applicants' rank-order lists, program capacities, unfilled positions, timing of offers and changes in participation. Such data are not complete welfare measures: rankings may be strategically submitted and do not reveal cardinal values. Before-and-after studies of reforms risk confounding changes in cohort composition, rules and demand. Mechanism simulations permit **counterfactual assignments under assumed preferences**, not automatically counterfactual outcomes under endogenous application or interview behavior.

Roth and Peranson (1999) studied the American residency clearinghouse and emphasized practical market complexities such as couples; their published record reports computational and engineering analysis, not a theorem that every real-world exception preserves textbook guarantees. Before implementing a school or residency algorithm, a designer should test feasibility, edge cases, preference elicitation, tie-breaking, robustness to small priority changes and distributional outcomes.

## 7. Exercises with full solutions

**Exercise 1.** In example B, suppose $X$ changes its order to $a\succ b\succ c$. Run applicant-proposing DA. **Solution:** in round 1, $X$ holds $a$ and rejects $b$, while $Y$ holds $c$. Rejected $b$ proposes to $Z$, which accepts. The process ends with $(a,X),(b,Z),(c,Y)$. Each applicant's potential more-preferred match is either obtained or would reject them; no blocking pair exists.

**Exercise 2.** Is the matching $(a,X),(b,Y)$ stable in example A? **Solution:** yes: $a$ is at its first choice, and $b$ is at its first choice, so neither applicant wants to block. But the other stable matching also exists, so no uniqueness follows.

**Exercise 3.** Why does a proof based only on applicants applying once to a program fail if programs can later recall rejected applicants? **Solution:** final program assignments would no longer be guaranteed to weakly improve after a rejection. The central contradiction in the no-blocking-pair proof uses irreversible rejection; without it the proof needs replacement.

## Original-paper map, caveats and further reading

| Claim | Source | Verification status |
|---|---|---|
| DA construction and stable-assignment existence | [Gale and Shapley (1962), *American Mathematical Monthly* 69:9–15](https://doi.org/10.1080/00029890.1962.11989827) | Publisher record checked; proof reproduced here in teaching form |
| Residency market-design complexity | [Roth and Peranson (1999), *AER* 89:748–780](https://doi.org/10.1257/aer.89.4.748) | Publisher abstract checked; empirical details not independently replicated |
| Award context | [Nobel Prize 2012](https://www.nobelprize.org/prizes/economic-sciences/2012/summary/) | Institutional source |
| Two hand-run algorithms | Original teaching cases | Combinatorial outputs independently testable |

**Status:** substantial unreviewed concept revision (8 November 2026). Related: [matching markets](matching-markets.md) · [deferred acceptance](deferred-acceptance.md) · [strategy-proof matching](strategy-proof-matching.md) · [matching with contracts](matching-with-contracts.md) · [kidney exchange](kidney-exchange.md).
