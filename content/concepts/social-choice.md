---
slug: social-choice
title: "Social choice: majority cycles, Arrow's theorem and institutional design"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1972, 1994, 2007, 2009]
---

# Social choice: majority cycles, Arrow's theorem and institutional design

**Definition.** **Social choice theory** studies how individual preferences are aggregated into collective decisions or rankings and what properties decision rules can achieve. Its central question is not whether voting is good or bad, but which guarantees can coexist when people disagree. Majority rule, rankings, constitutions, deliberation, agenda setting, side payments and strategic ballots have distinct mathematical properties. Start with [independence of irrelevant alternatives](independence-of-irrelevant-alternatives.md), [median-voter theorem](median-voter-theorem.md), [social welfare functions](social-welfare-function.md), and the [2007 mechanism-design chapter](../chapters/2007.md).

## 1. Individual preferences and social aggregation

Let there be voters $i=1,\ldots,n$ and at least three collective alternatives $X=\{A,B,C\}$. Each voter has a complete, transitive ranking $\succ_i$. A **social welfare function** in Arrow's ordinal sense maps the profile $(\succ_1,\ldots,\succ_n)$ into a collective ordering $\succsim^S$. A **social choice function** instead selects an outcome or set of outcomes from feasible alternatives. The difference matters: a voting procedure can choose a winner without constructing a complete, transitive social ranking among all alternatives.

Different rules use different information. Pairwise majority uses only the number preferring one alternative over another; Borda uses ranking positions; approval voting uses binary approvals; some mechanisms elicit cardinal values and allow monetary transfers. More information can help choose outcomes but creates verification, comparability or manipulation problems. No neutrality claim follows simply from describing a rule as an algorithm.

## 2. A Condorcet cycle from three coherent voters

Consider three voters with strict rankings:

- Voter 1: $A\succ B\succ C$.
- Voter 2: $B\succ C\succ A$.
- Voter 3: $C\succ A\succ B$.

In pairwise voting, $A$ defeats $B$ by voters 1 and 3; $B$ defeats $C$ by voters 1 and 2; and $C$ defeats $A$ by voters 2 and 3. Thus majority preference forms a cycle: $A\succ^S B\succ^S C\succ^S A$. Each individual ranking is perfectly transitive, but the majority relation is not. There is no Condorcet winner, meaning no option beats every other option in pairwise majority contests. In symbols the majority preference cycle is

$$
A\succ_M B,\qquad B\succ_M C,\qquad C\succ_M A.
$$

The cycle does **not** prove voters are irrational, and it does not mean every electorate exhibits cycles. It shows that transitivity of individual rankings alone does not ensure transitivity of majority decisions. A chair who controls which pair is voted on first can influence which alternative survives, creating a role for agenda rules, amendment procedures and committee authority. Political institutions partly determine how preference conflicts are resolved.

## 3. Arrow's impossibility result and its assumptions

