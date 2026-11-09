---
slug: semi-endogenous-growth
title: "Semi-endogenous growth and the scale-effects critique"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Semi-endogenous growth and the scale-effects critique

## Definition and the distinction at issue

**Semi-endogenous growth** describes an R&D-driven framework in which research decisions affect the level and transition path of technology but, under a standard balanced-growth specification, permanent long-run *growth rates* depend on the growth of research inputs rather than their levels. The term does not mean that innovation is automatic or economically irrelevant. People choose whether to conduct research, and policy can substantially alter productivity, welfare, and transitional growth. The key distinction is between a permanent **level** effect and a permanent **growth-rate** effect.

First-generation endogenous growth models sometimes predict that a larger permanent pool of researchers generates a permanently higher per-capita growth rate. Jones (1995) challenged this scale implication by comparing rising R&D employment with relatively stable trend productivity growth in industrialized economies. Semi-endogenous models relax assumptions about how easily existing knowledge produces additional knowledge. They remain simplifications, not a universal explanation for every observed growth episode. See [stock of knowledge](stock-of-knowledge.md), [non-rival ideas](non-rival-ideas.md), and the [2018 Nobel chapter](../chapters/2018.md).

## Research law and step-by-step balanced-growth derivation

Let $A(t)>0$ be a technology index and $L_A(t)>0$ research labor. For $\chi>0$, $\lambda>0$, and $0\leq\phi<1$, assume the stylized research-production law

$$
\dot A=\chi L_A^\lambda A^\phi.
$$

The assumption $\phi<1$ means that, holding research labor fixed, proportional idea growth declines as $A$ increases. Dividing by $A$ gives $g_A=\chi L_A^\lambda A^{\phi-1}$. Take logarithms and differentiate with respect to time:

$$
\frac{\dot g_A}{g_A}=\lambda g_{L_A}-(1-\phi)g_A.
$$

Here $g_{L_A}=\dot L_A/L_A$. On a balanced-growth path with constant positive $g_A$ and steady research-labor growth $g_{L_A}=n>0$, the left side vanishes. Therefore

$$
0=\lambda n-(1-\phi)g_A,
\qquad g_A^*=\frac{\lambda n}{1-\phi}.
$$

This expression is a conditional result. It presumes an interior research sector, a fixed fraction of labor allocated to research, no extra depreciation term, a sustained growth rate of researchers, and that the same idea index enters final-goods production over time. It does not automatically give a formula for observed **GDP per capita** growth without a production and population accounting system.

If the *level* of $L_A$ rises permanently but its growth rate $n$ remains unchanged, $g_A$ initially increases, then returns toward the same balanced-growth rate as $A$ catches up. By contrast a sustained increase in $n$, or in parameters affecting the denominator, changes the balanced-growth rate under this specified model.

## Solved example 1: population growth sustains idea growth

Set $\lambda=1$, $\phi=1/2$, and research-labor growth $n=0.02$ annually. The model predicts $g_A^*=0.02/(1-0.5)=0.04$, or 4% long-run idea growth per year. The number does not reflect any country's measured growth. If $n$ fell from 2% to 1% while parameters stayed fixed, the implied balanced-growth rate would fall from 4% to 2%, following a transition rather than instantly jumping to a new stable path.

## Solved example 2: research employment level versus its growth

Suppose initially $\chi=0.01$, $L_A=100$, $A=10000$, $\lambda=1$, $\phi=1/2$. The current idea-growth rate is $g_A=0.01(100)/100=0.01$, or 1%. Doubling research employment instantly to 200 while holding the knowledge stock fixed makes the *instantaneous* rate 2%. But if researcher labor thereafter stops growing, the higher discovery flow grows $A$ and progressively reduces $g_A=\chi L_A/\sqrt A$. Without continuing growth in $L_A$, the model does not support a constant 2% rate forever. The distinction between the one-time boost and the asymptotic rate is essential.

## A boundary case and why it matters

