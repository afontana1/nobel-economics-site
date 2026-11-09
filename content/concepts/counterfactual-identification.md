---
slug: counterfactual-identification
title: "Counterfactual identification: model restrictions and testable implications"
status: substantial-revision-unreviewed
related_prize_years: [1993, 2021]
revision: v3.4
---

# Counterfactual identification: model restrictions and testable implications

## 1. What makes a counterfactual identifiable?

A **counterfactual** describes what would happen under an intervention that is not the observed treatment history. **Identification** means a specified estimand is uniquely determined by the observable-data distribution *together with explicitly stated assumptions*. A plausible story is not an identifying restriction. Different causal models can fit the same observations and yield different policy counterfactuals. Historical counterfactual work in cliometrics emphasizes feasible substitutes and resource constraints; modern potential-outcomes methods emphasize assignment and missing outcomes. These traditions meet in the question: which structural restrictions permit an otherwise unobserved comparison?

The [1993 Nobel chapter](../chapters/1993.md) considers economic history and historical comparisons, while the [2021 Nobel chapter](../chapters/2021.md) develops contemporary identification strategies. This concept differs from [counterfactual history](counterfactual-history.md): it centers on the mathematical assumptions that make a target quantity a function of observed data.

## 2. Observational equivalence and the fundamental problem

For binary treatment $D$ and potential outcomes $(Y(0),Y(1))$, observed data reveal $Y=D Y(1)+(1-D)Y(0)$. We cannot see both potential outcomes for the same unit. The average treatment effect is

$$
ATE=E[Y(1)]-E[Y(0)].
$$

An observed difference $E[Y\mid D=1]-E[Y\mid D=0]$ equals ATE only under specific restrictions. For example, ignorability $(Y(0),Y(1))\perp D$ suffices under positive treatment probabilities. With pre-treatment covariates $X$, conditional ignorability and overlap imply the adjustment formula

$$
ATE=E_X\left[E[Y\mid D=1,X]-E[Y\mid D=0,X]\right].
$$

The data identify conditional averages only where each treatment occurs. If some stratum is always treated, no regression formula can nonparametrically reveal its untreated mean. Extrapolating through a parametric response curve becomes a **model-dependent prediction**, not identification from overlap. In historical research, a similarly unsupported extrapolation can occur when a hypothetical technology is assumed to perform the same across unobserved environments.

## 3. A constructive nonidentification demonstration

Imagine an observational dataset in which treated people's outcomes average 10 and untreated people's outcomes average 6, with half of the sample treated. Two radically different worlds could fit these exact observations.

*World A:* every person's untreated outcome is 6 and treatment adds 4, so $ATE=4$. Self-selection is absent and the observed contrast is causal.

*World B:* individuals with inherently high outcomes have untreated outcome 10 and choose treatment; low-outcome individuals have untreated outcome 6 and do not. Treatment has effect zero on everyone. The observed contrast is still 4 but $ATE=0$.

Both worlds imply the same observed conditional outcome means (and can be extended to the same entire observed distribution), yet the treatment effect differs. This is observational equivalence. Adding more observations without an identifying design cannot distinguish them. More precise measurement of the same confounded contrast only shrinks a confidence interval around the wrong causal target.

Now imagine a randomized offer among otherwise comparable applicants gives mean outcome 10 in the offered arm and 6 in the control arm. Random assignment, consistency and no interference eliminate the World B selection explanation for the *assignment effect*. But if offer and treatment receipt differ, the identified effect is ITT, not necessarily the effect of participation. Each design solves a precisely delimited identification problem.

## 4. Partial identification and bounding

When point identification fails, researchers can still learn useful **bounds**. Suppose the outcome is binary $Y\in[0,1]$, treatment share $p=0.4$, treated observed success rate $E[Y\mid D=1]=0.8$ and controls' rate $E[Y\mid D=0]=0.5$. Without exchangeability, missing potential outcomes have means somewhere in $[0,1]$. Hence

