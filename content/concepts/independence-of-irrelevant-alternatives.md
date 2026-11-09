---
slug: independence-of-irrelevant-alternatives
title: "Independence of irrelevant alternatives: Arrow's pairwise consistency axiom"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1972, 1994, 2007]
---

# Independence of irrelevant alternatives: Arrow's pairwise consistency axiom

**Definition.** **Independence of irrelevant alternatives (IIA)** in Arrow's social-choice framework states that society's ordering of two alternatives must depend only on how each individual ranks those **same two alternatives**, not on how the individuals rank other options. This is a condition on a preference-aggregation rule across possible preference profiles. It is different from the Luce/conditional-logit statistical “IIA” restriction on substitution odds and from the informal slogan that adding a candidate should never change an election winner. See [social choice](social-choice.md), [median-voter theorem](median-voter-theorem.md) and [2007](../chapters/2007.md).

## 1. Formal pairwise formulation

Let $F$ map every profile $R=(R_1,\ldots,R_n)$ of individual complete rankings over alternatives $X$ into a social ranking $F(R)$. Choose two alternatives $A,B\in X$, and consider two profiles $R$ and $R'$. Arrow-style IIA requires that if each person's comparison between $A$ and $B$ is identical across the profiles, the *social* comparison between $A$ and $B$ must also be identical:

