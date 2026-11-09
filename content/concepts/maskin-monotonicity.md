---
slug: maskin-monotonicity
title: "Maskin monotonicity: lower contours and Nash implementation"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2007, 1994]
---

# Maskin monotonicity: lower contours and Nash implementation

## Definition and why the direction matters

**Maskin monotonicity** is a restriction on a social choice rule: if an outcome was acceptable at an initial preference profile and nobody demotes that outcome relative to any alternative, it must remain acceptable after the preference change. It is not the usual monotonicity of a demand curve, tax schedule or resource allocation. The property is a necessary condition for full Nash implementation in the standard complete-information environment and, combined with no veto power when there are at least three agents, is part of a famous sufficient set of conditions. The original Nash-implementation characterization is associated with Eric Maskin. Read the [2007 chapter](../chapters/2007.md) and [implementation theory](implementation-theory.md).

Let $F(\theta)\subseteq A$ be the outcomes selected by the social choice correspondence at state $\theta$. For each player $i$ and outcome $a$, define the lower contour set

$$
L_i(a,\theta)=\{b\in A:u_i(a,\theta)\ge u_i(b,\theta)\}.
$$

The desired condition is

$$
\left[a\in F(\theta),\quad L_i(a,\theta)\subseteq L_i(a,\theta')\ \text{for all }i\right]\Rightarrow a\in F(\theta').
$$

The inclusion direction is essential: the set of alternatives that a person ranks *below* $a$ may grow, which means $a$ rises or stays in the relative order. It would be a conceptual error to reverse the inclusion. This condition allows people to rearrange their rankings of other alternatives, provided they do not newly place any formerly lower-ranked alternative above $a$.

## Derivation from best responses

Assume a mechanism $g:M_1\times\cdots\times M_n\rightarrow A$ fully Nash-implements $F$. Suppose $a\in F(\theta)$ and equilibrium message profile $m$ produces $g(m)=a$. For any player $i$ and unilateral deviation $m_i'$, Nash optimality says

$$
u_i(a,\theta)\ge u_i(g(m_i',m_{-i}),\theta),\qquad\text{so }g(m_i',m_{-i})\in L_i(a,\theta).
$$

If the lower contours only expand at $\theta'$, every unilateral deviation outcome remains in $L_i(a,\theta')$. Consequently $m$ remains a Nash equilibrium at $\theta'$, producing $a$ there. Since full implementation forbids equilibrium outcomes outside the newly selected set, $a\in F(\theta')$. This proves necessity within the stated model. The proof uses the existence of the original equilibrium supporting $a$, and assumes the message-to-outcome mapping is fixed across states. It is not a statement about causal effects of social preference campaigns.

## Worked example 1: a permitted preference change