$$
E[Y(1)]\in[p(0.8),\ p(0.8)+(1-p)]
=[0.32,0.92],
$$

and

$$
E[Y(0)]\in[(1-p)(0.5),\ (1-p)(0.5)+p]
=[0.30,0.70].
$$

With no further restrictions, the ATE is thus bounded by $[0.32-0.70,\ 0.92-0.30]=[-0.38,0.62]$. This wide interval includes benefits and harms. This synthetic arithmetic illustrates why a four-tenths observed difference is not proof of a positive effect. Credible assumptions such as monotone treatment response, valid random assignment, or informative instruments can narrow bounds, but they must be justified rather than chosen merely to deliver a preferred sign.

## 5. Historical and structural counterfactuals

Historical economic analysis asks how output, transport, labor use or institutions might have evolved without a technology or reform. An accounting counterfactual may compute costs of feasible substitutes while holding demand, prices and behavior fixed. An equilibrium counterfactual must instead account for responses in quantities, wages, land use, trade patterns and investment. These are different estimands. A model in which equilibrium prices are fixed by assumption can be useful for a narrow question but should not be represented as a general-equilibrium projection.

The credibility of a historical reconstruction depends on the alternatives available at the relevant time, the resource constraints agents faced, measured costs, substitution elasticities, and possible innovations created by the absence of the historical technology. Historical data do not randomize the counterfactual path. A transparent sensitivity range—different substitution technologies, transport cost assumptions and elasticities—can be more valuable than a single overconfident point estimate.

For policy today, competing counterfactual models should be evaluated against out-of-sample facts and institutional evidence when possible. A good policy prediction identifies which parameters are learned from variation, which are calibrated, and which are imposed. Assumption-driven identification can be mathematically valid conditional on assumptions while still being substantively unpersuasive.

## 6. Exercises, lineage and limitations

**Problem A.** Observed means are 12 in treated units and 9 in controls. Can the ATE be concluded to equal 3? **Solution:** no, unless assignment, conditional ignorability or some other design identifies it. Selection into treatment can explain any part of the difference.

**Problem B.** In the binary-outcome example above, compute the maximum possible ATE. **Solution:** $0.92-0.30=0.62$; the minimum is $0.32-0.70=-0.38$.

**Problem C.** A model says roads would exactly replace railroads at unchanged freight prices. Which uncertain assumption matters? **Solution:** road capacity and induced demand may alter equilibrium quantities and prices; sensitivity to substitutes and relative costs is required.

**Source map:** Rubin (1974) provides a potential-outcomes causal-inference tradition (verify the original paper and access conditions independently); Angrist and Imbens (1994) formalize a restricted identified treatment-effect parameter ([NBER record](https://www.nber.org/papers/t0118)); Campbell (1957) discusses research-design validity ([paper](https://rogosateaching.com/somgen290/campbell_1957.pdf)). The Fogel–North tradition is discussed in the [1993 chapter](../chapters/1993.md); the illustrative Worlds A/B and bounding arithmetic are authored teaching cases, not historical findings. Full bibliography and research replication remain pending.

**Connected:** [Causal inference](causal-inference.md) · [Counterfactual history](counterfactual-history.md) · [DID](difference-in-differences.md) · [Natural experiments](natural-experiment.md) · [2021 chapter](../chapters/2021.md).

### Why a model's fit is not its causal validation

A perfectly fitting predictive equation can remain agnostic between the two observationally equivalent worlds. For instance, using flexible machine-learning methods to predict untreated earnings among nonparticipants may reduce forecast error but cannot show that the same equation applies to those who selected training. The additional assumption is exchangeability across treatment groups conditional on measured variables; it is not delivered by algorithmic flexibility. Identification questions should be settled before choosing estimators. A researcher can use sensitivity analyses and partial-identification intervals to present honest uncertainty instead of imposing untestable extrapolations as if the data had identified them.

*Provenance: original teaching reconstruction, Version 3.4; unreviewed.*
