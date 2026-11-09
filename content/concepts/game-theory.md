---
slug: game-theory
title: "Game theory"
status: deep-revision-unreviewed
related_prize_years: [1994, 2005, 2007, 2012, 2020]
last_revised: 2026-11-08
---

# Game theory: formal strategic interdependence in economics

## 1. A model of decisions that depend on other decisions

**Game theory** studies how decision-makers behave when what one agent receives depends on the choices of others. Its unit of analysis is a specified **game**, not an unqualified claim that every interaction is competitive. Some games contain conflicts of interest; others permit cooperation, coordination, bargaining, or common-gain outcomes. The mathematics can represent individuals, firms, governments, social groups or algorithmic agents, but a rigorous application must identify whose objectives are modeled and which actions are feasible.

An economic game should answer five questions before any solution is proposed: **Who moves? What can each player choose? Who knows what, and when? How do combinations of actions affect payoffs? What are the rules and institutions that constrain behavior?** A prediction based on an incomplete answer may be meaningless. For example, a pricing game has different incentives if firms observe rival prices before choosing, if prices are simultaneous, or if firms repeatedly meet with a threat of future reprisal.

Formal game theory grew from several strands. Cournot's duopoly model anticipated best-response reasoning; von Neumann's work on zero-sum games and his book with Morgenstern developed a general mathematical framework; Nash defined a general noncooperative equilibrium; Harsanyi modeled hidden types; Selten refined sequential rationality. Later research developed repeated games, information economics, mechanism design, matching, bargaining, auction theory and cooperative coalition formation. The Nobel chapters for [1994](../chapters/1994.md), [2005](../chapters/2005.md), [2007](../chapters/2007.md), [2012](../chapters/2012.md) and [2020](../chapters/2020.md) illustrate distinct research programs rather than one universal theorem.

## 2. Three basic representations

**Normal form:** players $i\in N$ simultaneously choose $s_i\in S_i$, or choose strategies without observing opponents' current actions. Each has payoff $u_i(s_1,\ldots,s_n)$. A [Nash equilibrium](nash-equilibrium.md) is a profile of mutual best responses:

$$
u_i(s_i^*,s_{-i}^*)\geq u_i(s_i,s_{-i}^*)\quad\forall i,\forall s_i\in S_i.
$$

**Extensive form:** the game is represented as a tree of histories and decision nodes, with information sets describing what players can distinguish. Strategies prescribe moves at *all* histories where a player may act, including ones not reached in equilibrium. [Subgame-perfect equilibrium](subgame-perfect-equilibrium.md) and sequential refinements ask for appropriate rationality after possible histories.

