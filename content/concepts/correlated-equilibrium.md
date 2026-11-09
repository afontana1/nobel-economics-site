---
slug: correlated-equilibrium
title: "Correlated equilibrium: obedience and common recommendations"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2005, 1994]
---

# Correlated equilibrium: obedience and common recommendations

## Definition and strategic setting

A **correlated equilibrium** (CE) is a joint distribution of actions under which no player benefits by ignoring a privately received recommendation, conditional on that recommendation, if all other players follow theirs. A mediator draws an action profile from an agreed distribution and privately recommends one action to each participant. Recommendations may be correlated even when each participant is individually rational. The mediator need not enforce actions or transfer money; obedience is sustained by payoffs and information. Robert Aumann introduced correlated random strategies in 1974 and elaborated the Bayesian-rationality connection in 1987. See the [2005 Nobel chapter](../chapters/2005.md) and [common knowledge](common-knowledge.md).

This concept extends Nash equilibrium: independent mixing in Nash is a special case of a product-distribution CE, but CE allows dependencies across recommendations. A recommendation device is not necessarily a human planner; a traffic-signal system, rotating schedule or common physical randomizer can generate relevant information. Whether real agents observe, understand and trust such a signal is an institutional question beyond the formal definition.

## Obedience inequalities and derivation

Let finite players $i=1,\ldots,n$ choose $a_i\in A_i$, with utility $u_i(a_i,a_{-i})$. A mediator draws $a$ from distribution $\mu$ and sends player $i$ only $a_i$. If $\mu_i(a_i)>0$, Bayesian updating gives the posterior probability of opponents' recommendations

$$
P(a_{-i}\mid a_i)=\frac{\mu(a_i,a_{-i})}{\sum_{b_{-i}}\mu(a_i,b_{-i})}.
$$

Comparing the payoff from following $a_i$ with deviating to $a_i'$ and multiplying by the nonnegative marginal probability yields the linear obedience condition

