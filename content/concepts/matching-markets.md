---
slug: matching-markets
title: "Matching markets: bilateral consent, stability and allocation"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2012]
---

# Matching markets: bilateral consent, stability and allocation

## 1. What makes matching a market-design problem?

A **matching market** is a setting in which the identity of one's counterpart matters and agreement may require approval from both sides. Residents care *which* hospital trains them, schools have lawful priority lists over applicants, and patients are not indifferent to transplant compatibility. A single uniform price need not allocate places efficiently or legally; some markets explicitly prohibit payments. Matching theory asks whether allocations exist that satisfy feasibility, individual willingness, and appropriate stability or incentive requirements.

The phrase covers distinct economic environments. Marriage matching, many-to-one school assignment, employment contracts, one-sided housing exchange and kidney exchange do **not** share exactly the same feasibility and incentive theorems. Shapley and Scarf's housing framework uses property endowments and trading cycles; Gale–Shapley uses two-sided preferences; kidney exchanges have compatibility graph and chain constraints. Grouping them for intuition is useful, but importing a theorem from one market into another without its assumptions is not valid.

## 2. Model: many-to-one matching with quotas

Let $D=\{1,\ldots,n\}$ be applicants and $H=\{1,\ldots,m\}$ institutions. Each institution $h$ has capacity $q_h$ and a priority ordering or a choice function. Let $x_{ih}$ be one when applicant $i$ is assigned to $h$. Feasibility imposes

$$
\sum_{h\in H}x_{ih}\leq 1,\qquad
\sum_{i\in D}x_{ih}\leq q_h,\qquad x_{ih}\in\{0,1\}.
$$

The inequalities are only the starting point. Some pairs are unacceptable, some posts require a specialty, and some contracts specify salary or hours. A matching is individually rational if assigned pairs are acceptable. Under responsive institutional priorities, a blocking pair $(i,h)$ exists when $i$ prefers $h$ to the current assignment and $h$ has an open acceptable seat or would rather employ $i$ than its lowest-ranked incumbent. A stable outcome has no such blocking pair.

A maximum-weight matching instead solves $\max\sum_{i,h}v_{ih}x_{ih}$, given numerical weights $v_{ih}$. A high-weight allocation may violate the above blocking criterion because the institutional priorities and applicants' outside options are not captured in the weights. The purpose of the design determines which solution concept is warranted.

## 3. Example A: stable allocation versus maximum student value

Two students Ada and Ben apply to programs X and Y, each with one post. Ada prefers X then Y; Ben prefers Y then X. Programs rank X: Ben above Ada; Y: Ada above Ben. Student-proposing deferred acceptance assigns Ada–X and Ben–Y; both obtain their first choice. But X prefers Ben and Y prefers Ada. The reverse matching (Ada–Y, Ben–X) is also stable: when Ada considers X, X has Ben whom it prefers; when Ben considers Y, Y has Ada whom it prefers.

If each student values their first choice at 10 and second at 0, the two allocations produce student scores 20 and 0 respectively. The example shows that *stability does not pick a unique cardinal-welfare maximum*. It also illustrates conflict between proposing-side welfare and receiving-side preferences. The students' numbers are illustrative utilities rather than dollars, and the institutions' ranking values have not been measured.

## 4. Example B: why a purely numerical assignment may block

Suppose X has capacity one and ranks Ben above Ada, while Y ranks Ada above Ben. A planner assigns Ada to X and Ben to Y to maximize an invented logistics score of 30 rather than 20 in the reverse assignment. If Ada prefers Y to X, and Y prefers Ada to Ben, then $(A,Y)$ blocks regardless of the logistics score. In a decentralized setting where these participants can renegotiate, the numerical planner's result is potentially unstable. Conversely, in a legally compulsory allocation, the blocking definition may not describe observed departures; institutions can restrict or prevent renegotiation. Economic stability should be tied to actual outside options and institutional authority.

## 5. Strategic participation and the revelation problem