**Bayesian form:** Nature selects types (for example, a bidder's valuation), each player observes specified information, and strategies map private types into actions. A [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md) requires type-dependent expected-utility maximization. These representations are not mutually exclusive: an extensive-form game can contain incomplete information and therefore require Bayesian beliefs at information sets.

Games also differ between **noncooperative** analysis, which specifies individual strategies and deviations under given rules, and **cooperative** analysis, which asks about coalitions, feasible value allocation and stability of group agreements. A *cooperative game* is not simply a noncooperative game with friendly players; the feasible commitments and solution objects differ.

## 3. Solved example A: dominance and the prisoner's dilemma

Consider the stage-game payoff table below, where the first number is row's payoff and the second is column's:

| Row / Column | Cooperate | Defect |
|---|---:|---:|
| Cooperate | (3,3) | (0,5) |
| Defect | (5,0) | (1,1) |

For each player, Defect strictly dominates Cooperate: if the other cooperates, defection gives 5 instead of 3; if the other defects, it gives 1 instead of 0. Hence (Defect, Defect) is the **unique Nash equilibrium**, with payoff (1,1). Yet (Cooperate, Cooperate) gives each player 3, so the unique equilibrium is Pareto dominated. This is why an equilibrium concept is not a welfare theorem.

A strict dominant strategy remains optimal independent of what the other player does, whereas Nash equilibrium generally requires only a best response **to the particular equilibrium behavior**. In games without dominant strategies, calculating one player's best response while ignoring the rivals' incentives can produce inconsistent proposals.

Now repeat the same game indefinitely with public monitoring and discount factor $\delta$. If both players use grim-trigger strategies, cooperation is an equilibrium path when $\delta\geq1/2$ as shown in [repeated games](repeated-games.md). The change in outcome is due to a *change in the game*—a longer horizon and history-dependent strategies—not a contradiction of the single-game equilibrium result.

## 4. Solved example B: strategic substitutes in a quantity game

Suppose two identical producers face inverse demand $P=100-q_1-q_2$ and constant marginal cost 20. Each producer's payoff is $\pi_i=(80-q_i-q_j)q_i$. The best-response function is

$$
q_i=\max\{0,(80-q_j)/2\}.
$$

Because the best response slopes downward with rival quantity, quantities are **strategic substitutes** in this model: when a rival supplies more, my optimal supply falls. Solving the two interior first-order conditions gives $q_1=q_2=80/3$. Market price is $140/3$ and profit is $6400/9$ per firm. The quantity calculation does not require firms to explicitly speak or coordinate. Contrast [Cournot in the Nash article](nash-equilibrium.md) with the leader/follower sequence in [subgame perfection](subgame-perfect-equilibrium.md), where observability and commitment change the solution.

Strategic complementarity is different: in a standard coordination game, a rival choosing standard A may make choosing A more attractive for me. Many models—technology adoption, financial networks, tax competition, research races—depend on whether actions reinforce or offset one another. Neither category establishes a universal market outcome without the full payoff specification.

## 5. The difference between Nash, dominance, equilibrium selection and welfare

A solution concept is a filter over strategy profiles, not a comprehensive forecast. Strict dominance is a strong exclusion criterion. Nash equilibrium enforces consistency of unilateral best responses. Subgame perfection tests credible dynamic strategies. Bayesian equilibrium enforces best responses conditional on private information; correlated equilibrium enforces obedience to signals from a mediator. Bargaining solutions and cooperative cores address different collective decision objects.

Multiple equilibria create a **selection** question. If two firms can coordinate on either of two incompatible technological standards, each can have an incentive to use the standard it expects the other to choose. Game theory shows which expectations are self-consistent, but history, institutions, communication and policy may decide the actual choice. A mathematically attractive equilibrium may be unreachable when players cannot coordinate or learn its requirements.

An equilibrium also need not maximize **total surplus**. In monopoly and oligopoly, privately optimal markups may create deadweight loss. In collusive repeated games, privately stable high prices can reduce consumer welfare. Conversely, an appropriately designed rule can make individually optimal reporting support an efficient allocation under strong assumptions: see [VCG](vcg-mechanism.md), a result of [mechanism design](mechanism-design.md). Such results are conditional on how payments, feasibility and information are modeled.

## 6. Information, commitments and beliefs

Players may lack information about rival costs, preferences, signal accuracy or even available actions. If the private variables are modeled as types, Bayesian best-response conditions are needed. In sequential games, it also matters which histories players can observe and what they believe after unexpected moves. Off-path beliefs can support implausible threats unless the equilibrium refinement restricts them.

Contracts, property rights, repeated relationships, public announcements, credible penalties and market rules change payoffs and feasible actions. **Commitment** is useful only if an agent cannot profitably renege when the later decision arrives. Mere public promises do not necessarily do this. Game theory is most useful when it asks *which mechanism makes a claimed threat or promise incentive compatible?*, rather than simply saying players interact strategically.

## 7. How an empirical economist uses and tests a game

The empirical task is not just to place labels on participants. Analysts need data on actions and outcomes, a credible measurement strategy for payoffs and information, and a way to distinguish alternative models. If competing firms set similar prices, this could reflect tacit collusion, common production costs, shared demand shocks or regulatory price floors. Observed outcomes rarely reveal which mechanism operated without further assumptions or variation.

Laboratory studies can assign payoffs and information experimentally and test whether players learn, reason backward or use type-contingent strategies. Field experiments can change information or rules but may not identify every unobserved expectation. Structural economic models impose equilibrium restrictions to infer demand or types from observations; such conclusions depend on the chosen equilibrium, functional forms and exclusion restrictions. Predictive success across policy regimes is a stronger test than fitting one historical game.

Political, social and labor applications add ethical stakes. A stable bargain may allocate power unfairly; designing a profitable auction may leave vulnerable groups excluded; using equilibrium only as a standard of **consistency** avoids equating self-interest with social desirability. Policy advice needs welfare measures, distributional impacts, legal constraints, dynamics and empirical evidence.

## 8. Practice problems and solutions

**Problem 1.** In the prisoner's dilemma, change the payoff for mutual defection from (1,1) to ($-1,-1$), leaving all other payoffs fixed. Is Defect still strictly dominant? **Solution:** against cooperation, Defect gives 5 rather than 3; against defection, Defect now gives $-1$ rather than Cooperate's 0. There is no dominant strategy. The earlier unique-equilibrium proof no longer applies. Check new best responses before naming any equilibrium.

**Problem 2.** In the Cournot game, suppose the opponent produces 20. Find your best response and profit. **Solution:** $q_i=(80-20)/2=30$. Price is $100-20-30=50$; margin is $50-20=30$, so profit is 900. At that opponent quantity, choosing $q_i=80/3$ instead is not optimal: the best response changed when the rival deviated.

**Problem 3.** Can a mechanism be efficient but not budget-balanced? **Solution:** yes. In the [VCG public-project example](vcg-mechanism.md), an efficient $100$ project gets selected because private benefits total 140, yet pivot payments total only 40. The efficiency claim and the financing constraint are logically distinct.

## Primary-source lineage and review boundaries

| Research claim | Reading route | Verification |
|---|---|---|
| Finite noncooperative equilibrium existence | [Nash (1950), *PNAS*](https://doi.org/10.1073/pnas.36.1.48) | Original research record and argument outline checked |
| Incomplete-information strategic modeling | [Harsanyi (1967), *Management Science*](https://doi.org/10.1287/mnsc.14.3.159) | Publisher metadata/abstract checked |
| Matching as a distinct market-design problem | [Gale and Shapley (1962)](https://doi.org/10.1080/00029890.1962.11989827) | Original-paper bibliographic record checked |
| Prisoner's dilemma and duopoly examples | Explicit classroom models above | Recalculated, not historical empirical results |

**Editorial status:** substantial, unreviewed concept article, 8 November 2026. No single page can exhaust game theory; use the interconnected specialist articles and Nobel chapters. Full original-paper proof checks and independent academic review remain open.