Arrow considers ordinal rankings over at least three alternatives and imposes several requirements on a rule that produces a coherent social ordering. In a standard presentation, these include universal domain (all admissible individual rankings), Pareto respect (if everybody strictly prefers $A$ to $B$, society also does), independence of irrelevant alternatives (the social comparison of $A$ and $B$ depends only on people's comparisons of those two), and non-dictatorship. With collective ordering required to be complete and transitive, no rule satisfies all the conditions on the unrestricted domain.

The theorem is a logical result **conditional on its axioms**, not a proof that democracy is impossible. A rule can avoid the contradiction by limiting preference domains, using additional cardinal information, abandoning the independence condition, allowing incomplete collective comparisons, or otherwise changing the framework. Each escape has a cost and needs justification. See the separate [IIA article](independence-of-irrelevant-alternatives.md) for the formal pairwise condition and a worked Borda counterexample.

## 4. Ranked scores and apparent fairness

Borda scoring with three alternatives assigns 2 points to a first-ranked option, 1 to second, and 0 to third. Under the three-voter cycle above, each alternative scores exactly 3 points: $A$ receives $2+0+1$, $B$ receives $1+2+0$, and $C$ receives $0+1+2$. There is no unique winner even though the rule itself is well defined. More importantly, adding or repositioning an alternative can change the score comparison of two candidates while each voter preserves their direct preference between those candidates.

The scoring rule does use rankings beyond the chosen pair, deliberately trading the Arrow pairwise independence condition for a different aggregation principle. That does not automatically make it undesirable; it is a design choice. But legislators should understand the trade-off rather than claim that rank points constitute an objective measure of public welfare. Even a unique score winner may be strongly opposed by a sizable minority.

## 5. Median-voter special cases

The [median-voter theorem](median-voter-theorem.md) identifies a domain on which majority rule behaves more predictably. Suppose alternatives lie on one policy line and every voter has single-peaked preferences, meaning policies become less preferred as they move away from that person's ideal point. Under standard majority and participation assumptions, the median ideal point can defeat every other policy in a pairwise contest. If ideal points are $0,2,5,9,10$, the median is 5.

This result restricts the preference domain and therefore does not contradict Arrow's unrestricted-domain impossibility. Multiple dimensions, non-single-peaked preferences, voter abstention, uncertain information and party competition can destroy the simple conclusion. Real policies often bundle taxes, spending and institutional change, so a single one-dimensional axis may be an inadequate description.

## 6. Strategy and agenda manipulation

Voting rules convert reported preferences into outcomes; agents may have incentives to report something other than their true ranking. [Gibbard (1973)](https://doi.org/10.2307/1914083) and [Satterthwaite (1975)](https://doi.org/10.1016/0022-0531(75)90050-2) derive powerful limitations on dominant-strategy truthful voting in unrestricted deterministic environments with at least three outcomes. Such results must be stated with their assumptions and not converted into the false claim that every voter can always manipulate every election.

Agenda power is another distinct issue: sequential binary votes can be path dependent under majority cycles, even when voters cast sincere ballots. Strategic nominations, coalition formation, thresholds and quorum rules can affect outcomes. Complex ballot design may lower participation or favor informed groups. Evaluating a procedure therefore involves sincere and strategic behavior, legitimacy, minority rights, transparency, administrative cost and robustness to changes in candidate sets.

## 7. Social preferences versus social welfare

Arrow's aggregation maps *ordinal preference rankings* to a social ranking. A Bergson–Samuelson **normative social welfare function** instead evaluates distributions using explicit welfare comparisons, which may involve cardinal measures and social weights. The latter can rank some collective choices even when Arrow's ordinal requirements conflict, but only by bringing in normative and informational inputs outside Arrow's framework.

A government choosing between a clinic and a highway might compare estimated benefits, distribution, rights and financial constraints. That calculation is not equivalent to simply counting ballots or maximizing Borda scores. Neither method alone establishes a neutral social optimum. Researchers should be precise about the role of revealed preferences, monetary valuations, public deliberation and ethical weights in moving from individual well-being to a policy choice.

## 8. Worked questions

**A. Majority cycle.** For the three rankings in Section 2, which alternatives beat which? **Solution:** $A$ beats $B$, $B$ beats $C$, and $C$ beats $A$, all by 2–1 margins. No candidate is a pairwise winner against both rivals.

**B. Borda totals.** Give 2,1,0 points and compute the ranking from the same three votes. **Solution:** $A=B=C=3$; the rule yields a three-way tie unless a tie breaker is specified.

**C. Special domain.** Why does the median-voter theorem not disprove Arrow's theorem? **Solution:** it restricts preferences to a single-peaked domain and focuses on a majority winner, rather than requiring a transitive complete social ranking for every possible preference profile.

## 9. Foundational sources and limits

[Arrow's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/arrow-lecture.pdf) discusses the axioms and impossibility logic; [Duncan Black (1948)](https://doi.org/10.1086/256633) develops majority decision-making and the single-peaked domain; [Gibbard (1973)](https://doi.org/10.2307/1914083) treats manipulation. The Stanford Encyclopedia's [social choice](https://plato.stanford.edu/entries/social-choice/) overview is a useful secondary reference for formal variants. This article's three-person example is synthetic, not a historical election. It demonstrates a logical counterexample, not a statement about the frequency of real-world cycles; empirical voting behavior requires separate evidence and an explicit institutional setting.
