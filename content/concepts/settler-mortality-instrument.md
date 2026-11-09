---
slug: settler-mortality-instrument
title: "Settler mortality instrument: institutions, history, and identification disputes"
status: substantial-revision-unreviewed
related_prize_years: [2024]
revision: v3.4
---

# Settler mortality instrument: institutions, history, and identification disputes

## 1. The historical identification argument

The **settler-mortality instrument** is an influential attempt to estimate the causal effect of institutions on economic development using differences in mortality facing Europeans in colonial territories. In the mechanism proposed by Acemoglu, Johnson and Robinson (2001), higher mortality reduced the feasibility of large-scale European settlement, leading to different colonial political and economic institutions that persisted and affected modern prosperity. This is an instrumental-variables argument about one component of institutions, not a proof that all colonial experiences can be reduced to a single mortality statistic.

The study was important in the research recognized by the [2024 Nobel chapter](../chapters/2024.md). Historical mortality data and the IV results have been subject to substantive scholarly controversy. An accurate teaching article must present both the original argument and published criticisms and responses, separating the question of whether institutions matter from the validity of this particular instrument. The related page [historical instrument exclusion](historical-instrument-exclusion.md) develops the general restriction.

## 2. A causal graph and the IV estimate

Let $Z_i$ be a historical log-mortality measure, $I_i$ an institutional index, and $Y_i$ modern log income. A simplified causal graph is $Z\to$ settlement strategy $\to I\to Y$. In reality, environment $G$, transport, migration and disease ecology can affect several nodes; the ideal graph suppresses pathways that are the subject of research rather than known to be absent.

A stylized first stage and outcome equation are

$$
I_i=\alpha+\pi Z_i+X_i'\delta+v_i,
\qquad
Y_i=\beta I_i+X_i'\gamma+u_i.
$$

After conditioning on valid controls, $\pi\ne0$ gives instrument relevance and $E[Zu]=0$ encodes an exclusion/exogeneity restriction. In a linear just-identified model the IV coefficient is

$$
\beta_{IV}=\frac{\mathrm{Cov}(Z,Y\mid X)}{
\mathrm{Cov}(Z,I\mid X)},
$$

where this notation is shorthand for covariance of residuals after linear projection on $X$, not a guarantee of identification for arbitrary conditioning models. If mortality independently changes modern health, agricultural productivity or trade, the IV ratio may mix institutional effects with those direct pathways. And if reported mortality is inaccurate, the first stage itself can change when the sample or coding is corrected.

## 3. Synthetic calculation and sensitivity

Imagine mortality is associated with an institutional change of $-0.5$ units per unit of $Z$ and with an income change of $-1.0$ log units. The illustrative IV ratio is $(-1.0)/(-0.5)=2$ units of log income per institution-index unit. These values are **invented**, not recalculations of Acemoglu, Johnson and Robinson's data; the model's units are not innocuous, and any real interpretation requires knowing the institutional scale.

Suppose the mortality exposure also directly reduces modern income by 0.2 log units per $Z$ through persistent disease ecology. A linear sensitivity decomposition then gives $\beta_{IV}=\beta+(-0.2)/(-0.5)=\beta+0.4$. Thus the institutional coefficient consistent with the assumed direct path would be $\beta=1.6$ rather than 2. If the direct channel has the opposite sign, the correction reverses. This arithmetic makes the untestable exclusion problem visible rather than treating the instrument as a magic source of causality.

For a weak-first-stage illustration, reduce the magnitude of the institution coefficient to $-0.05$ while maintaining a direct effect of $-0.2$. The direct-channel distortion is now $(-0.2)/(-0.05)=4$. Small sample changes or historical coding adjustments can therefore have large consequences for a ratio estimate when the first stage weakens.

## 4. Historical measurement and the published debate

Several primary-data challenges arise: were recorded mortality rates for civilian settlers, soldiers, bishops or other groups; what years and geographies do observations represent; were data transferred from one colony to another; and were individuals exposed to comparable disease conditions? A rate measured among campaign soldiers need not describe the mortality risk of prospective settlement families. Such issues can create systematic measurement differences, not merely harmless random noise.

