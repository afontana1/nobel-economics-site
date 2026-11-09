---
slug: equilibrium-selection
title: "Equilibrium selection: payoff, risk and learning"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [1994, 2005]
---

# Equilibrium selection: payoff, risk and learning

## Why selecting among equilibria is a separate problem

A Nash equilibrium is a strategy profile in which no one can benefit from deviating alone. Many environments have several such profiles. **Equilibrium selection** studies what additional information or reasoning could predict which stable pattern emerges. A theory of selection may emphasize payoff dominance, risk dominance, focal meanings, historical path dependence, communication, adaptive learning or small strategic uncertainty. No single one of these criteria follows logically from the definition of Nash equilibrium. See [multiple equilibria](multiple-equilibria.md), [focal points](focal-points.md), and the [1994 chapter](../chapters/1994.md).

Harsanyi and Selten developed a systematic equilibrium-selection program, including payoff and risk considerations. Schelling highlighted how socially salient labels might coordinate expectations. Later work on global games and learning studies how small information differences or noisy best responses influence selection. These approaches make distinct assumptions and sometimes produce conflicting predictions. Treating 'the equilibrium' as a number without specifying the selection mechanism is particularly risky in bank runs, network adoption and standard-setting.

## A two-player coordination model

Players choose $A$ or $B$, with identical payoffs to both: $(A,A)$ yields 4; $(B,B)$ yields 2; $A$ against $B$ gives the $A$-chooser $-2$ and the $B$-chooser 0. In the transpose mismatch the analogous payoffs apply. Both $(A,A)$ and $(B,B)$ are strict pure Nash equilibria. If a player believes the other chooses $A$ with probability $p$, expected payoffs are

$$
U(A\mid p)=4p-2(1-p)=6p-2,\qquad U(B\mid p)=2(1-p).
$$

Thus $A$ is a best response if $6p-2\ge2-2p$, or $p\ge 1/2$. Both strategies have equal expected return at $p=1/2$. The mixed equilibrium has each choosing $A$ with probability $1/2$. Here $A$ is **payoff dominant**: both people receive more at $(A,A)$ than at $(B,B)$. Yet a player uncertain about others' moves need not choose it, because deviating to $A$ against $B$ causes a loss. The threshold, rather than the largest diagonal payoff alone, describes the strategic risk.

## Solved example 1: risk dominance can oppose payoff dominance

Change only the mismatch penalty so choosing $A$ against $B$ yields $-8$, while choosing $B$ against $A$ still gives 0. Then

$$
U(A\mid p)=4p-8(1-p)=12p-8,\qquad U(B\mid p)=2(1-p).
$$

The indifference probability becomes $12p-8=2-2p$, so $p=10/14=5/7\approx0.7143$. A decision maker who regards the opponent's behavior as equally likely $A$ or $B$ chooses $B$, not $A$. The loss from mistakenly playing $A$ against $B$ is now especially severe. In this symmetric two-by-two coordination example, the larger basin of best-response attraction favors $(B,B)$; it is risk dominant, even though $(A,A)$ remains payoff dominant. This is an illustration of a model-based criterion, not proof that a real industry will choose the inferior standard.

## Solved example 2: the effect of an institution

Suppose a credible public commitment means each player assigns probability $p=0.8$ to the other choosing $A$ in the modified game. Expected payoff from $A$ is $12(0.8)-8=1.6$; from $B$ it is $2(0.2)=0.4$. Choosing $A$ is then optimal. If the announcement does not change beliefs and $p$ stays at $0.5$, choosing $B$ yields 1 and $A$ yields $-2$. The numerical difference makes clear that publicity is useful only insofar as it changes common expectations or actual incentives. A coordination campaign lacking a credible adoption mechanism may be irrelevant.

## Three selection approaches and their boundaries

