---
slug: subgame-perfect-equilibrium
title: "Subgame-perfect equilibrium"
status: deep-revision-unreviewed
related_prize_years: [1994, 2005]
last_revised: 2026-11-08
---

# Subgame-perfect equilibrium: credible strategies in dynamic games

## 1. Why Nash equilibrium is not enough after an unexpected move

A normal-form [Nash equilibrium](nash-equilibrium.md) rules out deviations from a complete strategy plan when other players maintain their plans. But a plan may prescribe actions that would never be optimal if a supposedly impossible history were reached. In dynamic settings, these **noncredible threats** can support outcomes that fail an intuitive rationality test. **Subgame-perfect equilibrium (SPE)** requires the restricted strategies to constitute Nash equilibria in *every subgame*, including subgames outside the equilibrium path.

An extensive-form game describes players, nodes, available moves, a time order, information sets, chance moves and terminal payoffs. A strategy for a player is a **complete contingent plan**, not just an action eventually taken. A subgame must begin at a single decision node whose information set is a singleton, and must contain every successor node without cutting across an information set. In perfect-information finite games, most decision nodes begin subgames; with private information, there may be few proper subgames.

Formally, let $G_h$ denote a valid subgame following history $h$ and let $s|_h$ denote the strategies restricted to that subtree. A strategy profile is SPE if

$$
\forall h\text{ beginning a subgame},\quad s^*|_h\in NE(G_h).
$$

SPE implies Nash equilibrium because the entire game is itself a subgame. The converse fails. The difference lies in credible actions at contingencies that do not actually occur.

## 2. Backward induction: a proof method under stated restrictions

Consider a finite perfect-information game with no payoff ties at terminal decisions. At its last decision node, the mover chooses the action yielding its largest terminal payoff. Replace the node with that payoff and work backward; repeating generates a strategy profile. At each proper subgame, the planned continuation is optimal for the relevant mover because the later continuations have already been optimized. An induction on the number of decision nodes proves the constructed strategies are subgame perfect. With ties, there can be multiple backward-induction outcomes; finite perfect-information games still have a pure-strategy SPE under standard assumptions.

This procedure is not a complete algorithm for games with simultaneous moves, unobserved actions, nontrivial information sets or infinite horizons. The definition of SPE remains valid, but subgames can contain multi-player equilibrium problems rather than a single choice. One must solve those continuation games, and indifference or multiple equilibria can produce multiple SPEs.

Selten's refinement of equilibrium for dynamic games is one of the contributions recognized by the [1994 prize](../chapters/1994.md). His later **trembling-hand perfect equilibrium** is a different refinement based on small-probability errors in all strategies; it should not be renamed SPE.

## 3. Solved example A: entry deterrence and an empty threat

An entrant first chooses **Out** or **In**. Out gives the entrant 0 and incumbent 3. If In, the incumbent observes entry and chooses **Accommodate** with payoffs (entrant 2, incumbent 2) or **Fight** with payoffs (entrant $-1$, incumbent $-1$). The entrant's strategy is one move; the incumbent's strategy specifies what to do if entry occurs.

At the incumbent's post-entry node, accommodate yields 2 rather than $-1$; it is the unique optimal continuation. Anticipating accommodation, the entrant compares 2 from entry against 0 from staying out and chooses entry. The unique SPE is **(In; Accommodate)** with payoff (2,2).

Now consider the complete plan **(Out; Fight)**. Taking the Fight threat as given, the entrant would rather stay out (0 instead of $-1$). Since the incumbent never moves on the resulting equilibrium path, switching its off-path plan does not change its realized payoff of 3. Thus (Out; Fight) *is a Nash equilibrium* of the extensive game expressed in strategic form. Yet it is not an SPE: after entry, Fight is not a best response, since Accommodate pays 2 instead of $-1$. This contrast is the point of the refinement.

A threat to fight might become credible if fighting maintains a reputation, if there are sunk capacities changing post-entry payoffs, or if the incumbent can bind its future behavior. Those would be **different games**, requiring their own strategies and continuation payoffs; one cannot append credibility to the original game by assertion.

## 4. Solved example B: investment, hold-up and commitment

A supplier can invest in a relationship-specific asset or avoid investing. Without investment both supplier and buyer receive 1. After investment the buyer chooses to honor the relationship, yielding payoffs (supplier 4, buyer 3), or appropriate the surplus, yielding (supplier $-2$, buyer 4). All payoffs are net of the initial cost of investment.

Backward induction says the buyer appropriates if investment has occurred: 4 exceeds 3. The supplier therefore compares $-2$ with 1 and declines to invest. The SPE is **No investment; Appropriate if investment** and generates (1,1), even though the honor continuation would generate (4,3), higher for both parties than the no-investment outcome.

