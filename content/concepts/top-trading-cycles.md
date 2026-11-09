---
slug: top-trading-cycles
title: "Top-trading cycles: endowments, the core and exchange"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2012]
---

# Top-trading cycles: endowments, the core and exchange

## Definition and the housing-market setting

**Top-trading cycles (TTC)** is an allocation algorithm for a market of initially owned indivisible objects. Each participant begins with one object, such as a house, and has a preference ordering over the available objects. At each stage, each remaining participant points to the owner of their favorite remaining object. A finite directed graph in which every remaining participant has one outgoing arrow must contain a cycle. Each cycle trades its participants' endowed objects according to those arrows; its participants and objects are removed, and the process repeats. Shapley and Scarf's 1974 housing-market analysis is the primary reference. Related material appears in the [2012 chapter](../chapters/2012.md), [matching markets](matching-markets.md) and [kidney exchange](kidney-exchange.md).

This is an **exchange** setting with initial ownership rights. It differs from Gale–Shapley deferred acceptance, which uses priorities or preferences on both sides in a two-sided matching market. A TTC core statement should not be transferred automatically to organ exchanges, school assignment with priorities or markets with transferable money.

## Formal algorithm and termination

Let $N$ be a finite set of $n$ agents, agent $i$ initially owning indivisible object $h_i$. Each agent has strict preferences $\succ_i$ over objects, and receiving an object is the entire payoff-relevant allocation. At stage $t$, let $N_t$ be the unassigned agents and $H_t$ their as-yet-unassigned houses. Each $i\in N_t$ points to the current owner of its favorite object in $H_t$. As every vertex has one outgoing edge, at least one directed cycle exists. For every cycle, give each pointing agent the favorite object it points to; then remove cycle agents and their assigned objects. Continue until $N_t$ is empty.

$$
N_{t+1}=N_t\setminus\bigcup_{c\in\mathcal C_t}c,\qquad
H_{t+1}=H_t\setminus\{h_i:i\in\bigcup_{c\in\mathcal C_t}c\}.
$$

For a cycle $i_1\to\cdots\to i_k\to i_1$, the assigned houses obey

$$
h(i_j)=h_{i_{j+1}}\quad(j<k),\qquad h(i_k)=h_{i_1}.
$$

At least one agent leaves per round, so the process terminates in no more than $n$ rounds. Because agents within a cycle receive their favorite available object, and removal respects ownership constraints, the mechanism has strong stability properties in the classical housing model. Under strict preferences, the TTC allocation lies in the core: no coalition can reassign only its *initially owned* houses so that every coalition member is weakly better off and some member is strictly better off relative to the outcome.

## Solved example 1: a three-person exchange

Suppose A owns $a$, B owns $b$, and C owns $c$. A's ranking is $b\succ a\succ c$; B's is $c\succ b\succ a$; C's is $a\succ c\succ b$. The arrows are $A\to B$, $B\to C$ and $C\to A$. They form a three-cycle. TTC assigns $b$ to A, $c$ to B and $a$ to C. Each receives their first choice, so no group can make everyone better by rearranging the same three objects. The aggregate allocation is feasible: each house is given exactly once, without monetary transfers.

## Solved example 2: a self-cycle and a later trade

Let A own $a$, B own $b$, C own $c$. A ranks $a\succ b\succ c$, B ranks $c\succ b\succ a$, and C ranks $b\succ c\succ a$. Initially A points to itself because A's top choice is $a$. B points to C and C points to B, making the two-cycle $(B,C)$. TTC simultaneously executes the self-cycle $(A)$ and the swap $(B,C)$, yielding A $a$, B $c$, C $b$. Every object is assigned once. If B and C instead initially pointed to A while A pointed to itself, the first round would remove only A. In the next round B and C would then point to their favorite *remaining* objects, so the algorithm must recompute arrows rather than preserve those pointing to a removed owner.

## Core intuition and a proof outline

The core is defined relative to initial ownership. Suppose a coalition could block a TTC outcome. Consider the earliest TTC round in which a member of that coalition was assigned. That member received its favorite object among those still remaining at that round. To make that person strictly better, the coalition would need some object removed in an earlier round; but any coalition member owning such an earlier-removed object is an earlier assigned member, contrary to the choice of the earliest member. Under strict preferences and the blocking definition, the proposed improvement cannot be completed. This is a pedagogical proof outline, not a comprehensive replacement for the original housing-market theorem and its formal domain qualifications.

## Counterexample to a common analogy

In a standard housing market, owner A has the right to exchange object $a$. A willing kidney donor is not an object owned by another patient, medical compatibility is asymmetric, and actual transplantation imposes consent and surgical constraints. Thus a three-cycle among donors cannot be deemed feasible merely because agents' preference arrows form a cycle. Likewise school-choice priority systems need not begin with transferable ownership of a seat, so core and incentive properties must be analyzed under their own legal and institutional rules.

If agents have indifferences, multiple top objects can exist and the basic algorithm needs tie-breaking conventions. If objects have externalities—someone cares about who receives another house—the preference domain changes. If monetary transfers or borrowing are allowed, the allocation and core change. These are not minor implementation details; they alter the theorem's assumptions.

## Practical relevance and limitations

TTC highlights a design principle: respecting existing endowment rights can facilitate voluntary reallocations, even without prices. Applications to reassignment and exchange programs require clarity about initial rights, the information agents report, possible manipulation and side payments. In the classical strict-preference housing model, truth-telling has strong strategic properties; one should verify exact domains before using the word *strategyproof* for richer real mechanisms. A planner optimizing aggregate cardinal utility may choose a different allocation if values are transferable, but such an objective is not part of the purely ordinal housing model.

Empirical evaluation should record participants' actual rankings, whether ranking reports are strategic, how defaults were assigned, and who is excluded from the endowed population. A favorable assignment rate does not prove group stability if the relevant coalition rights differ from those assumed in the model. Core stability is also not a statement of distributive justice when initial endowments are unequal.

## Source-to-claim map

- [Shapley and Scarf (1974), *On Cores and Indivisibility*](https://doi.org/10.1016/0304-4068(74)90033-0): housing-market core and indivisible endowments.
- [Roth, Sönmez and Ünver (2004), *Kidney Exchange*](https://doi.org/10.1162/0033553041382157): related but medically constrained market-design application.
- [2012 Nobel background](https://www.nobelprize.org/prizes/economic-sciences/2012/press-release/): official attribution context; not a substitute for original proofs.

## Exercises and solutions

**Exercise 1.** In example 1, which object does C receive? **Solution:** $a$, because C points to A and A initially owns $a$.

**Exercise 2.** Why must a TTC algorithm terminate in a finite economy? **Solution:** Every finite directed graph with one outgoing arrow per vertex has a cycle, and at least one participant is removed in each round.

**Exercise 3.** Can an arbitrary coalition block using objects it does not initially own? **Solution:** No, not under the standard housing core definition; it can reassign only its endowed objects, and that restriction is pivotal.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Preferences and allocations are invented, and the classic theorem's proof is only outlined at an accessible level.
