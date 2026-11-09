---
slug: repeated-games
title: "Repeated games"
status: deep-revision-unreviewed
related_prize_years: [1994, 2005]
last_revised: 2026-11-08
---

# Repeated games: cooperation, punishment, monitoring and the shadow of the future

## 1. Why history changes incentives

In a one-shot strategic interaction, a player compares the payoff from possible present actions. When the same agents interact again, present actions may affect **future** behavior: reputation, reciprocity, retaliatory prices and the prospect of sustained exchange can reward cooperation or punish deviations. A **repeated game** specifies a stage game, how often it recurs, what actions or outcomes are observed, feasible history-dependent strategies, and the payoffs assigned to streams of outcomes.

Repeated interaction does not automatically produce cooperation. How behavior changes depends on the horizon, discounting, ability to observe defections, credibility of punishments, communication and the stage game's payoffs. The same repeated game can possess many equilibria. Norms, law and organizations often matter because theoretical equilibria alone do not select a particular behavioral pattern.

Let $u_i(a_t)$ be player $i$'s stage payoff at date $t$ and let $\delta_i\in(0,1)$ be its discount factor. In an infinitely repeated game, discounted payoff can be written

$$
V_i=\sum_{t=0}^{\infty}\delta_i^t u_i(a_t).
$$

Sometimes this is multiplied by $(1-\delta_i)$ to express a normalized average; that normalization does not change players' rankings when $\delta_i$ is fixed. A strategy now maps **histories of observed signals or actions** to the next action. We must model which history each player actually observes; hidden actions lead to different equilibrium problems from perfect public monitoring.

## 2. Solved example A: grim-trigger cooperation in an infinite prisoner's dilemma

Suppose the row player's stage payoffs are: reward $R=3$ from mutual cooperation, temptation $T=5$ from defecting while the rival cooperates, punishment $P=1$ from mutual defection, and sucker's payoff $S=0$ from cooperation while the rival defects. The game is symmetric and $T>R>P>S$, while $2R>T+S$ in this example. Each player strictly prefers defection in the single encounter.

A **grim-trigger** strategy cooperates until any defection is publicly observed, then defects forever. To check whether this is a [subgame-perfect equilibrium](subgame-perfect-equilibrium.md), first look after a defection: mutual defection each period is a Nash equilibrium of the stage game, so carrying out punishment is credible. Along a cooperative history, the discounted value of staying cooperative is

$$
V_C=3+3\delta+3\delta^2+\cdots=\frac{3}{1-\delta}.
$$

One deviation yields 5 now, then 1 forever after:

$$
V_D=5+\delta(1+\delta+\delta^2+\cdots)=5+\frac{\delta}{1-\delta}.
$$

Cooperation is incentive compatible iff $3\geq5(1-\delta)+\delta$, or $4\delta\geq2$. Hence **$\delta\geq1/2$**. At $\delta=0.6$, cooperation is worth $3/0.4=7.5$ and deviating is worth $5+0.6/0.4=6.5$; at $\delta=0.4$, the values are 5 and $5+0.4/0.6=17/3\approx5.667$, so deviation wins. This verifies the one-period deviation condition for the constructed strategy profile, assuming public observation and a one-time decision each period.

In general, when mutual defection is a stage Nash equilibrium and $T>R>P$, the threshold is

$$
\delta\geq \frac{T-R}{T-P}.
$$

The numerator is the immediate temptation relative to cooperation; the denominator is the one-time gain relative to the punishment continuation. If punishment cannot be carried out credibly, if detection takes time, or if the threatened future is short, the algebra changes.

## 3. Solved example B: a finite, commonly known ending undermines the same plan

Suppose the above prisoner's dilemma is played for **exactly five rounds** and all players know round five is the last. In that round, defection strictly dominates cooperation, regardless of prior history. Anticipating defection in round five, behavior in round four cannot affect round-five incentives, so round-four defection also dominates. Repeating this reasoning backward makes defection in every round the unique subgame-perfect path under standard complete-information assumptions.

This result does **not** mean that all finite real-life relationships end in defection: the benchmark uses a commonly known deterministic end, identical stage payoffs, known rationality and no reputation outside the modeled game. Uncertainty over when interaction ends, unobserved types that value cooperation, or links to other relationships can support different outcomes. Nor should a laboratory deviation from backward induction be declared irrational without studying beliefs, learning, comprehension and behavioral motives.

## 4. Imperfect monitoring and how false punishments appear

Suppose an agent is sometimes falsely recorded as defecting even after cooperating. Under grim trigger, a single false accusation can initiate permanent punishment. If a false public alarm occurs with probability $\varepsilon$ independently each cooperative period, the effective probability of remaining in cooperation next period becomes $1-\varepsilon$. The expected discounted value of a strategy that delivers reward $R$ until the first alarm and punishment $P$ thereafter is

