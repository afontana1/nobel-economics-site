---
slug: kidney-exchange
title: "Kidney exchange: matching design, ethics and operations"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2012]
---

# Kidney exchange: matching design, ethics and operations

## Scope and economic rationale

**Kidney exchange** coordinates living-donor and patient pairs in which a donor is willing to give but is not medically compatible with their intended recipient. Rather than treating the incompatibility of each pair as the end of donation, a program can identify exchanges in which one pair's donor matches another pair's patient. The classic two-pair swap is one possibility; longer cycles and donation chains create additional options. Alvin Roth, Tayfun Sönmez and M. Utku Ünver developed influential theoretical kidney-exchange mechanisms and connected them to market design. The [2012 Nobel chapter](../chapters/2012.md), [matching markets](matching-markets.md) and [kidney-exchange cycle packing](kidney-exchange-cycle-packing.md) provide connected reading.

This is a research explanation, **not medical advice**. Determining compatibility requires clinical assessment, and real exchanges depend on donor eligibility, crossmatching, informed consent, timing, legal restrictions and transplant-team judgment. A mathematical match is not authorization for a transplant, and maximizing operation count cannot override patient or donor safety.

## Directed compatibility graphs

Represent each incompatible pair $i$ by one vertex with an intended recipient and a willing donor. Draw edge $i\to j$ if donor $i$ may be able to donate to patient $j$ under the model's compatibility information. A directed cycle

$$
i_1\to i_2\to\cdots\to i_k\to i_1
$$

then indicates that every participating patient may receive a compatible kidney from some other pair's donor. A set of selected cycles must also be pairwise disjoint:

$$
\sum_{c:\,i\in c}x_c\le 1\quad\text{for each pair }i,\qquad x_c\in\{0,1\}.
$$

A cycle must use each pair only once. It typically requires coordinated surgery because donors may otherwise withdraw after their own intended recipient has received a kidney. Real programs limit cycle lengths and may require different forms of simultaneous operating-room coordination; the simplified graph abstracts from those logistical details.

A non-directed altruistic donor can initiate a *chain*: the donor gives to a patient whose paired donor then gives to another patient, and so on. Chains are not directed cycles because the initiating donor need not receive a kidney. They may be operated sequentially under additional protections and assumptions, raising the possibility of interruptions and reneging. The distinction between a simultaneous cycle and an initiated chain is central to operational design.

## Solved example 1: a two-pair cycle

Suppose pair A's donor is incompatible with A's patient but is compatible with B's patient, while B's donor is compatible with A's patient. The graph contains $A\to B$ and $B\to A$, hence the cycle $(A,B)$ enables two potential transplants. If only $A\to B$ were medically permissible, the reverse link would be absent and the two-pair cycle would be infeasible. This is a feasibility statement, not a claim of guaranteed transplantation; preoperative crossmatching, surgical readiness and consent can still prevent realization.

## Solved example 2: why local choices can conflict

Assume three candidates cycles with potential transplant counts: $C_1=(A,B)$ worth 2, $C_2=(B,C,D)$ worth 3, and $C_3=(D,E)$ worth 2. Choosing $C_2$ prevents either $C_1$ or $C_3$ because they overlap in B and D. Choosing $C_1$ and $C_3$ simultaneously involves four distinct pairs and offers four potential transplants. A greedy algorithm that selects the single largest cycle, of size 3, would do worse than the two-cycle packing worth 4. This is an optimization insight, not an empirical estimate about organ availability.

## Incentives versus physical compatibility

Design must consider strategic participation as well as the medical graph. A patient/donor pair may have several feasible partners with different expected outcomes, scheduling burdens or risk assessments. Some allocation mechanisms can be analyzed for incentive properties under specific preferences and participation rights, but a proof for a toy kidney-exchange model does not automatically yield strategyproofness under real medical preferences, uncertain crossmatches or sequential chain operations. Including patients with high sensitization, rare compatibility options or geographic barriers introduces additional fairness constraints.

