---
slug: endogenous-growth
title: "Endogenous growth: accumulation, ideas and equilibrium incentives"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2018, 2025]
---

# Endogenous growth: accumulation, ideas and equilibrium incentives

**Definition.** Endogenous-growth theory explains sustained increases in productivity or output per person through decisions and incentives inside the model, rather than imposing an unexplained constant technology growth rate. Models differ in whether growth comes from reproducible capital, expanding product varieties, human capital, or quality-improving research. “Endogenous” does not mean growth is guaranteed, socially efficient, or unaffected by institutions. See [knowledge spillovers](knowledge-spillovers.md), [creative destruction](creative-destruction.md), [non-rival ideas](non-rival-ideas.md), and the [2018 Nobel chapter](../chapters/2018.md).

## 1. From diminishing returns to an AK benchmark

The simplest teaching model has output $Y=AK$ with $A>0$ constant and aggregate reproducible capital $K$. Households save a fixed fraction $s$ of output, while capital depreciates at rate $\delta$. Capital obeys

$$
\dot K=sAK-\delta K,\qquad \frac{\dot K}{K}=sA-\delta.
$$

With constant parameters, capital and output grow at a constant positive rate whenever $sA>\delta$. This contrasts with a standard Solow model where $Y=AK^{\alpha}L^{1-\alpha}$, $0<\alpha<1$, and diminishing capital returns imply a finite steady-state capital per worker absent technical progress. The AK form can be interpreted as an aggregate accumulation technology with spillovers offsetting private diminishing returns, but its policy implications depend on that interpretation.

## 2. Exact numerical example and model comparison

Set $s=.25$, $A=.40$ per year and $\delta=.05$. Then

$$
g_K=.25(.4)-.05=.05,
$$

so capital grows continuously at 5% in the constructed AK model; after 10 years, $K(10)/K(0)=e^{.5}\approx1.6487$. This is not a calibrated national growth forecast. Raising $s$ to $.30$ increases the continuous growth rate to 7%, whereas lowering $A$ to $.15$ makes it negative at $-.0125$. Such persistent sensitivity to saving is a distinctive AK implication and should not be casually transferred to an economy with diminishing returns or research-sector congestion.

The analogous Solow per-worker law is $\dot k=sAk^{\alpha}-(n+\delta)k$, with population growth $n$. Its steady state is

$$
k^*=\left(\frac{sA}{n+\delta}\right)^{1/(1-\alpha)}.
$$

Savings affects the long-run *level* of output per worker, but with no exogenous productivity advance the long-run growth rate per worker is zero. Observing higher savings alongside faster growth is therefore not sufficient to discriminate between these mechanisms, especially during transitions.

## 3. Nonrival ideas and market structure

The key innovation in the Romer tradition is that an idea can be used by many firms without being depleted. Research is costly once, but subsequent use may cost little. To finance creation, a firm may hold an intellectual-property right or earn temporary market power, creating a tension: marginal-cost pricing favors efficient dissemination while monopoly markups can reward innovation. A model of sustained idea accumulation often includes a knowledge-stock law

$$
\dot A=\delta_A L_R A^{\phi},
$$

where $L_R$ is research effort and $\phi$ characterizes how existing ideas help create new ones. With $\phi=1$ and a fixed research workforce, $\dot A/A=\delta_A L_R$; with $\phi<1$, the same formula does not deliver a constant positive per-capita growth rate under fixed $L_R$. The latter case connects to [semi-endogenous growth](semi-endogenous-growth.md). Neither equation alone specifies research wages, household preferences or monopoly pricing; equilibrium must be completed.

## 4. Private research decisions and social value

Research produces spillovers not captured by its sponsor, including better future methods and knowledge usable across sectors. Conversely, innovations can render prior private assets obsolete, creating business-stealing losses. The sign of the overall wedge between private and socially optimal innovation is an equilibrium question. A subsidy is not automatically optimal merely because some ideas spill over; the fiscal cost, duplication of research, monopoly rents and diffusion barriers also matter.

