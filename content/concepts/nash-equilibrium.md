---
slug: nash-equilibrium
title: "Nash equilibrium"
status: deep-revision-unreviewed
related_prize_years: [1994, 2005, 2007]
last_revised: 2026-11-08
---

# Nash equilibrium: best responses, existence, and predictive limits

## 1. The question and the exact definition

An economic agent cannot generally optimize by holding the entire environment fixed: other agents choose prices, bids, bargaining positions, investments, and political actions in response to their own incentives. **Nash equilibrium** answers a conditional consistency question: *if every participant correctly anticipates the other participants' strategies, can anyone gain by changing only their own strategy?* The answer is an equilibrium when no one can. It is not a statement that participants cooperate, achieve efficiency, agree morally, or converge to an outcome through learning.

Specify a **normal-form game** $G=(N,(S_i)_{i\in N},(u_i)_{i\in N})$. $N$ is a finite set of players; $S_i$ is player $i$'s feasible strategy set; and $u_i:S_1\times\cdots\times S_n\to\mathbb R$ gives the payoff under a strategy profile. Write $s_{-i}$ for everyone else's choices. A pure Nash equilibrium $s^*$ satisfies

$$
u_i(s_i^*,s_{-i}^*)\geq u_i(s_i,s_{-i}^*)\quad\text{for every }i\text{ and every }s_i\in S_i.
$$

There is an important quantifier: the deviation is *unilateral*. The definition does not rule out profitable **joint** deviations or agreements changing the rules of the game. A *best response* is any strategy in $BR_i(s_{-i})=\arg\max_{s_i\in S_i}u_i(s_i,s_{-i})$. Equilibrium is a fixed point of these correspondences: $s_i^*\in BR_i(s_{-i}^*)$ for every player.

## 2. Mixed strategies and why an equilibrium can exist without a pure strategy solution

For a finite game, a mixed strategy $\sigma_i\in\Delta(S_i)$ assigns probabilities to pure actions. Players maximize **expected** payoffs, with independent randomizations conditional on the game as specified. A mixed Nash equilibrium $\sigma^*$ requires

$$
U_i(\sigma_i^*,\sigma_{-i}^*)\geq U_i(\sigma_i,\sigma_{-i}^*)\quad\forall\sigma_i\in\Delta(S_i).
$$

Because expected payoffs are linear in a player's own mixing probabilities, every action used with positive probability must yield the *same maximal expected payoff*. An unused action may yield strictly less. This indifference property is a calculation method, not an injunction that human players must literally toss coins.

Nash's original finite-game existence argument proceeds by considering the product of the mixed-strategy simplexes. Each simplex is nonempty, convex and compact. Expected payoffs are continuous; the argmax of a continuous linear function over a simplex is nonempty and convex, and the best-response correspondence has a closed graph. Kakutani's fixed-point theorem then supplies $\sigma^*\in BR(\sigma^*)$. This establishes **at least one mixed-strategy equilibrium for every finite normal-form game**. It does not imply uniqueness, easy computation, or existence of a pure equilibrium. For games with continuous unbounded actions, additional compactness and continuity/concavity conditions matter; the finite-game result cannot be copied over without checking them.

The intellectual chronology matters. Cournot had analyzed strategic quantity setting in the nineteenth century; von Neumann established a minimax result for finite two-person zero-sum games; Nash (1950, 1951) defined and established a much more general noncooperative equilibrium concept. The [1994 Nobel chapter](../chapters/1994.md) situates Nash with Harsanyi and Selten.

## 3. Solved example A: matching pennies, a game with no pure equilibrium

Two players simultaneously choose heads or tails. If their choices match, player 1 receives $+1$ and player 2 $-1$; if they differ, the signs reverse. In any pure outcome, the loser can change their action and become the winner, so no pure strategy profile is stable.

Let $p$ be player 1's probability of heads and $q$ player 2's probability of heads. Player 1's expected payoff from heads is $q-(1-q)=2q-1$; from tails it is $(1-q)-q=1-2q$. Player 1 is willing to mix only when $2q-1=1-2q$, hence $q=1/2$. Similarly player 2's payoff from heads is $1-2p$ and tails $2p-1$, so $p=1/2$. The **unique mixed Nash equilibrium** is $p=q=1/2$; expected payoffs are zero.

Check a deviation: against $q=1/2$, player 1 obtains zero whether choosing heads, tails, or any mixture. Once $q$ changes to $0.6$, heads yields $0.2$ and tails $-0.2$; mixing equally is no longer a best response. Randomization is not a generic feature of every equilibrium: it arises here because neither player can make a predictable pure choice without being exploited.

## 4. Solved example B: Cournot duopoly and the distinction between equilibrium and efficiency

Consider two firms that simultaneously choose $q_1,q_2\geq0$ of a homogeneous good, inverse market demand $P=100-Q$ for $Q=q_1+q_2\leq100$, and constant marginal cost $c=20$. Ignore fixed costs and assume the capacity range does not bind near the solution. Firm $i$ maximizes

$$
\pi_i=(P-c)q_i=(80-q_i-q_j)q_i.
$$

Its first-order condition is $80-2q_i-q_j=0$; its second derivative $-2$ confirms a strict local maximum. Thus

$$
BR_i(q_j)=\max\{0,(80-q_j)/2\}.
$$

