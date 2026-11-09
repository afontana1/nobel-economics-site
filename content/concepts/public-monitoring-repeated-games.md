---
slug: public-monitoring-repeated-games
title: "Public monitoring in repeated games: incentives under noisy signals"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2005, 1994]
---

# Public monitoring in repeated games: incentives under noisy signals

## Why monitoring changes repeated-game cooperation

In a repeated game, players may wish to cooperate today because cheating could trigger future punishment. With **public monitoring**, everyone sees a common signal correlated with the underlying actions, but actions themselves may be hidden. Even honest behavior can generate a bad signal, and misconduct may escape detection. This makes enforcement both probabilistic and costly. The central problem is to construct strategies whose proposed continuation payoffs satisfy incentives after every public history. The [2005 Nobel chapter](../chapters/2005.md) and [credible commitment](credible-commitment.md) provide related context.

Abreu, Pearce and Stacchetti studied discounted repeated games with imperfect monitoring using continuation values and self-generation. Fudenberg, Levine and Maskin developed a folk theorem under conditions on public signals. Neither contribution says that any noisy signal can enforce any cooperative arrangement. The following two-state trigger model is a deliberately restricted teaching example; it is not a reproduction of the general theorems.

## Actors, strategies and signal probabilities

Assume infinitely repeated periods and two players. In the cooperative phase each obtains current payoff $R$ by cooperating. A unilateral deviation earns $T>R$. If permanent punishment begins, each earns $P<R$ per period. At the end of every cooperative period the public signal is bad with probability $q_C$ under compliance and probability $q_D>q_C$ after one player's unilateral deviation. A bad signal initiates permanent punishment from the next period. All payoffs are discounted with factor $0<\delta<1$. Assume the punishment phase itself is incentive compatible—for example, playing a stage-game Nash equilibrium yielding $P$.

Let $V$ be the discounted value of starting a cooperative phase, and $V_P=P/(1-\delta)$ the permanent-punishment value. Then Bellman's equation is

$$
V=R+\delta\big[(1-q_C)V+q_CV_P\big].
$$

Rearranging gives

$$
V=\frac{R+\delta q_C P/(1-\delta)}{1-\delta(1-q_C)},\quad
V-V_P=\frac{R-P}{1-\delta(1-q_C)}.
$$

A one-shot deviation changes the immediate payoff to $T$ and raises the probability of the bad signal to $q_D$. Following the recommendation is rational if

$$
\delta(q_D-q_C)\frac{R-P}{1-\delta(1-q_C)}\ge T-R.
$$

The left side is the discounted expected punishment induced by raising the bad-signal probability. False alarms appear in the denominator and reduce the value of cooperation. Crucially, this condition compares *deviating once and reverting to the strategy*, not every imaginable future deviation. The one-shot-deviation principle justifies this comparison only in the appropriate discounted repeated game, given valid continuation strategies.

## Solved example 1: cooperation can be sustained

Set $R=3$, $T=5$, $P=1$, $q_C=0.1$, $q_D=0.8$ and $\delta=0.9$. The deviation's immediate gain is 2. The incremental signal probability is 0.7, and the expected punishment loss term is

$$
\frac{0.9(0.8-0.1)(3-1)}{1-0.9(1-0.1)}=\frac{1.26}{0.19}\approx6.6316.
$$

Since 6.63 exceeds 2, the proposed public-trigger strategy passes the cooperative-phase incentive check, conditional on a credible punishment phase. The calculation must not be read as guaranteeing social efficiency: false alarms can push mutually cooperative players into a permanently low-payoff state.

## Solved example 2: a discount-factor threshold

Using the same payoffs and signal accuracy, solve the inequality for $\delta$. Multiplying by the positive denominator gives $1.4\delta\ge2-1.8\delta$, so $\delta\ge2/3.2=0.625$. Thus a discount factor of 0.5 is too low, but 0.9 is high enough in this model. The threshold depends strongly on $q_D-q_C$, the informative content of the public signal. If bad-signal probabilities under cooperation and deviation become identical, the signal contains no incentive information and this particular punishment arrangement cannot deter a profitable deviation.