Policy examples include patent scope, publicly funded basic science, universities, education and market integration. Each changes a different constraint. A subsidy that rewards patent counts may create low-value patenting rather than useful knowledge, while stronger patent protection can impede downstream research. A welfare comparison needs research entry incentives, consumer surplus, knowledge dissemination and distributional effects.

## 5. Empirical research and identification limits

Growth accounting identifies a residual given a production function and measurement assumptions, not a direct count of ideas. Patent citations capture some innovation but vary in legal regimes and sector propensities; research spending records inputs, not quality. Country comparisons confound technology with institutions, resource endowments, conflict and macroeconomic policy. Researchers should distinguish balanced-growth predictions from finite historical transitions, productivity from welfare, and aggregate technological change from the distribution of gains.

A model that predicts a permanent growth effect of a saving subsidy can be inconsistent with models that predict only level effects. One must test the specific mechanism, not the broad label “endogenous growth.” Related mechanisms: [expanding-variety technology](expanding-variety-technology.md), [research appropriability](research-appropriability.md), [quality-step growth](quality-step-growth.md), and [institutional persistence](institutional-persistence.md).

## 6. Solved exercises

**A.** In the AK model $A=.3$, $s=.2$, $\delta=.04$. What is the continuous growth rate? **Solution:** $.2(.3)-.04=.02$, or 2% per year. Doubling capital does not reduce the percentage growth rate in this maintained technology.

**B.** With $A=.4$, $s=.25$, $\delta=.05$, how much higher is $K$ after five years? **Solution:** $K(5)=K(0)e^{.25}\approx1.2840K(0)$, approximately 28.4% higher.

**C.** What happens to knowledge growth with $\dot A=\delta_A L_RA^{.5}$ and constant $L_R$? **Solution:** $\dot A/A=\delta_A L_RA^{-.5}$ declines as $A$ grows. The equation alone does not imply a permanently constant positive knowledge-growth rate.

**D.** A country's patent count doubles. Has its productivity growth doubled? **Solution:** no; patents differ in value, coverage and economic use. The causal relationship requires an identification strategy and credible measures of economically useful innovation.

## 7. Sources and provenance

[Romer (1986)](https://doi.org/10.1086/261420) analyzes knowledge-related increasing returns and growth; [Romer (1990)](https://doi.org/10.1086/261725) models intentional research, nonrival ideas and monopolistic competition; [Aghion and Howitt (1992)](https://doi.org/10.2307/2951599) analyze quality-improving creative destruction. [The 2018 chapter](../chapters/2018.md) explains the Nobel contributions. This page separates the synthetic AK benchmark from those richer original research models. Full source-level proofs, empirical replications and welfare calibrations remain open.


## 8. A growth-policy counterexample and diagnostic tests

A permanent rise in the saving rate has different effects under AK and diminishing-returns technologies. Under the $AK$ example, raising $s$ from .25 to .30 changes $g$ permanently from .05 to .07. Under the Solow benchmark, raising $s$ instead changes the steady-state level $k^*$ without producing a permanent rise in per-worker growth in the absence of technical change. Thus a policy study that estimates a short-run investment boom cannot simply infer which long-run theory is true. One should estimate transitional dynamics, capital-output ratios and research activity and test whether long-run growth itself shifted after the transition.

The model also requires care about physical feasibility. If measured research productivity falls as the idea frontier expands, holding a fixed stock of researchers may deliver slowing idea growth, a semi-endogenous rather than first-generation Romer outcome. Conversely, network effects can amplify innovation diffusion even when new research becomes difficult. A well-specified model must say whether $A$ measures idea count, quality, technology access or aggregate efficiency; these measures have different aggregation properties. An empirical calibration should also distinguish the balanced-growth trend from cyclical demand, changes in labor quality and the revaluation of intangible assets.