If $\phi=1$, the formula $g_A^*=\lambda n/(1-\phi)$ is undefined. This is not a mathematical accident: the assumption producing the semi-endogenous balanced-growth solution has been removed. When $\phi=1$ and researcher employment is constant, $g_A=\chi L_A^\lambda$ remains constant and depends on the **level** of research input. The model has a different long-run structure. Likewise, if research productivity depends on the difficulty of new problems, scarcity of complementary data, or cross-field interactions, a one-parameter $\phi$ may be too coarse to capture relevant returns.

If $n=0$ with $\phi<1$, the constant-positive-growth balanced solution implies $g_A^*=0$. This does not mean ideas stop being invented. The stock may continue to increase while its **percentage** growth gradually approaches zero. A model can exhibit ongoing invention and diminishing proportional growth at the same time.

## Transitions are economically relevant, not an afterthought

A permanent upward shift in research effort changes the entire path of future technology even if the asymptotic growth rate returns to its previous value. That persistent level gain can accumulate into large welfare benefits, particularly when ideas diffuse across sectors. Conversely, if policy reduces researcher labor for many years, the lost knowledge stock may take a long time to rebuild. A researcher assessing policy should distinguish the short-run growth response, the long-run growth-rate response, and the eventual technology-level difference.

## Evidence, observational challenges and welfare

Testing scale effects requires consistent measures of researcher labor, research quality, effective idea output, and long-run productivity. Research headcount can increase because more tasks are measured as R&D, while innovation quality and difficulty change. Patents are not a homogeneous quantity. Aggregate productivity responds to capital, labor quality, utilization, regulation, sector mix, and measurement; a stable observed growth rate does not uniquely prove a particular $\phi$. Jones's critique is about empirical fit of a class of models, not a theorem ruling out all sustained policy effects on growth.

Historical growth comparisons must also account for diffusion across countries, cross-border research, population aging, and changing educational composition. A rich economy may draw heavily on ideas invented abroad. Its domestic R&D labor force is therefore a poor standalone measure of access to the global knowledge frontier. Short policy evaluations may capture a transition but not the distant balanced-growth outcome; claims of permanent effects require especially careful identification.

For policy, a temporary research subsidy might generate permanent changes in the level of $A$ even if it leaves the long-run growth rate unchanged. Social benefits from that shift can be large. However, public support can crowd out private finance, bid up scarce scientific wages, or direct activity toward easily patented outputs rather than valuable knowledge. Incidence and financing costs must be part of welfare analysis, along with effects on follow-on innovation and diffusion.

## Source and attribution ledger

- [Jones (1995), *R&D-Based Models of Economic Growth*](https://doi.org/10.1086/262002): the scale-effects critique and a modified research-growth model.
- [Jones (1995), *Time Series Tests of Endogenous Growth Models*](https://doi.org/10.2307/2118448): empirical restrictions imposed on some endogenous-growth predictions by time-series behavior.
- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): earlier incentive-based design-creation model and its different equilibrium assumptions.

## Assessment with complete solutions

**Exercise 1.** Under $\lambda=0.75$, $\phi=0.5$, and $n=0.01$, calculate balanced idea growth. **Solution:** $g_A^*=0.75\times0.01/(1-0.5)=0.015$, or 1.5%.

**Exercise 2.** With $\lambda=1$, $\phi=0.25$ and $n=0.03$, what is $g_A^*$? **Solution:** $0.03/0.75=0.04$, or 4%.

**Exercise 3.** Why does a research-labor subsidy not necessarily raise the long-run rate in this benchmark? **Solution:** it may increase $L_A$ once, causing transitional faster discovery, while leaving $g_{L_A}=n$ and the asymptotic expression unchanged. Different mechanisms or policies could change the conclusion.

## Editorial provenance

This is an **unreviewed teaching manuscript**. The researcher-production law and numerical cases illustrate theoretical possibilities; no estimates, cross-country policy counterfactuals, or replications of Jones's empirical analyses are claimed.