$$
V_C=R+\delta[(1-\varepsilon)V_C+\varepsilon V_P],\qquad V_P=\frac{P}{1-\delta}.
$$

Solving,

$$
V_C=\frac{R+\delta\varepsilon P/(1-\delta)}{1-\delta(1-\varepsilon)}.
$$

This calculation is **only the value of the described process**, not yet a full equilibrium proof. To establish sequential incentives, compare the gains from a hidden deviation with how it changes the probability of an alarm and future punishment. If deviations cannot be detected more often than compliance, threatened punishment may fail to deter. In settings where agents see noisy private signals rather than a common public signal, beliefs and communication become essential.

For a numerical illustration at $R=3$, $P=1$, $\delta=0.6$ and $\varepsilon=0.1$, $V_P=2.5$, and the Bellman equation gives $V_C=(3+0.6(0.1)(2.5))/(1-0.6(0.9))=3.15/0.46\approx6.8478$. This is below the no-error cooperation value $7.5$: false alarms destroy some future cooperative rewards even if players are perfectly well intentioned.

## 5. Folk theorems are possibility results, not single forecasts

An important research literature establishes *folk theorem* results: under particular observability, patience, feasibility and enforceability conditions, many feasible payoff vectors above a suitable minmax or individually rational threshold can be sustained as equilibria. The exact statement changes with the monitoring environment, discount factors, action sets and equilibrium refinement. It is inaccurate to infer that **every** conceivable outcome is an equilibrium or that real players must choose the cooperative equilibrium.

Researchers associated with the repeated-game and conflict/cooperation tradition include Aumann, Friedman and later Fudenberg–Maskin. The [2005 Nobel chapter](../chapters/2005.md) discusses Aumann and Schelling as related but distinguishable bodies of work: Schelling's commitment, bargaining and focal-point arguments are not merely restatements of a folk theorem. Public monitoring and reputation have separate modeling requirements.

## 6. Empirical applications and policy cautions

Repeated interaction can support trust in supplier relationships, mutual insurance arrangements, community governance and long-term lending. It can also support **cartels and collusion**, raising prices and reducing consumer welfare. A strategy that is privately rational need not serve the public interest. In empirical industrial organization, repeated collusion and common cost shocks can create similar price patterns; distinguishing them requires cost data, demand information, natural experiments or credible structural assumptions.

Long-run relationships in field data are selected: successful pairs survive, while failed relationships disappear. That can make cooperation look mechanically associated with tenure. Laboratory repeated games vary continuation probability, monitoring and payoff stakes, but external validity to tacitly colluding firms or state actors remains nontrivial. Legal rules, antitrust scrutiny, limited commitment, asymmetric discount rates and changes in participants' identities must enter any policy application.

## 7. Exercises and fully worked answers

**Exercise 1.** With $(T,R,P)=(7,4,2)$, compute the grim-trigger threshold. **Solution:** $(7-4)/(7-2)=3/5=0.6$. For $\delta=0.5$ the gain 3 today outweighs the discounted loss; for $\delta=0.7$ it does not.

**Exercise 2.** If the probability of an additional round is $p=0.8$ and the pure discount factor is $\beta=0.75$, what discount factor enters the infinite-survival expected payoff? **Solution:** $\delta=p\beta=0.6$ under independent survival and constant stage payoffs; it therefore meets the original $1/2$ threshold. This reduction fails if continuation probability responds strategically to observed behavior.

**Exercise 3.** Why might price collusion persist even if neither firm signs a binding agreement? **Solution:** future competitive punishment can change present incentives when firms repeatedly meet and detect deviations. This is a possible equilibrium mechanism, **not** proof of collusion from high observed prices; shared input shocks or concentration can also raise prices.

## Sources, claim boundaries and provenance

| Claim | Source | Verification scope |
|---|---|---|
| Repeated noncooperative equilibrium in oligopoly | [Friedman (1971), *A Non-cooperative Equilibrium for Supergames*](https://doi.org/10.2307/2296617) | Publisher bibliographic record checked |
| Repeated-game research and Nobel context | [2005 Nobel scientific background](https://www.nobelprize.org/prizes/economic-sciences/2005/advanced-information/) | Institutional synthesis |
| Trigger threshold, finite-horizon logic and noisy-monitoring Bellman arithmetic | Transparent pedagogical examples above | Offline numerical checks; not attributed as original-paper calibration |

**Status:** substantial unreviewed concept article, 8 November 2026. No comprehensive original-study replication or legal evaluation of real markets is claimed. Related: [game theory](game-theory.md) · [Nash equilibrium](nash-equilibrium.md) · [credible commitment](credible-commitment.md) · [public-monitoring repeated games](public-monitoring-repeated-games.md).
