---
slug: path-dependence
title: "Path dependence: historical sequences and increasing returns"
status: substantive-first-pass-unreviewed
revision: v5.2
related_prize_years: [1993, 2025]
---

# Path dependence: historical sequences and increasing returns

## Definition, and what it does not imply

A process is **path dependent** when its future feasible choices, incentives or outcomes depend materially on the sequence of past events rather than only on a few timeless fundamentals. Early adoption may create experience, network compatibility, skills or infrastructure that change later returns to alternatives. W. Brian Arthur's 1989 analysis of competing technologies formalized conditions under which increasing returns can make early random events decisive in technology adoption. Douglass North examined institutional inheritance and its role in economic change. See [institutions](institutions.md), [historical reversal of fortune](historical-reversal-of-fortune.md), [core-periphery instability](core-periphery-instability.md) and the [1993 chapter](../chapters/1993.md).

Path dependence is not the trivial observation that yesterday occurred before today. It requires a mechanism through which past decisions change the payoff or opportunity structure of current choices. Nor does persistence necessarily prove inefficiency. A standard may persist because it remains useful, because conversion costs are large, or because users rationally coordinate on it; one cannot infer that some abandoned alternative would have made everyone better off. Historical claims about the efficiency of particular keyboard layouts or network standards remain separate empirical questions.

## A simple model of adoption complementarities

Suppose each adopter chooses technology A or B. Let the payoff from adopting A be $u_A=v_A+\alpha n_A$ and the payoff from B be $u_B=v_B+\alpha n_B$, where $n_j$ is the installed base already using technology $j$ and $\alpha>0$ measures network or learning effects. A new user prefers A exactly when

$$
u_A-u_B=(v_A-v_B)+\alpha(n_A-n_B)>0.
$$

The private value components $v_A,v_B$ need not reflect total social value; network benefits may extend to existing users. For equal intrinsic values, a small lead in the installed base makes the leader more attractive, creating positive feedback. If switching is costly, the dynamics can persist even after intrinsic performance changes. The model deliberately abstracts from compatibility converters, multi-homing, strategic pricing, capacity and changing product quality.

## Worked example 1: early advantage and later lock-in

Set $v_A=8$, $v_B=9$, and $\alpha=0.5$. Technology B is intrinsically better for a new solitary user by one unit. Suppose previous adoption has produced $n_A=10$ and $n_B=2$. Then $u_A=8+5=13$ and $u_B=9+1=10$, so a new user chooses A despite B's higher isolated value. The installed-base advantage more than offsets the intrinsic difference. By the inequality, B would be privately preferred only if $n_A-n_B<2$ with these parameters. Observed selection of A therefore does not reveal which technology would maximize welfare under a coordinated switch.

Suppose a compatibility bridge lets B adopters access 60% of A's existing network while keeping access to their own network. Its payoff might become $u_B=9+0.5(n_B+0.6n_A)=9+0.5(8)=13$, tying A in this teaching example. A conversion technology changes the effective network externality and may dissolve a previously stable adoption pattern. Whether it should be subsidized depends on investment cost and benefits to all users, not just a technical measure of quality.

## Reinforcement and stochastic early events

A transparent mathematical analogy is a two-color Pólya urn. Start with $a$ red and $b$ blue balls. Each draw returns the chosen ball and adds another of the same color. The chance that the next draw is red is the current red share $s_t=(a+R_t)/(a+b+t)$, where $R_t$ counts red draws so far. Conditional on current information, the next share's expected value equals the current share:

$$
E[s_{t+1}\mid s_t]=s_t.
$$

This martingale relationship means there is no deterministic drift toward one color in expected share, but early random draws change subsequent probabilities and can lead to different long-run shares. The urn is an illustrative reinforcement process; actual technology competition often has more complicated learning functions and firm strategies. Increasing returns can produce lock-in in certain models, but the urn's long-run outcome need not be a single universal winner.