$$
\sum_{a_{-i}}\mu(a_i,a_{-i})\big[u_i(a_i,a_{-i})-u_i(a_i',a_{-i})\big]\ge 0
\quad\text{for all }i,a_i,a_i'.
$$

Together with $\mu(a)\ge0$ and $\sum_a\mu(a)=1$, these define a convex polytope. This makes a finite-game CE computable through linear programming, in contrast with nonlinear constraints that often describe Nash distributions. The inequality is unconditional in notation but embodies a **conditional** incentive check; a deviation is allowed to depend on the received recommendation.

## Solved example 1: a symmetric coordination game

Two players choose $A$ or $B$; each gets 2 for $(A,A)$, 1 for $(B,B)$ and 0 for mismatches. Suppose the signal recommends $(A,A)$ with probability $1/2$ and $(B,B)$ with probability $1/2$. Given $A$, the other player receives $A$ with probability 1; obedience earns 2 versus 0 by deviating. Given $B$, obedience earns 1 versus 0. The same calculations apply symmetrically. Thus the lottery is a correlated equilibrium. It is also a *mixture over two pure Nash equilibria*. The example is useful for understanding the obedience test but does not demonstrate that correlation expands the set beyond Nash lotteries.

## Solved example 2: when correlation changes attainable coordination

Consider the game of chicken with actions $S$ (straight) and $Y$ (yield). Payoffs are $(0,0)$ after $(S,S)$, $(3,1)$ after $(S,Y)$, $(1,3)$ after $(Y,S)$ and $(2,2)$ after $(Y,Y)$. Choose $\mu(S,Y)=1/3$, $\mu(Y,S)=1/3$, $\mu(Y,Y)=1/3$, and $\mu(S,S)=0$. For player 1, the recommendation $S$ occurs only with opponent $Y$, so following earns 3 instead of 2. Given $Y$, the opponent is equally likely $S$ or $Y$: obeying yields $(1+2)/2=1.5$, whereas deviating to $S$ yields $(0+3)/2=1.5$. Player 2's inequalities are identical. The distribution therefore satisfies every obedience condition and produces expected payoff $(2,2)$. Compare independent mixed behavior: the mixed Nash with each playing $S$ with probability $1/2$ gives expected payoff 1.5 each. The mediator achieves improved symmetric expected utility without forcing anyone to comply.

The $(S,Y)$ and $(Y,S)$ outcomes themselves are pure Nash equilibria, giving asymmetric benefits; their equal lottery yields payoff 2 each as well. The correlated distribution here is analytically distinct from the equal lottery because it also assigns positive mass to $(Y,Y)$; the point is to demonstrate feasible obeyed recommendations, not to claim an unambiguous welfare superiority over **every** Nash lottery.

## Counterexample and implementation limits

Not every distribution with desirable welfare is CE. In the same game, a device that always recommends $(Y,Y)$ gives each player 2, yet a unilateral switch to $S$ while the other yields raises the deviator's payoff to 3. Hence the distribution fails obedience. A system of public recommendations may also change the information structure: if every player sees the entire recommended action profile, the deviations differ from those under private signals. The standard CE inequalities cannot automatically be applied to that distinct protocol.

There may be no trusted recommendation device, the device may be manipulable, and the payoff matrix may not be common knowledge. Repeated play can generate empirical correlation for reasons unrelated to obedience. Data on action frequencies alone cannot establish CE without estimating payoffs and the information available at decision time. Bayesian persuasion or communication-equilibrium models add different commitment and signaling possibilities.

## Welfare, computation and uses

A designer might maximize expected total payoff subject to CE constraints. This is a linear program with one probability variable per action profile and many deviation inequalities. In large games enumeration becomes expensive, and agents may care about privacy, procedural fairness or selection of a stable equilibrium. Fairness is not encoded in obedience, nor does expected-surplus maximization protect each participant against rare losses. Correlation can coordinate traffic capacity, decentralized scheduling, capacity sharing and repeated market interactions, but an actual mechanism must be checked against incentives to manipulate recommendations and against legal restrictions on collusion.

## Source-to-claim map

- [Aumann (1974), *Subjectivity and Correlation in Randomized Strategies*](https://doi.org/10.1016/0304-4068(74)90037-8): correlation in strategic randomization.
- [Aumann (1987), *Correlated Equilibrium as an Expression of Bayesian Rationality*](https://ideas.repec.org/a/ecm/emetrp/v55y1987i1p1-18.html): Bayesian rationale for CE.
- [Harsanyi and Selten (1988), *A General Theory of Equilibrium Selection in Games*](https://mitpress.mit.edu/9780262081733/a-general-theory-of-equilibrium-selection-in-games/): separate equilibrium-selection research, not the source of these toy calculations.

## Exercises and solutions

**Exercise 1.** In the coordination game, set $\mu(A,A)=1$. Is it CE? **Solution:** Yes; $A$ is a best response to $A$ for either player.

**Exercise 2.** In the chicken example, suppose the device always recommends $(Y,Y)$. Is it CE? **Solution:** No. Either player's gain from deviating to $S$ is $3-2=1$.

**Exercise 3.** Why can an obedience inequality be checked without dividing by $\mu_i(a_i)$? **Solution:** Multiplication by the positive marginal probability preserves the sign; when the recommendation has zero probability, the inequality is vacuous.

## Reading the mediator's information correctly

The common-recommendation description makes the obedience check particularly transparent: a player conditions on what they actually observe, not on the underlying random draw. Suppose a signal device records a recommended action for each person but sends only the recipient's own entry. The joint distribution may be statistically correlated, yet nobody necessarily knows the opponent's exact recommendation. Revealing the whole draw would change the strategic problem. A public signal might still implement a distribution if each player has no incentive to deviate at every publicly revealed profile, but that is a stronger ex-post obedience test than the private correlated-equilibrium inequalities.

Information about the mediator's trustworthiness matters too. If players believe signals are occasionally altered or the advertised probabilities are false, the posterior used in the obedience equation changes. The theorem does not prescribe that an institution should collect sensitive personal information to manufacture correlation. A no-data public randomizer may be sufficient in some settings; other settings require privacy-preserving conditional recommendations. These are separate implementation questions.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** All payoffs and distributions are synthetic, and the source articles are credited for concepts rather than for these numerical tables.
