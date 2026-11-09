---
slug: implementation-theory
title: "Implementation theory: designing the complete equilibrium set"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2007, 1994]
---

# Implementation theory: designing the complete equilibrium set

## The central design question

A mechanism can induce one desirable outcome while allowing other equilibria with undesirable results. **Implementation theory** asks whether a social choice rule can be made to coincide with the *entire* equilibrium outcome correspondence in every admissible state. This is a more demanding objective than finding a favorable equilibrium. It clarifies the difference between selecting a rule for a desirable allocation and designing incentives so strategic participants produce only outcomes permitted by that rule. Eric Maskin's analysis of Nash implementation is foundational; the [2007 Nobel chapter](../chapters/2007.md) and [Maskin monotonicity](maskin-monotonicity.md) give the relevant background.

The field is distinct from ordinary incentive-compatibility analysis. Truthful revelation can be an equilibrium without exhausting all equilibria. Full implementation requires that no additional Nash equilibrium lead to an unapproved outcome. It is also distinct from practical enforceability: a theoretical mechanism with enormous message spaces may satisfy formal implementation criteria but fail on comprehension, administrative cost or legitimacy.

## Formal statement and quantifiers

Let $\Theta$ be a set of states, $A$ the possible outcomes, and $F:\Theta\rightrightarrows A$ a nonempty social choice correspondence. A mechanism $\Gamma=(M_1,\ldots,M_n,g)$ assigns message space $M_i$ to each player and maps messages $m=(m_i)_i$ to an outcome $g(m)$. Preferences over outcomes depend on $\theta$. Define the pure-strategy Nash set $N_\Gamma(\theta)$. Full Nash implementation means

$$
\{g(m):m\in N_\Gamma(\theta)\}=F(\theta)\quad\text{for every }\theta\in\Theta.
$$

The left-to-right inclusion excludes undesired equilibrium outcomes (**no bad equilibria**). The right-to-left inclusion ensures each socially acceptable outcome is supported by an equilibrium (**coverage**). A mechanism with one good equilibrium and another bad equilibrium fails the first test. The concept depends on the chosen equilibrium notion; subgame-perfect, Bayesian, dominant-strategy and ex-post implementation are different targets.

## Worked example 1: an apparently successful rule that fails

Two players each choose $A$ or $B$. If they match on $A$, each gets 3; if they match on $B$, each gets 2; if they mismatch, each gets 0. The designer's rule is $F(\theta)=\{(A,A)\}$ because it yields greater joint value. Yet the game has both $(A,A)$ and $(B,B)$ as Nash equilibria. No participant wishes unilaterally to switch away from either matching profile, since a mismatch pays 0. The designer may publicize $A$ and induce it in experiments, but that does not establish full implementation: $(B,B)$ remains an admissible equilibrium. This is a deliberately simple complete-information illustration of the difference between **possible** and **guaranteed-through-equilibrium-set** outcomes.

## Worked example 2: an incentive device and the need to inspect all actions

Suppose the institution can pay a fixed participation bonus of 1 only when both choose $A$, with payments financed outside the participants' recorded payoffs. Then $(A,A)$ gives each 4 and $(B,B)$ still gives each 2, while mismatch gives 0. The undesired profile survives: a unilateral switch from $B$ at $(B,B)$ still earns 0. Increasing the reward to 100 for $(A,A)$ does not remove the bad equilibrium for the same reason. A more successful design must change incentives **off the undesired equilibrium path** or the message and outcome mapping themselves. An arbitrarily large prize at the desired outcome is not a general implementation theorem.

## Monotonicity: a necessary restriction

Let $L_i(a,\theta)=\{b\in A:u_i(a,\theta)\ge u_i(b,\theta)\}$ be player $i$'s lower contour of $a$. If outcome $a$ is chosen in state $\theta$ and no one lowers $a$ relative to any alternative on moving to $\theta'$, Nash implementation demands that $a$ remain acceptable. Formally,

$$
\big[a\in F(\theta),\ L_i(a,\theta)\subseteq L_i(a,\theta')\ \forall i\big]\Longrightarrow a\in F(\theta').
$$

Why? If messages $m$ implement $a$ as a Nash equilibrium at $\theta$, the outcome of every unilateral deviation is weakly worse than $a$ for that player. Raising $a$ in the player's ranking cannot make those deviations more attractive; thus the *same* $m$ remains a Nash equilibrium at $\theta'$. Full implementation then requires the outcome $a$ to remain in $F(\theta')$. This is Maskin monotonicity, a restriction on the rule's response to preferences—not a claim that higher prices yield more allocation.

## Sufficiency qualifications

In Maskin's classic framework with at least three individuals, monotonicity **together with no veto power** is sufficient for Nash implementation under its specified domain and game form. No veto power roughly says that an alternative is acceptable if at least $n-1$ agents top-rank it; precise formulations depend on the preference domain. These requirements do not automatically extend to two agents, restricted messages, limited liability, hidden types or robustness to collusion. The construction can rely on unusual integer messages and is not an immediately deployable policy. One must avoid treating a theoretical sufficiency theorem as a practical recipe for creating democratic, transparent allocation institutions.

## Counterexample and empirical problems

Suppose preferences are identical in two recorded states, yet an outside administrative label causes $F$ to choose $a$ in one state and exclude it in the other. The lower contours of $a$ are unchanged, so the rule violates Maskin monotonicity. No mechanism depending only on those unchanged preferences can implement this changing rule in pure Nash equilibrium under the stated framework. This does not prohibit all state-contingent administration; it shows that additional verifiable state information or a different outcome domain must explicitly enter the model.

Experimental tests should elicit equilibria under repeated strategic adaptation, not simply count how often designers' favored outcomes arise. In field settings, participants may have bounded rationality, complex preferences, side payments or legal obligations outside the model. Implementation results do not identify welfare weights or what the social objective ought to be. A good analysis separates constitutional legitimacy from the logical possibility of a mechanism sustaining a specified outcome correspondence.

## Source-to-claim map

- [Maskin (1999), *Nash Equilibrium and Welfare Optimality*](https://doi.org/10.1111/1467-937X.00076): full Nash implementation, monotonicity and no-veto sufficiency under standard hypotheses.
- [Maskin, *Implementation Theory*](https://scholar.harvard.edu/files/maskin/files/implementation_theory_published_version.pdf): scholarly exposition of the mechanism and implementation distinctions.
- [Harsanyi and Selten (1988)](https://mitpress.mit.edu/9780262081733/a-general-theory-of-equilibrium-selection-in-games/): equilibrium selection, a related but different objective.

## Exercises and solutions

**Exercise 1.** Why is one desired Nash equilibrium insufficient for full implementation? **Solution:** Other equilibria may yield outcomes outside $F(\theta)$.

**Exercise 2.** In example 1, calculate player 1's gain from deviating unilaterally at $(B,B)$. **Solution:** Deviation gives 0 rather than 2, a loss of 2; $(B,B)$ is therefore stable.

**Exercise 3.** Why is no-veto power not a universal condition for all forms of implementation? **Solution:** It belongs to a particular sufficiency theorem for pure Nash implementation under specified preference domains and population size; other equilibrium concepts and environment restrictions change the requirements.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Examples are synthetic; the full constructive Maskin mechanism and all domain qualifications are not reproduced here and need scholarly verification.