## Worked example 2: an early sequence matters

Start with one red and one blue ball. If the first draw is red, the state becomes two red and one blue, so the next red probability is $2/3$. If the first draw is blue instead, the next red probability is $1/3$. Nothing about the initial technology quality changed; the sequence altered conditional chances. The unconditional chance of a red second draw remains $\frac12(2/3)+\frac12(1/3)=1/2$, illustrating why path dependence can coexist with symmetric ex ante expectations. Different realized histories can nevertheless yield markedly different later adoption profiles.

Economic settings add deliberate rather than random behavior. A worker may train in a local industry because nearby employers use a specific skill; firms may hire locally because workers have that skill. Roads, professional networks and regulators can reinforce the specialization. Reversal becomes costly as expertise and capital become specific to the existing system. But declining technologies can still be displaced when a new option offers sufficiently higher gains or when institutional arrangements support coordinated transition.

## Empirical detection and counterfactuals

A plausible empirical design identifies a genuinely early and plausibly exogenous event, a later outcome, and a persistent channel between them. Historical accidents, policy assignments or sudden market-access changes can sometimes help, but the exclusion assumption must be defended. Spatial persistence after a shock might simply reflect fixed geographic advantages. A technology's long adoption history might reflect continuing superior quality rather than self-reinforcing adoption. Tracing skills, network connections or switching costs can distinguish these alternatives.

To call persistence inefficient one must compare an actual path with a feasible coordinated alternative, including switching costs and the redistribution of benefits. Demonstrating that an alternative machine is faster in laboratory conditions does not prove it would be superior after accounting for complementary investments and transition. Claims about standards should distinguish static technical efficiency from dynamic welfare, learning spillovers and future innovation opportunities.

## Institutions, distribution and policy

Path-dependent arrangements often allocate rents. Incumbents may favor compatibility requirements that protect their networks; late entrants may seek open interfaces. A standard can lower transaction costs for most users while excluding groups that lacked initial access. Government attempts to correct lock-in may generate their own path dependence if subsidies favor politically connected suppliers. Policies that support portability, interoperability, retraining or common standards can sometimes lower switching costs, but may also suppress useful diversity or expose security risks.

Failure cases include using path dependence as a catch-all explanation for a persistent outcome, inferring inefficiency from initial randomness alone, and ignoring the possibility of multi-homing and technological compatibility. A rigorous claim states the positive feedback, the historical event, the counterfactual and the observable mechanism that keeps the process on its trajectory.

## Source-to-claim map

- [Arthur (1989), *Competing Technologies, Increasing Returns, and Lock-In by Historical Events*](https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html): foundational formal research and its scope.
- [North, *Institutions, Institutional Change and Economic Performance* (1990)](https://doi.org/10.1017/CBO9780511808678): institutional inheritance and historical change.
- [SFI Press discussion of Arthur's paper](https://www.sfipress.org/67-arthur-1989): interpretive secondary context, not a substitute for original analysis.

## Exercises and solutions

**Exercise 1.** With $v_A=6,v_B=8,\alpha=1$, $n_A=5,n_B=1$, which is preferred? **Solution:** $u_A=11$ and $u_B=9$, so A despite lower intrinsic value.

**Exercise 2.** A one-red, one-blue urn records blue as first draw. What is the red chance next? **Solution:** $1/3$, because one red and two blue remain in the reinforced urn.

**Exercise 3.** Does evidence that a network standard persists for decades establish inefficient lock-in? **Solution:** No. Quality, compatibility, conversion costs and counterfactual coordinated welfare must be evaluated before calling persistence inefficient.

## Editorial status and provenance

**Version 5.2, unreviewed teaching manuscript (9 November 2026).** All numerical examples are hypothetical teaching constructions, not measured historical observations or results replicated from the cited publications. References support the research question and attribution; checking publisher records is not a full paper audit. Independent scholarly, historical-data and mathematical review is required before treating this article as authoritative.