The objective function matters. Maximizing transplant count may prioritize different cycles from maximizing predicted life-years, success probabilities or an equity-weighted measure. Those quantities require clinical evidence and ethical policy. Raw expected transplant counts are not equivalent to realized patient benefits, and distributional weights may be contested or legally constrained. The optimizer is an input to deliberation, not an autonomous substitute for informed clinical decision-making.

## Feasibility uncertainty and execution

An edge drawn from preliminary data can fail after laboratory testing. Long cycles may be fragile because failure of one edge disrupts the entire synchronized exchange. Programs therefore use crossmatch testing, backup options, scheduling coordination and sometimes robust optimization. Pair availability can change as patients' conditions change or as a transplant occurs outside the program. A static snapshot of a compatibility graph cannot represent all dynamic arrival, waiting and withdrawal processes.

Empirical evaluation should distinguish matches proposed, offers accepted, operations attempted, successful transplants and patient outcomes. Causal claims about the effect of exchange require consideration of selection into the pool, policy changes and alternative access to transplantation. A program can increase the number of compatible opportunities while still facing serious access inequities. Privacy and consent rules affect sharing of medical data across hospitals, and donor safeguards are separate from the allocation model.

## Difference from ordinary housing exchange

The [top-trading-cycles](top-trading-cycles.md) mechanism in a housing market begins with ownership of indivisible houses. Kidney exchange instead involves medically constrained edges, simultaneous feasibility and donors who are people rather than property. The classic housing-market core theorem cannot simply be imported as a guarantee of ethical or medically sound organ exchanges. Concepts from matching and graph optimization are useful precisely when adapted to the biological, legal and logistical environment.

## Source-to-claim map

- [Roth, Sönmez and Ünver (2004), *Kidney Exchange*](https://doi.org/10.1162/0033553041382157): early exchange market design, economic feasibility and incentives.
- [Roth, Sönmez and Ünver (2003), NBER Working Paper 10002](https://www.nber.org/papers/w10002): public institutional record and research summary.
- [Abraham, Blum and Sandholm (2007), *Clearing Algorithms for Barter Exchange Markets*](https://www.cs.cmu.edu/~avrim/Papers/ec150abraham.pdf): computational optimization relevant to kidney-exchange clearing; later than the 2004 model.

## Exercises and solutions

**Exercise 1.** If edges $A\to B$ and $B\to A$ exist, how many pairs can participate in their two-cycle? **Solution:** Two, subject to medical and operational feasibility.

**Exercise 2.** Compare selecting $(B,C,D)$ with selecting disjoint $(A,B)$ and $(D,E)$. **Solution:** The former offers 3 transplants and the latter offers 4, so 4 is larger under a count objective.

**Exercise 3.** Why does a long altruistic-donor chain not automatically obey the same simultaneity requirement as a closed cycle? **Solution:** The initiating donor need not receive a kidney, allowing a sequence rather than reciprocal synchronized exchange, though interruption risks and patient safeguards remain.

## Dynamic participation and reporting

Exchange pools change daily. New pairs enter, some withdraw, and clinical eligibility can change. A program that always executes the maximum currently feasible cycles may forgo a valuable option to wait for a future match, but waiting can also increase health risk and lead to lost opportunities. A dynamic matching model must specify arrival rates, deadlines, time-dependent patient benefit and how the program values future possibilities; a snapshot graph alone cannot answer whether waiting is justified. This should not be interpreted as a clinical recommendation for delay. Participants and clinicians, not a toy optimization, evaluate individual timing and medical risk.

Research involving real patients requires appropriate privacy protections and research oversight. Reporting patient-level details or identifying particular donor–recipient paths without authorization would violate the very trust required for voluntary participation.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** All graphs are invented. No clinical effectiveness, equity assessment or ethical approval is implied by mathematical feasibility.
