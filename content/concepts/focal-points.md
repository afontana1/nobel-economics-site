---
slug: focal-points
title: "Focal points: salience in coordination games"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2005, 1994]
---

# Focal points: salience in coordination games

## Definition and research origin

A **focal point** is an option whose prominence makes it easier for people to coordinate expectations when many strategies could support an equilibrium. Thomas Schelling's 1960 work on tacit bargaining made this kind of salience central to the analysis of coordination. A focal point can be a familiar meeting place, a customary price quotation, a default technology or a publicly recognized number. It is not necessarily the option with greatest payoffs, nor is focality itself a theorem ensuring success. The [2005 Nobel chapter](../chapters/2005.md), [equilibrium selection](equilibrium-selection.md), and [common knowledge](common-knowledge.md) give related perspectives.

Focality depends on participants' shared culture, setting and inferences about each other. A visible label matters only if people expect others to notice and interpret it similarly. This is distinct from a binding commitment, where deviating is costly, and from correlated equilibrium, where a private device conditions players' information on specific recommendations. Real institutions may combine all three features but analytical distinctions remain necessary.

## Minimal matching game

Imagine two participants must independently select one of three meeting locations, $A$, $B$ or $C$. If they match, each obtains 10; otherwise each gets 0. Every matching pair is a pure-strategy Nash equilibrium, and no location is preferred in the material payoff matrix. A symmetric mixed strategy with probability $1/3$ on each location is also an equilibrium. Under independent uniform choices the probability of a match is

$$
P(\text{match})=\sum_{j\in\{A,B,C\}}p_{1j}p_{2j}=3(1/3)^2=1/3.
$$

Expected payoff under uniform mixing is $10/3$. If both instead agree implicitly that $B$ is focal and choose it with certainty, each earns 10. The payoff matrix does not explain why $B$ is privileged. A historical custom or physical landmark supplies additional context not represented by the standard game.

## Solved example 1: the belief threshold for a conspicuous place

Suppose a person believes the other selects the conspicuous location $B$ with probability $0.6$, and divides the remaining probability equally between $A$ and $C$. Matching at $B$ gives expected payoff $10(0.6)=6$; choosing $A$ or $C$ gives $10(0.2)=2$. Therefore $B$ is the unique best response given those beliefs. This does not independently show how the other person's beliefs were generated. If the same person mistakenly assumes everyone else also uses a different landmark, coordination can still fail. In policy analysis, the required inference is about shared beliefs and observability, not the mere existence of a famous label.

## Solved example 2: salience can conflict with welfare

Now suppose matching at $A$ yields 12 each, matching at $B$ yields 7 each, and matching at $C$ yields 5 each, with zero for mismatches. All three diagonal profiles remain Nash equilibria because unilateral mismatch gives zero. If both regard $B$ as the traditional standard, they coordinate for 7 each despite leaving a potential gain of 5 each at $A$. A focal point can therefore stabilize an inefficient convention. That inefficiency is not a reason to suppress all focal conventions: without a shared signal, random dispersion might give even lower realized payoffs. The welfare comparison must specify a credible alternative selection process.

## A simple cognitive extension

To make the role of prominence explicit, suppose players attach a subjective probability $p_j$ to others choosing location $j$. Then expected payoff from $j$ is $v_jp_j$ where $v_j$ is the matching reward. Choosing a conspicuous label may increase $p_j$, but the model does not determine that probability. A behavioral or communication model must explain how shared cues create higher-order beliefs. The expression does, however, clarify the trade-off: an option with lower matching value can still be chosen if its coordination probability is sufficiently higher.

$$
EU(j)=v_jp_j,\qquad j^*\in\arg\max_j v_jp_j.
$$

For example, with $v_A=12$, $v_B=7$, $p_A=0.3$, and $p_B=0.7$, expected values are 3.6 and 4.9 respectively, so $B$ is optimal under these beliefs. The probabilities must be jointly feasible across alternatives; they cannot be assigned independently without summing to one. The calculation is a best-response illustration, not a universally accepted psychological theory of salience.

## When focal points fail

In multilingual negotiations, a symbol familiar to one group may be unknown to another. Multiple rival anchors may make beliefs diverge. A default standard may be technically incompatible with newer systems. A focal price can facilitate legitimate coordination, but among competitors some forms of coordination may raise antitrust concerns. Salience cannot substitute for a fair bargaining rule when participants disagree about who receives the benefits. And common publicity does not necessarily make a signal credible if agents doubt that others are paying attention.

Focal points are often identified only after outcomes are observed: researchers retrospectively call the chosen alternative obvious. That creates selection bias. A stronger test announces rival landmarks or labels before choices, randomizes features such as color or order, and records each participant's prediction of the other person's choice. Researchers can then separate direct individual attraction from inferred shared attraction. In online platforms, algorithmic default effects may mix genuine coordination with switching costs or unequal visibility.

## Institutional design and distribution

Public agencies can reduce avoidable uncertainty by publishing stable meeting protocols, emergency plans or interoperable standards. Yet overpromoting one standard can disadvantage users whose equipment or cultural context differs. A design evaluation should compare take-up, compliance costs, resilience when communication breaks down, and whether selected norms remain revisable. A familiar default may be a useful coordination device while still requiring democratic or contractual approval.

## Source-to-claim map

- [Schelling (1960), *The Strategy of Conflict*](https://books.google.com/books?id=fkxixT_A7_UC): original focal-point and tacit-coordination context.
- [Harsanyi and Selten (1988), *A General Theory of Equilibrium Selection in Games*](https://mitpress.mit.edu/9780262081733/a-general-theory-of-equilibrium-selection-in-games/): alternative formal selection project.
- [Holt and Roth (2004)](https://doi.org/10.1073/pnas.0308738101): experimental and conceptual limits of simple Nash predictions.

## Exercises and solutions

**Exercise 1.** Four equally likely meeting locations yield 8 upon matching. Find match probability and expected payoff. **Solution:** $4(1/4)^2=1/4$ and $8/4=2$.

**Exercise 2.** In the three-location game, if a public cue raises belief in $B$ from $1/3$ to $1/2$, what is expected payoff from $B$? **Solution:** $10/2=5$; rational choice also depends on competing beliefs.

**Exercise 3.** Why is an observed dominant standard not proof of focality? **Solution:** It may reflect quality advantages, switching costs, regulation, network effects, a binding contract, or information revealed during earlier adoption.

## Why the timing of the cue matters

Salience is often strongest before participants make commitments. After a majority have already installed one standard, subsequent choice may be dominated by switching costs and network compatibility rather than any initial focal effect. To study whether a public convention caused coordination, the analyst should ask whether the cue arrived before expectations were formed and whether participants could observe it simultaneously. Random assignment of labels in a laboratory isolates one mechanism; real-world changes to standards usually combine salience, financial incentives and technology quality. Such evidence can show that a cue matters without establishing a universal 'focality parameter' transferable to all games. The definition remains behavioral and context dependent.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Examples are invented coordination exercises. Empirical claims about particular defaults require field or experimental evidence not supplied here.