Suppose an enforceable contract changes the buyer's appropriation payoff to 2, leaving the other payoffs unchanged. The buyer would then honor, and the supplier invests, yielding (4,3). The difference is an institutional change to continuation incentives, not a claim that promises alone always solve hold-up. Credibility depends on the enforceability of the altered payoff and the contract's coverage of relevant contingencies.

In incomplete-contract settings some investments and actions cannot be verified in court, which may prevent the proposed enforcement. [Incomplete contracts](incomplete-contracts.md) and [credible commitment](credible-commitment.md) explore these qualifications.

## 5. An additional boundary: changing only the order can change the outcome

Consider sequential pricing where an established seller publicly sets a capacity before a rival chooses output. The first mover's capacity can act as commitment only if it is observable and sufficiently difficult to reverse. A simultaneous Cournot game and a sequential Stackelberg game have different strategy sets and best responses. Saying that one firm 'moves first' in an otherwise simultaneous model is not enough: we must specify when actions become observable, what later players may choose and whether commitments persist.

For the simple linear-demand duopoly $P=100-q_1-q_2$ with marginal cost 20, a follower chooses $q_2=(80-q_1)/2$ for $q_1\leq80$. The leader anticipates this and maximizes $\pi_1=[80-q_1-(80-q_1)/2]q_1=(40-q_1/2)q_1$. Its first-order condition $40-q_1=0$ gives leader output 40, follower output 20, price 40, leader profit 800, follower profit 400. Compare simultaneous Nash outputs $80/3$ each and profit about 711 each in the [Nash entry](nash-equilibrium.md). The leader gains in this specification, the follower loses, and consumers face greater quantity. This is a **derived illustrative Stackelberg benchmark**; actual entry or leadership may require uncertain demand and strategic commitments not in this toy game.

## 6. Information sets, behavioral interpretation, and limitations

Subgame perfection is not a solution to every problem with private information. If a buyer does not observe the supplier's action, the buyer's information set may join several histories; a subtree starting from one of those histories would cut the information set and cannot be a valid subgame. Some Nash equilibria in such games remain supported by implausible beliefs, yet SPE cannot eliminate them. **Sequential equilibrium** and **perfect Bayesian equilibrium** add restrictions involving beliefs and consistency of updating; read [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md), [signaling](signaling.md) and the [1994 chapter](../chapters/1994.md).

The refinement is a norm of *contingent strategic rationality*, not proof that real firms calculate backward induction. Field evidence of entry deterrence is difficult to interpret because profitability, rival strength, market structure, and unobserved contracts jointly determine outcomes. Laboratory experiments can directly vary move order and observable commitment, but findings are conditional on incentives, comprehension and repeated exposure. Political threats, regulatory commitments and bargaining offers similarly need institutional analysis before a theorem is used for policy advice.

## 7. Exercises with solutions

**Exercise 1.** In the entry game, change Fight to pay incumbent 4 while leaving the entrant at $-1$. What happens? **Solution:** after entry the incumbent now strictly prefers Fight (4 versus 2), so the entrant chooses Out (0 rather than $-1$). The SPE is (Out; Fight), and the threat is now credible. This is a change in payoffs, not equilibrium selection within the old game.

**Exercise 2.** In the investment game, what is the smallest nonnegative legal penalty $F$ on appropriation, given buyer payoffs 4 for appropriation and 3 for honor, that makes honor optimal? **Solution:** buyer payoff from appropriation becomes $4-F$. Honoring is weakly preferred when $3\geq4-F$, i.e. $F\geq1$. At exactly $F=1$ the buyer is indifferent; a unique honor continuation requires $F>1$ or another specified tie-breaking rule.

**Exercise 3.** Show why $(\text{Out};\text{Fight})$ from example A is Nash, even though it is not SPE. **Solution:** conditional on Fight, the entrant cannot improve by entering. Conditional on Out, changing the incumbent's off-path strategy does not alter its payoff. Therefore neither has a *unilateral* profitable deviation in the strategic form. The post-entry subgame nevertheless rejects Fight.

## Source-by-claim map and provenance

| Distinct claim | Reading route | Status |
|---|---|---|
| Sequential rationality and refinement lineage | [1994 Nobel scientific background](https://www.nobelprize.org/prizes/economic-sciences/1994/advanced-information/) and Selten's contributions | Institutional synthesis; primary-text review incomplete |
| Trembling-hand perfection is a separate refinement | [Selten (1975), *A Reexamination of the Perfectness Concept for Equilibrium Points in Extensive Games*](https://doi.org/10.1007/BF01766400) | Publisher record/standard attribution |
| Entry, investment and leader/follower numerics | Newly constructed transparent teaching games | Arithmetic checked; not claims of historical data |

**Editorial status:** substantial unreviewed revision, 8 November 2026. Proofs rely on finite perfect-information assumptions; boundary cases and full research replication still need outside expert evaluation.