In the symmetric interior equilibrium, $q_i=(80-q_i)/2$, so each produces $80/3\approx26.667$, total output is $160/3\approx53.333$, price is $140/3\approx46.667$, and each earns $(80/3)^2\approx711.111$. If firm 1 cuts output to 20 while firm 2 stays at $80/3$, its profit becomes $(80-20-80/3)20\approx666.667$, below its equilibrium profit; analogous deviations to a larger output also lose profit.

The efficient competitive benchmark with price equal to marginal cost has output 80, not $160/3$. Total surplus at quantity $Q$ is $80Q-Q^2/2$; at $Q=80$ it is $3200$, while at Cournot output it is $25600/9\approx2844.444$. The deadweight loss is $3200/9\approx355.556$. **A Nash equilibrium can be stable against individual deviations and still socially inefficient.** This comparison holds for the assumed demand and cost curves, not for every industry.

## 5. A boundary case: coordination and multiple equilibria

Suppose two users must adopt the same technical standard to communicate. If both choose A, each gets 4; if both choose B, each gets 3; if they choose different standards, each gets zero. Both (A,A) and (B,B) are pure Nash equilibria. The first is Pareto superior, yet equilibrium conditions alone do not exclude the second. There is also a mixed equilibrium in which each chooses A with probability $3/7$: choosing A then pays $4(3/7)=12/7$, while B pays $3(4/7)=12/7$. That mixed equilibrium need not describe any actual standardization meeting. Reputation, coordination devices, conventions, learning, network effects, and institutions can matter for *equilibrium selection*; they do not follow automatically from Nash's existence theorem.

The prisoner's dilemma is another boundary: individual defection is a dominant best response and mutual defection is equilibrium, even though mutual cooperation gives each a higher payoff. Conversely, a cooperative agreement can be **self-enforcing** if repeated interaction supplies appropriate incentives; see [repeated games](repeated-games.md).

## 6. What equilibrium does and does not identify empirically

An econometrician observes choices, sometimes prices and payoffs, but generally not the complete feasible strategy sets, the privately known information, or the beliefs of all players. Many payoff specifications can rationalize the same observed equilibrium; multiple equilibria worsen this inverse problem. Structural models therefore require assumptions about demand, technology, information and equilibrium selection. Laboratory games can vary incentives and feedback more cleanly but may not transfer to high-stakes settings. Observing that an action is stable does not by itself establish that the participants were calculating a Nash equilibrium.

A comparative-static prediction—say that marginal-cost reduction raises Cournot output—depends on the explicit model and equilibrium being considered. If consumers learn, players repeatedly interact, or firms set prices instead of quantities, predicted results can change. Using equilibrium as a *disciplined conditional benchmark* is different from treating it as a universal behavioral law.

## 7. Extensions and conceptual boundaries

- [Subgame-perfect equilibrium](subgame-perfect-equilibrium.md) asks whether strategies remain rational in every proper subgame; plain Nash can sustain incredible off-path threats.
- [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md) gives type-specific optimal strategies when some payoffs or types are privately known.
- [Correlated equilibrium](correlated-equilibrium.md) permits a public or private mediator's recommendations under obedience constraints; it can support distributions unavailable under independent mixed strategies.
- [Mechanism design](mechanism-design.md) chooses the *rules* under which strategic behavior takes place, rather than taking rules as given.
- [Game theory](game-theory.md) covers broader representations including cooperative games and dynamic games.

## 8. Assessment, solutions, and failure checks

**Exercise 1.** In the Cournot example, suppose marginal cost becomes $c=40$. Find equilibrium output and price. **Solution:** replace 80 by $100-40=60$: each firm produces $60/3=20$, total 40, price 60, and profit $400$ per firm. Demand remains positive and the solution is interior.

**Exercise 2.** In the standards game, show that the mixed equilibrium is not efficient. **Solution:** the probability of coordinating on A is $9/49$ and on B $16/49$; expected individual payoff is $4(9/49)+3(16/49)=84/49=12/7$. Both pure coordination equilibria yield 3 or 4, which exceed $12/7$. Individual indifference does not imply collective efficiency.

**Failure check.** Do not infer that Nash predicts a unique outcome merely because the mathematical problem has a solution; or that the first-order condition alone establishes a global best response. Always verify action bounds, curvature, alternatives, and beliefs.

## Source-by-claim map and provenance

| Claim | Research route | Verification status |
|---|---|---|
| Finite mixed equilibrium exists | [Nash, “Equilibrium Points in N-Person Games” (1950), *PNAS*](https://doi.org/10.1073/pnas.36.1.48) | Original paper's bibliographic record and proof outline checked; complete independent proof review outstanding |
| Later fuller noncooperative formulation | Nash, “Non-Cooperative Games” (1951), *Annals of Mathematics* | Standard attribution; full primary-text audit outstanding |
| Nash's 1994 prize context | [Nobel Prize 1994](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) | Institutional source |
| Matching pennies, Cournot quantities and coordination numerics | Original synthetic textbook cases above | Independently recalculable, **not empirical estimates** |

**Editorial status:** substantively rewritten teaching article (8 November 2026). Mathematical examples are checked by the release script; neither every proof step nor empirical interpretation has undergone external expert review. The article is not a claim of scholarly certification.