An application system asks students to report ranked lists, but a submitted rank is not automatically an honest preference. A student may truncate a list fearing strategic penalties, or a hospital may manipulate capacity. A mechanism is **strategy-proof for students** if no student can gain by misreporting their preferences, holding other reports fixed, under the specified domain. Student-proposing DA has that property under conventional responsive priorities; immediate acceptance generally does not. The guarantee does not transfer to every receiving institution, couples, ties, or contracts. Distinguish this property from **Pareto efficiency**, **core stability**, and **priority fairness**.

For housing markets with initial owners, **top-trading cycles** can be strategy-proof and Pareto efficient under their own assumptions; importing it into schools requires careful interpretation of who owns the initial seats. For kidney exchange, donor–recipient compatibility, surgery timing, cycles, chains, and individual patient constraints change the combinatorial problem. Stability may not even be the sole or dominant ethical criterion.

## 6. Connections with auctions and contracts

Many-to-one matching with contracts can be represented using hospital choice functions $C_h(S)$ over offered contract sets $S$. **Substitutability** rules out situations where accepting one doctor becomes more desirable *only because another doctor is available*. Such restrictions are important in the existence theory. If salary or insurance terms are flexible, the object being matched is a *contract*, not simply a worker–firm pair. Package auctions likewise involve complementarity among goods, but they allocate objects with payments and often optimize bidders' reported valuations. The mathematical parallels do not erase their substantive differences.

## 7. Empirical research design and policy consequences

An empirical study should describe the selection of participants, eligibility, stated preferences, capacities, priorities, outside options and outcomes after matching. Common outcomes include unmatched rates, geography, stability violations, retention, completion, and post-match mobility. When a central matching system changes, composition and strategic reporting may change at the same time. A before–after rise in the first-choice match rate might reflect a changed applicant pool, not a causal improvement.

A credible design might exploit staged implementation across regions, a randomized priority lottery, or a detailed structural model validated on historical choices. Those strategies identify different parameters and rely on different assumptions. Priorities and assignment rules encode public values; an economist should not equate their formal consistency with public legitimacy. Distributional reports should break out vulnerable applicants, program capacities, and constraints, rather than aggregate only successful matches.

## 8. Exercises, solutions and boundary checks

**Exercise 1.** Four applicants and two programs with capacities two and one: what is the maximum number matched? **Solution:** at most $\min(4,2+1)=3$, before acceptability constraints.

**Exercise 2.** Program X has one seat occupied by Ben; Ada is unmatched, prefers X and outranks Ben in X's priority. Is the outcome stable? **Solution:** no, $(A,X)$ blocks, provided Ada and X find one another acceptable.

**Exercise 3.** In Example A, show that the school-proposing outcome is stable. **Solution:** Ada–Y, Ben–X is individually rational. Ada wants X but X prefers Ben; Ben wants Y but Y prefers Ada. Hence no blocking pair exists. This is not necessarily an efficient assignment in student-score units.

**Exercise 4.** A couple insists both members obtain posts in the same city. Why can't we simply apply the single-applicant proof? **Solution:** the couple's preferences are over pairs of contracts, and one program's rejection may alter the desirability of the other program's offer. Responsive substitutable individual choices no longer represent all feasible decisions.

## 9. Research lineage and neighboring concepts

- [Gale and Shapley (1962)](https://doi.org/10.1080/00029890.1962.11989827): constructive stability for the two-sided benchmark.
- [Roth (1984)](https://doi.org/10.1086/261272): evolution and game-theoretic analysis of the medical placement market.
- [Abdulkadiroğlu and Sönmez (2003)](https://doi.org/10.1257/000282803322157061): school choice as mechanism design.
- [Hatfield and Milgrom (2005)](https://doi.org/10.1257/0002828054825466): matching with contracts; publisher record checked.

Read [deferred acceptance](deferred-acceptance.md), [stable matching](stable-matching.md), [matching with contracts](matching-with-contracts.md), [justified envy](justified-envy.md), [top-trading cycles](top-trading-cycles.md), [kidney exchange](kidney-exchange.md), and the [2012 Nobel chapter](../chapters/2012.md). The weights and assignments above are teaching constructions; they make no empirical estimate. Model-to-institution fit and theorem assumptions need specialist review before policy use. **Status: substantial unreviewed revision.**