Let $A=\{a,b,c\}$ and consider two people. Initially both rank $a\succ b\succ c$ and the rule selects $F(\theta)=\{a\}$. After a policy debate player 1 ranks $a\succ c\succ b$ and player 2 keeps the original order. For each player, $L_i(a,\theta)=A$ and $L_i(a,\theta')=A$: $a$ remains top-ranked. Any Maskin-monotonic rule must retain $a$ in the chosen set. The movement between $b$ and $c$ cannot, by itself, justify excluding $a$ from the implemented social rule. This example intentionally does not show that retaining $a$ is sufficient for implementing the whole rule.

## Worked example 2: a violation that precludes implementation

Again both people initially rank $a\succ b\succ c$, and $F(\theta)=\{a\}$. At the second profile they rank $a\succ c\succ b$, yet the rule instead picks only $c$. The lower contour of $a$ remains $A$ for both, so monotonicity requires $a\in F(\theta')$. Because $a$ was excluded, this rule fails the necessary condition. It cannot be fully Nash-implemented by a fixed mechanism in the conventional complete-information preference environment. This is a logically valid negative conclusion; it does not mean that no legislature could mandate $c$ using an external legal authority or state-contingent public signal outside the specified mechanism.

## What no veto power adds

A frequently used sufficient result takes a monotonic rule and adds **no veto power**, requiring, in the relevant general-domain formulation, that if at least all but one agent place an alternative at their very top, the rule includes it. With at least three agents, a canonical Nash mechanism can then implement the rule. This is a constructive existence result, not a uniqueness theorem about an arbitrary pre-existing institution. The chosen mechanism may permit large message spaces and off-equilibrium penalties that are not attractive in applied governance. Some preference domains make the condition vacuous or require modification; two-person implementation and restricted messages are separate problems.

A common misunderstanding is to say that monotonicity is sufficient by itself. It generally is not in unrestricted settings. Another is to conclude that every ethically defensible social choice rule must be Maskin monotonic. Ethical desirability is a separate evaluation. A nonmonotonic rule may be normatively appealing yet impossible to implement in the narrowly defined strategic environment; it may become implementable under additional information, transfers or a different equilibrium concept.

## Robustness and methodological concerns

Mechanisms built for complete information may fail when players hold private types, have unknown valuations, negotiate coalitions or participate repeatedly. The possibility of multiple equilibria is central: even an apparently truthful outcome may coexist with undesirable strategic profiles. In empirical studies it is difficult to infer a rule's implementation status from observed outcomes, since analysts typically see neither every counterfactual state nor the entire Nash equilibrium set. Simulation can enumerate equilibria for small games; larger models may require computational tools and explicit assumptions on beliefs and action spaces.

The lower-contour formulation is ordinal. It is invariant to strictly increasing transformations of utility and does not require cardinal comparison of different persons' welfare. However, applying it to externalities or budgets requires including all relevant outcomes and preferences. Omitting a transfer or a capacity constraint can create spurious monotonicity claims. Distributional fairness and political accountability are not settled by satisfying an implementation condition.

## Source-to-claim map

- [Maskin (1999), *Nash Equilibrium and Welfare Optimality*](https://doi.org/10.1111/1467-937X.00076): original published implementation result and monotonicity condition.
- [Maskin, *Implementation Theory*](https://scholar.harvard.edu/files/maskin/files/implementation_theory_published_version.pdf): the lower-contour proof and theorem context.
- [Maskin and Sjöström, implementation-theory survey](https://maskin.scholars.harvard.edu/sites/g/files/omnuum10606/files/maskin/files/the_theory_of_implementation_in_nash_equilibrium_a_survey.pdf): secondary research exposition; mathematical details require independent review.

## Exercises and solutions

**Exercise 1.** If $a$ was top-ranked and remains top-ranked for every person, can a monotonic rule drop it? **Solution:** No. Each lower contour remains the entire outcome set.

**Exercise 2.** If $b$ moves above $a$ in a person's ranking, does monotonicity necessarily force $a$ to remain chosen? **Solution:** No; that person's lower contour of $a$ can shrink, so the antecedent may fail.

**Exercise 3.** Why does the necessity proof require a fixed mechanism across states? **Solution:** Otherwise a unilateral message could lead to a different outcome mapping after the state change, invalidating the best-response argument.

## A sharper way to check a proposed rule

For a finite outcome set, monotonicity can be checked mechanically. Enumerate each admissible preference profile $\theta$, each selected outcome $a\in F(\theta)$, and each other profile $\theta'$. Compute every individual's lower contour of $a$ at both profiles. Whenever all original lower contours are subsets of the new ones, verify that $a$ remains in the selected set. A single failure establishes nonmonotonicity. Passing every comparison verifies this particular necessary condition on the enumerated domain, but not full Nash implementability: no veto power, number of participants and the feasible mechanism class remain decisive. In a large domain, computational shortcuts must preserve the universal quantifiers; sampling profiles is not a proof.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** The short proof is within the standard pure Nash model. Complete constructive sufficiency, boundary cases and formal empirical interpretation remain to be checked before peer review.