Albouy's 2012 published comment argues that geographic substitutions and noncomparable historical mortality data undermine important first-stage relationships under his proposed corrections. Acemoglu, Johnson and Robinson's 2012 reply challenges those corrections and argues for robustness under alternative codings. Both positions have primary publication records. A careful editor should **not decide the debate on the strength of an abstract**: a proper audit would download replication packages, compare each historical observation with its archival provenance, rerun exclusions and weak-IV robust intervals, and evaluate additional potential pathways.

Not all identification questions concern measurement. Instrument exclusion can fail even with perfectly transcribed mortality rates. Disease environment can shape population health, land use and migration long after settlement strategy was chosen. The original mechanism may be quantitatively important while the instrument identifies a mixture of paths. Empirical evidence from other designs can support institutions' significance without resolving this particular exclusion condition.

## 5. Interpretation and policy extrapolation

An instrument operating through colonial settlement may identify a historical institutional margin specific to colonized societies, not the result of implementing a modern electoral reform, anti-corruption office or land registry. Political institutions are multidimensional, and intervention on one provision may trigger responses elsewhere in the system. Distribution of power, administrative enforcement and historical persistence cannot be compressed into a single contemporary policy coefficient.

A fair scholarly summary should distinguish three propositions: (1) colonial settlement conditions are related to observed institutional variation; (2) the IV analysis identifies a causal effect under strong assumptions; and (3) a present-day reform will generate a comparable effect. These claims need separate evidence. Credible research reports first-stage diagnostics, weak-IV robust inference, sensitivity to geographic coverage and measurement, and alternative institutional indices, while acknowledging uncertainty about generalization. History illuminates mechanisms but does not directly randomize modern reform choices.

## 6. Exercises and documented sources

**Problem A.** Reduced-form coefficient is $-0.6$, first stage is $-0.3$. **Solution:** IV ratio $2$; if direct effect of $Z$ on $Y$ is $-0.12$, the corrected institutional coefficient in the simple linear sensitivity model is $2-(-0.12/-0.3)=1.6$.

**Problem B.** What does replacing a missing colony's mortality rate with that of a nearby colony assume? **Solution:** comparable historical risk populations and environments; robustness must be checked because political or disease environments may differ sharply.

**Problem C.** Can a positive IV estimate be interpreted as the welfare return to instituting today's land registry? **Solution:** not without a new policy model or causal design. Historical institution indices and modern feasible interventions are different objects.

**Original-source ledger:** Acemoglu, Johnson and Robinson (2001), *The Colonial Origins of Comparative Development* ([journal](https://www.aeaweb.org/articles?id=10.1257/aer.91.5.1369)); Albouy (2008 working paper, 2012 published comment) ([NBER](https://www.nber.org/papers/w14130)); Acemoglu, Johnson and Robinson (2012), *Reply* ([journal](https://www.aeaweb.org/articles?id=10.1257/aer.102.6.3077)). This article treats the debate as unresolved for purposes of this independent editorial project. The examples are synthetic and the original data and code have not been reanalyzed.

**Connected:** [Historical instrument exclusion](historical-instrument-exclusion.md) · [Institutional political economy](institutional-analysis-development.md) · [Instrumental variables](instrumental-variables.md) · [Counterfactual identification](counterfactual-identification.md) · [2024 Nobel chapter](../chapters/2024.md).

### Reproduction requirements for a disputed dataset

Replicating the publication does not begin at the regression command. It begins with the original mortality observations, their denominators, location assignments, source populations and decisions for borrowed or missing rates. Construct a versioned mapping from archival record to country observation, record any data cleaning and transform definitions, and compare alternative first-stage regressions without conditioning on inappropriate descendants of the instrument. Then evaluate robust confidence sets for weak instruments and alternative exclusion pathways. A sensitivity table should distinguish coding robustness, geographic-sample robustness and causal-exclusion robustness: success on one does not establish the others.

*Provenance: independently drafted teaching account, Version 3.4; unreviewed.*
