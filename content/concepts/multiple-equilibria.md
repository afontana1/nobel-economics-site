---
slug: multiple-equilibria
title: "Multiple equilibria: expectations and self-fulfilling outcomes"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2022, 1994]
---

# Multiple equilibria: expectations and self-fulfilling outcomes

## What multiplicity establishes—and does not

A model has **multiple equilibria** if more than one feasible combination of decisions, beliefs and prices satisfies all the model's equilibrium conditions. Multiplicity is a mathematical property of a specified environment, not evidence that history is random or that real outcomes are equally likely. Bank-run models, network effects, coordination games and some macroeconomic policy problems display multiplicity because agents' optimal choices depend on expectations of other agents' choices. The [2022 Nobel chapter](../chapters/2022.md), [equilibrium selection](equilibrium-selection.md) and [focal points](focal-points.md) address different aspects of this idea.

There can also be more than one equilibrium for reasons unrelated to beliefs: nonconvex technologies, discontinuities or interactions across markets can produce multiple clearing allocations. Analysts must specify whether they are discussing pure versus mixed strategy, competitive versus strategic, or dynamic versus stationary equilibria. The word *multiple* alone cannot identify whether any particular outcome is socially inefficient.

## A baseline coordination game

Two depositors decide to wait ($W$) or withdraw ($R$) from a stylized institution. Assume the institution can serve everyone if both wait, but simultaneous withdrawals are costly. For each player, choose payoffs $u_i(W,W)=4$, $u_i(R,R)=1$, $u_i(R,W)=3$, and $u_i(W,R)=0$, with the symmetric interpretation for the other player. Waiting is a best response to waiting (4 rather than 3); withdrawing is a best response to withdrawing (1 rather than 0). Therefore both $(W,W)$ and $(R,R)$ are pure-strategy Nash equilibria. This toy payoff table is designed for teaching; it is not the full dynamic, sequential-service, liquidity and deposit-contract model of Diamond and Dybvig.

Let $p$ be a depositor's belief that the other waits. Then

$$
U(W\mid p)=4p+0(1-p)=4p,\qquad U(R\mid p)=3p+1(1-p)=1+2p.
$$

Waiting is optimal when $4p\ge1+2p$, i.e. $p\ge1/2$. A belief above one half supports waiting; a belief below one half supports withdrawing. Both can be internally consistent when everyone shares the same expectation. A mixed equilibrium at $p=1/2$ also exists. It is analytically incorrect to interpret the mixed probability as the observed frequency of runs without an additional learning or selection model.

## Solved example 1: expected payoff under different beliefs

If a depositor believes the other waits with probability $0.8$, the expected waiting payoff is 3.2 and withdrawing gives $1+1.6=2.6$; waiting is the better response. If $p=0.2$, waiting yields 0.8 and withdrawing yields 1.4; withdrawing is preferable. The exact same underlying fundamentals generate different optimal actions at different beliefs. However, beliefs must eventually be consistent with actual strategies in equilibrium. One person's arbitrary probability assessment is not itself a complete equilibrium.

## Solved example 2: a parameter that can remove multiplicity

Suppose deposit insurance or an institutionally credible liquidity guarantee raises the payoff of waiting when the other withdraws from 0 to 2, without affecting the other cells. Then $U(W\mid p)=4p+2(1-p)=2+2p$, while $U(R\mid p)=1+2p$. Waiting now strictly dominates withdrawing for all $p\in[0,1]$. The only equilibrium of this modified two-player payoff game is $(W,W)$. The guarantee is assumed costless and credible for the example; actual insurance policies can alter risk-taking incentives, public liabilities, funding capacity and incentives over time. The exercise demonstrates how changing strategic payoff relationships can eliminate one equilibrium in a *model*, not that any real guarantee must do so.

## Fixed-point perspective

In games, a Nash equilibrium is a fixed point of the best-response correspondence. In a simplified expectations model, let $x$ denote an aggregate choice and $B(x)$ the choice agents would make if they expected aggregate behavior $x$. Equilibria solve $x\in B(x)$, or $x=B(x)$ when a single-valued best response exists. Multiple intersections of this mapping with the 45-degree line represent self-consistent outcomes. Linearizing dynamics near an intersection can help discuss local stability, but an equilibrium's existence does not imply convergence under any particular updating rule.

$$
x^*\in B(x^*),\qquad \text{where }B\text{ is determined by payoffs and beliefs.}
$$

A model can have two equilibria and still exhibit one stable attractor, or multiple basins dependent on initial conditions. Selecting among equilibria is therefore additional theoretical work. The selection may be driven by public information, adaptive learning, private-signal noise, institutional defaults or explicitly stated historical initial conditions.

## Boundary cases and measurement

Multiplicity can disappear under altered timing. Sequential withdrawals with observable queue position can produce different incentives from simultaneous choices. If depositors receive private signals about fundamental asset quality, some global-game formulations select a more specific threshold behavior, though such results require their own information assumptions. Finite populations, heterogeneous risk preferences and real resource constraints can also alter existence and number of equilibria.

Empirically, observing two crises in different years does not prove multiplicity. Economic fundamentals may have changed; asset quality and expected policy intervention may differ. A stronger design combines independent measurements of underlying states, elicited beliefs and a structural model that can generate more than one equilibrium at fixed fundamentals. Even then, the equilibrium correspondence alone will not estimate the probability of a run. Policy evaluation should measure transition costs, risk-bearing capacity and heterogeneous effects on insured and uninsured claimants.

## Source-to-claim map

- [Diamond and Dybvig (1983), *Bank Runs, Deposit Insurance, and Liquidity*](https://doi.org/10.1086/261155): foundational deposit-contract and bank-run model; simplified payoffs above are not the paper's calibrated equilibrium.
- [Harsanyi and Selten (1988)](https://mitpress.mit.edu/9780262081733/a-general-theory-of-equilibrium-selection-in-games/): distinguishing equilibrium existence from selection.
- [2022 Nobel background](https://www.nobelprize.org/prizes/economic-sciences/2022/press-release/): institutional attribution for bank and financial-crisis scholarship.

## Exercises and solutions

**Exercise 1.** Calculate the indifference belief in the baseline game. **Solution:** $4p=1+2p$ gives $p=1/2$.

**Exercise 2.** After raising the waiting-against-withdrawal payoff to 2, is $(R,R)$ still an equilibrium? **Solution:** No. At $(R,R)$ either depositor would gain by waiting: 2 exceeds 1.

**Exercise 3.** Does observing a bank run prove there was an alternative no-run equilibrium? **Solution:** Not without identifying the relevant fundamentals, contract, timing and feasible alternative strategies; another model might yield a unique run equilibrium.

## Stationarity, welfare and coordination failures

A dynamic macroeconomic equilibrium may be a path for prices, stocks and expectations rather than a static pair of actions. Different self-fulfilling paths can exist even when an economy has a single deterministic steady state. Conversely, several steady states might not all be attainable under the transition constraints and equilibrium selection convention. Analysts should label precisely which object is multiple: current-period choices, long-run steady states, learning paths or rational-expectations solutions.

Welfare comparisons must also distinguish equilibrium payoffs from costs of moving between them. A deposit guarantee can improve confidence but require premiums, taxation, monitoring and a fiscal backstop. Even when it rules out the run equilibrium in a stylized contract game, it may affect risk choices before depositors make their withdrawal decisions. If these earlier responses are endogenous, the full policy model may exhibit new inefficiencies. A narrow equilibrium-counting exercise does not settle the optimal design of deposit insurance or prudential regulation.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Payoffs are invented and do not purport to reproduce original Diamond–Dybvig equations or real deposit data.