$$
\left[\forall i:\ R_i|_{\{A,B\}}=R'_i|_{\{A,B\}}\right]
\ \Longrightarrow\ F(R)|_{\{A,B\}}=F(R')|_{\{A,B\}}.
$$

This says nothing about other pairwise social comparisons, which can change when voters reposition another alternative. A stricter ranking-rule requirement of complete transitive outcomes makes the axiom influential: it seeks to construct a coherent collective ordering while disallowing information about third options from affecting a given pair.

## 2. A fully worked Borda violation

Use three alternatives $A,B,C$, and award 2, 1, 0 Borda points for first, second and third place. There are five voters. Profile P has three voters ranking $A>B>C$ and two ranking $B>C>A$. Under P, $A$ scores $3\times2+2\times0=6$, while $B$ scores $3\times1+2\times2=7$; society ranks $B$ above $A$ by score.

Now construct profile P' where the **same first three voters** rank $A>C>B$ and the same other two rank $B>A>C$. Every voter has kept the **same pairwise ranking of $A$ and $B$**: three still prefer $A$ to $B$ and two prefer $B$ to $A$. But in P', $A$ scores $3\times2+2\times1=8$, while $B$ scores $3\times0+2\times2=4$. Society now ranks $A$ above $B$. Only voters' placement of $C$ changed relative to the pair, and the Borda comparison flipped. This is a valid violation of Arrow IIA, not merely a difference in which option happens to win.

## 3. What pairwise majority does differently

A pairwise majority comparison between $A$ and $B$ counts only voters who prefer $A$ to $B$ versus the reverse. In both profiles above, three prefer $A$ and two prefer $B$, so pairwise majority ranks $A$ above $B$ in both, satisfying this instance of pairwise independence. In fact, the pairwise-majority relation respects Arrow's IIA condition as a binary comparison rule. The difficulty is that across three or more alternatives the majority relation can be **cyclic**, violating transitivity and failing to produce a coherent complete social ranking on some preference profiles.

Thus IIA is neither an absurd condition nor a universally achievable design objective without costs. Borda sacrifices pairwise independence to exploit richer ranking information, while unrestricted majority comparisons sacrifice global transitivity. [Arrow's theorem](social-choice.md) formalizes why a particular collection of attractive requirements cannot all be secured on the unrestricted ordinal domain.

## 4. Arrow's theorem is conditional, not nihilistic

In a standard statement, an aggregation rule with at least three alternatives cannot simultaneously have universal domain, a complete transitive social ranking, respect for unanimous preferences, IIA and non-dictatorship. Universal domain admits **every** logically coherent individual ranking. If society limits admissible preferences to a single-peaked domain on one dimension, majority voting acquires strong properties. If society instead uses cardinal utilities, deliberative weights or lotteries, the formal problem changes.

No escape is free: excluding some preference profiles may be empirically implausible; relaxing IIA may produce sensitivity to nominations; allowing incomplete social rankings may leave certain choices unresolved; and cardinal comparisons require strong measurement and normative assumptions. A sound institutional analysis reports which axioms are prioritized and why, rather than claiming to have solved a theorem by changing definitions silently.

## 5. Distinguishing ordinal aggregation from probabilistic choice

Econometrics and marketing also use “IIA” for a property of certain discrete-choice models. Under multinomial logit, the odds of choosing option $A$ rather than $B$ have a special structure under the assumed independent extreme-value disturbances, and may be unaffected by the attributes or existence of a third option in certain conditional comparisons. That statistical restriction is **not** Arrow's condition, though the words sound alike. Substitution among closely related alternatives (e.g. two similar bus routes) can make simple logit predictions unreasonable.

A graduate reader should identify which domain is under discussion: individual random utility and probabilistic market shares, or a collective social ordering constructed from ordinal voter rankings. The tests and implications differ. It is misleading to use failure of a multinomial-logit odds restriction as empirical evidence for Arrow's impossibility theorem, or vice versa.

## 6. Strategic nominations and agenda changes

Borda's IIA violation can make candidate entry relevant even when citizens' direct preferences among incumbents do not change. A politician may welcome a third alternative that reshuffles points in their favor or oppose a similar candidate that changes rank allocations. Pairwise majority avoids that particular sensitivity in each comparison but can create agenda dependence under cycles. A sequential amendment procedure may therefore select different final winners depending on which proposals face each other first.

Manipulation also depends on strategic voting rather than just nomination. Under unrestricted deterministic choice with three or more outcomes, [Gibbard (1973)](https://doi.org/10.2307/1914083) and [Satterthwaite (1975)](https://doi.org/10.1016/0022-0531(75)90050-2) establish major limitations on strategy-proof, non-dictatorial mechanisms under their domains. IIA and strategy-proofness are distinct properties; an IIA-violating rule is not necessarily manipulable in every particular election, and a particular sincere ballot does not establish strategy-proofness.

## 7. Limits and evaluation criteria

A social institution can reasonably value deliberation, representation, proportionality or minority protection more than pairwise independence. Elections may select a representative rather than determine a coherent ordering over every policy. Committees can use negotiation and side payments, though those tools raise different distributive and information questions. Arrow's axiom provides a precise way to detect dependence on unrelated preference information, not a universal performance index for governance.

In empirical work, voter preferences may be unknown and inferred from choices under campaign effects, media framing or limited information. Changing candidate sets can change what citizens actually prefer through new information; in that case comparing observed ballots before and after entry does not necessarily hold individual pairwise preferences fixed, as the IIA axiom requires. A valid test or illustration needs to distinguish preference changes from changes in the aggregation rule's output holding those preferences constant.

## 8. Exercises and solutions

**A. Compute Borda P.** Three $A>B>C$ and two $B>C>A$ voters: what are $A$ and $B$ scores? **Solution:** $A=6$ and $B=7$, so $B$ outranks $A$.

**B. Compute Borda P'.** Replace rankings by three $A>C>B$ and two $B>A>C$, keeping each person's $A$-versus-$B$ relation. **Solution:** $A=8$, $B=4$; the social pairwise ranking flips, violating IIA.

**C. Majority comparison.** In both profiles, which candidate wins the pairwise $A$ versus $B$ contest? **Solution:** $A$ wins 3–2 in both. Pairwise independence does not guarantee transitivity across all pairs.

## 9. Sources and scholarly boundary

[Arrow's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/arrow-lecture.pdf) discusses the motivation for independence and the impossibility theorem; the [Stanford Encyclopedia of Philosophy analysis](https://plato.stanford.edu/entries/arrows-theorem/) distinguishes formulations of the axiom. [Gibbard (1973)](https://doi.org/10.2307/1914083) and [Satterthwaite (1975)](https://doi.org/10.1016/0022-0531(75)90050-2) address related—but separate—strategy-proofness impossibility results. The five-voter Borda profiles are original synthetic demonstrations and are checked in the release script. This is a pedagogical overview, not a replacement for full formal axiomatic proofs or an empirical study of voting behavior.