## When the simple trigger is a poor institution

Permanent punishment may destroy substantial value after a false alarm. If $q_C>0$, a bad signal will eventually occur with probability approaching one along an indefinitely long cooperative path under independent period shocks. Systems with temporary punishment, forgiveness or richer continuation values can deliver better welfare while still discouraging deviations. Random monitoring, reporting rules, mutual audits and dispute resolution can also affect signal informativeness and the cost of punishment. None of those richer policies is characterized by the toy inequality above.

A public signal differs from a private signal: with private monitoring, players may disagree about whether a deviation has occurred and about the proper continuation. Even with public monitoring, the observed distribution can depend on unobserved shocks, common effort costs and strategic manipulation. Strong incentives for one player may undermine participation by another if sanctions are asymmetric. A mathematical folk theorem is an equilibrium possibility result, not a claim that collusion or cooperation always occurs in real repeated markets.

## Empirical inference and policy boundaries

Researchers can study compliance records or repeated contracting environments in which monitoring precision changes exogenously. Outcomes may mix detection, genuine changes in behavior, reporting effort and selection into monitored contracts. In antitrust settings repeated-game punishment can sustain harmful tacit coordination; in public-goods arrangements it may help sustain beneficial cooperation. The welfare sign therefore depends on the activity being supported and on the legal environment. A well-designed monitoring system must also consider privacy, audit costs, erroneous sanctions and appeals.

## Source-to-claim map

- [Abreu, Pearce and Stacchetti (1990), *Toward a Theory of Discounted Repeated Games with Imperfect Monitoring*](https://ideas.repec.org/a/ecm/emetrp/v58y1990i5p1041-63.html): continuation values and self-generation in imperfect-monitoring models.
- [Fudenberg, Levine and Maskin (1994), *The Folk Theorem with Imperfect Public Information*](https://ideas.repec.org/a/ecm/emetrp/v62y1994i5p997-1039.html): folk theorem with explicit signal-identification conditions.
- [Cowles Foundation discussion-paper record](https://cowles.yale.edu/node/146544): institutional reference and abstract for the related analysis.

## Exercises and solutions

**Exercise 1.** With $q_C=q_D=0.3$ and $T>R$, can this trigger mechanism deter deviation? **Solution:** No. The left side of the incentive condition is zero for every $\delta<1$.

**Exercise 2.** With the example's parameters and $\delta=0.5$, compare deterrence to the deviation gain. **Solution:** $0.5(0.7)(2)/(1-0.5(0.9))=0.7/0.55\approx1.273<2$, so cooperation is not sustained by this strategy.

**Exercise 3.** Why is a low $q_C$ desirable even when $q_D$ is held fixed? **Solution:** It reduces punishment for compliance and increases the informational difference $q_D-q_C$, making cooperation more attractive under the trigger rule.

## Credibility of the punishment regime

A trigger strategy is not an equilibrium merely because cooperation is optimal along the good path. Once the bad public signal arrives, the prescribed punishment must itself be sustainable. If players can jointly renegotiate to restore cooperation, the permanent punishment may fail a renegotiation-proofness test; if unilateral deviation is attractive in punishment, it fails even the simpler subgame incentive test. An academically sound application needs to verify both the on-path constraint and the continuation payoffs in all relevant public states. The two-state model assumes the punishment action gives $P$ as a stage-game Nash equilibrium, which makes unilateral deviation unprofitable there.

Monitoring can become less informative when agents adapt to the metric. For instance, a performance indicator may be easy to inflate without delivering the underlying service. Such adaptation changes $q_D$ and possibly $q_C$, and therefore the deterrence inequality itself. Robust monitoring design may require rotating audits, external verification and appeals, rather than simply making the penalty more severe.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** All signal probabilities and payoff numbers are synthetic. The model proves only its stated one-shot incentive calculation and not the general imperfect-public-monitoring folk theorem.