**Risk dominance** asks which equilibrium is safer against strategic uncertainty under a specified loss comparison. It works cleanly in some two-by-two games but does not supply universal rankings for complicated games. **Evolutionary or adaptive learning** instead models how repeated updates, experimentation and occasional mistakes shift the distribution of play. Its predictions depend on revision frequency, population structure and transition probabilities. **Refinement** approaches such as subgame perfection and trembling-hand perfection discard equilibria that depend on noncredible threats or fragile zero-probability assumptions, but they rarely guarantee a single outcome in every coordination problem.

A mechanism can also create a focal choice: default settings, public symbols, naming conventions and published protocols make one action easier to imagine as the shared solution. Focality is inherently contextual. If participants interpret a signal differently or face distributional conflicts, the same communication can intensify disagreement. A selection model must therefore specify beliefs, the channel through which those beliefs change, and whether the proposed equilibrium is still incentive compatible.

## Counterexample: multiple equilibria do not imply paralysis

Two compatible technical standards may both be Nash equilibria, yet an industry can coordinate through backward compatibility, gradual migration or explicit contract. Conversely, a unique static equilibrium may be poor at predicting a rapidly changing system if beliefs adjust slowly, firms are financially constrained or payoffs are mismeasured. Selection is an empirical prediction problem, not a synonym for Nash-existence theory. No observable action data identify underlying beliefs without additional restrictions or elicitation.

## Measurement and research design

Laboratory coordination games can randomize payoff matrices and communication rules, then measure which equilibrium emerges and how long convergence takes. Because observations are often repeated, researchers must separate learning from persistent player heterogeneity and experimental demand effects. Field work on platform adoption faces network externalities and changing participant composition. Early adoption may correlate with later dominance without a clean causal effect because product quality, sponsorship and regulation are confounded. Robustness across information treatments is essential before attributing selection to a focal cue.

Distributionally, payoff dominance may still favor one group and burden another when payoffs are asymmetric. Risk-dominant arrangements can perpetuate inefficient lock-in. Policies aimed at coordinating agents should evaluate transitional costs, commitment credibility and potential holdouts, rather than simply selecting a preferred theoretical profile.

## Source-to-claim map

- [Harsanyi and Selten (1988), *A General Theory of Equilibrium Selection in Games*](https://mitpress.mit.edu/9780262081733/a-general-theory-of-equilibrium-selection-in-games/): systematic equilibrium-selection program.
- [Schelling (1960), *The Strategy of Conflict*](https://books.google.com/books?id=fkxixT_A7_UC): social coordination and salient expectations.
- [Holt and Roth (2004), *The Nash Equilibrium: A Perspective*](https://doi.org/10.1073/pnas.0308738101): broader context on equilibrium prediction and laboratory results.

## Exercises and solutions

**Exercise 1.** In the initial game, compute the mixed indifference belief. **Solution:** $6p-2=2-2p$ gives $p=1/2$.

**Exercise 2.** In the modified game, is $(A,A)$ still a Nash equilibrium? **Solution:** Yes: against opponent $A$, $A$ gives 4 versus $B$ giving 0.

**Exercise 3.** Why might the payoff-dominant equilibrium not be observed? **Solution:** Large off-diagonal losses, expectations, lack of common communication, or learning dynamics can favor another equilibrium; payoff ranking alone does not fix beliefs.

## The selection claim must be falsifiable

When a researcher claims that a convention emerged because it was risk dominant, the claim needs a measurable prediction. One can elicit beliefs before players act, perturb the cost of mismatching, and compare how often the safer equilibrium is selected. The competing salience explanation predicts a different reaction when a label or public landmark changes but payoffs remain fixed. An experiment changing both the label and the mismatch payoff at once cannot separately identify the mechanisms. In organizations, managers may intentionally alter coordination risks by subsidizing experimentation, guaranteeing backward compatibility or committing to a common deadline. These interventions change the game and should not be confused with simply changing how its pre-existing equilibria are labeled.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Matrices are teaching constructions; the values and threshold computations require no empirical calibration. Source literature is broader than the simplified risk-dominance illustration.
