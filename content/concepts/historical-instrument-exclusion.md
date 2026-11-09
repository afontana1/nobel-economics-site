---
slug: historical-instrument-exclusion
title: "Historical instrumental variables: exclusion restrictions and rival channels"
status: substantial-revision-unreviewed
related_prize_years: [2024]
revision: v3.4
---

# Historical instrumental variables: exclusion restrictions and rival channels

## 1. Why the exclusion restriction is difficult in history

An **historical instrumental variable** uses variation in historical conditions to isolate a component of an endogenous institution, policy or economic exposure. A valid instrument must both predict the endogenous variable and affect the outcome **only through the hypothesized channel**. A shock can be decades old and still have persistent alternative effects. Historical precedence establishes chronology, not exclusion. The distinction is particularly important when climate, disease, transportation, colonization and geography jointly shaped political institutions and subsequent development.

Acemoglu, Johnson and Robinson's 2001 colonial-institutions paper is a leading example of the strategy, while Albouy's later critique and the authors' reply demonstrate how source coding and first-stage robustness affect confidence in the design. The [2024 Nobel chapter](../chapters/2024.md) develops the institutional interpretation. The articles on [settler mortality](settler-mortality-instrument.md) and [instrumental variables](instrumental-variables.md) provide related detail.

## 2. Reduced form, first stage and exclusion

For outcome $Y_i$, endogenous institution $I_i$, instrument $Z_i$, and pre-determined controls $X_i$, consider a simplified linear model:

$$
Y_i=\beta I_i+X_i'\gamma+u_i,
\qquad I_i=\pi Z_i+X_i'\delta+v_i.
$$

After residualizing with respect to $X$, the single-instrument IV ratio in population is $\beta_{IV}=\mathrm{Cov}(Z,Y)/\mathrm{Cov}(Z,I)$, provided the denominator is nonzero. A useful thought experiment adds a rival direct channel:

$$
Y_i=\beta I_i+\theta Z_i+u_i,
\quad \mathrm{Cov}(Z,u_i)=0.
$$

Then the Wald/IV limit becomes

$$
\beta_{IV}=\beta+\frac{\theta\,\mathrm{Var}(Z)}{\mathrm{Cov}(Z,I)}.
$$

In the special first-stage regression $I=\pi Z+v$ with $\mathrm{Cov}(Z,v)=0$, the bias term is $\theta/\pi$. Exclusion corresponds to $\theta=0$ after accounting for the relevant covariates and the structural model. No standard regression diagnostic can prove that $\theta$ is zero; one must evaluate history, other outcomes, geography, institutions, and plausible alternative causal pathways.

## 3. Synthetic sensitivity calculation

Suppose the residualized first-stage effect of an historical exposure on an institutional index is $\pi=-0.40$. The reduced form effect of the exposure on log income is $-0.80$. The IV estimate is $(-0.80)/(-0.40)=2.0$ log-income units per index unit. This large number is a fabricated pedagogical calculation, not a published estimate or a description of actual colonial data.

Now suppose the historical shock directly changes present income by $\theta=-0.20$ through disease ecology, independent of measured institutions. The omitted-channel bias is $\theta/\pi=(-0.20)/(-0.40)=+0.50$. The causal institutional effect consistent with the assumed model would then be $\beta=2.0-0.5=1.5$. If $\theta=+0.20$ instead, the same observed IV value would imply $\beta=2.5$. Thus even the **direction** of exclusion bias depends on the signs of the first stage and rival channel; merely asserting that an instrument is historically exogenous does not fix it.

Suppose measurement changes weaken $\pi$ from $-0.40$ to $-0.05$ while the direct channel remains $-0.20$. The implied direct-effect distortion becomes $(-0.20)/(-0.05)=4.0$. This shows why even modest potential violations can dominate a weak-instrument estimate. With noisy historical data, first-stage diagnostics, country exclusions, weak-IV robust intervals and transparent recoding are part of causal credibility, not optional robustness decorations.

## 4. What can violate exclusion?

Historical mortality may affect later health environments and settlement patterns independently of formal institutions. Transport geography can influence both historical trade organization and contemporary market access. Resource endowments can affect both colonial extractive strategies and subsequent income through resource revenues, conflict or political bargaining. Migration can transmit human capital, cultural practices and social networks. Each pathway can matter even when the proposed institution channel is genuinely important.

**Controlling for everything** is not a solution. Conditioning on descendants of historical treatment may block real mediator pathways or introduce collider bias. For example, if historical disease environment changes institutions and today's education, then controlling for modern education may estimate a narrow direct institutional effect rather than the total effect. If institutions also determine education, the adjustment changes the estimand and may create bad-control bias. Research must declare which causal effect the analysis targets and which nodes are pre-instrument confounders versus post-instrument mediators.

A falsification outcome predicted not to respond through institutions can help detect some direct effects. Yet outcomes may lack power or suffer measurement error, and the absence of a statistically significant placebo correlation is not proof of exclusion. Multiple instruments can produce overidentification tests only under joint assumptions; a nonrejection does not verify all instrument exclusions. Historical documentation of policy enforcement and measurement provenance can sometimes be more informative than an additional mechanical regression.

## 5. Data provenance and scholarly disagreement

A researcher should reconstruct each historical observation: primary source, locality, year, population at risk, mortality-rate denominator, whether the recorded population was settlers, soldiers or another group, and any geographic substitution used to fill missing data. A mortality rate measured for troops during disease campaigns may not be comparable with peacetime mortality of settlers. Applying one value to neighboring colonies can manufacture smoothness or precision that primary records do not support.

Albouy (2012) raised substantive objections to the settler-mortality dataset and its first-stage robustness. Acemoglu, Johnson and Robinson (2012) replied with alternative corrections and robustness arguments. **Both sides should be read**, because the disagreement concerns source coding and econometric sensitivity; neither position should be caricatured as having settled exclusion conclusively. Even agreement over the instrument's statistical strength would not prove the historical exclusion restriction. Nor would criticism of one instrument refute the broader proposition that institutions can affect prosperity through other designs.

## 6. Exercises and reference trail

**Exercise A.** First stage is $0.25$ and reduced form $0.50$. **Solution:** IV estimate $2$. If a direct channel contributes $\theta=0.10$ per instrument unit, institutional effect is $2-0.10/0.25=1.6$ under this linear model.

**Exercise B.** Why does an instrument dated 1700 not automatically satisfy modern exclusion? **Solution:** historical exposure can persist through health, migration, culture or geographic investment outside the measured institution.

**Exercise C.** A historian replaces missing mortality rates with rates from other colonies. What should an audit report? **Solution:** original population, place and year, reason for borrowing, uncertainty, and sensitivity to excluding or recoding the imputed observations.

**Source-to-claim ledger:** Original institutional IV argument: Acemoglu, Johnson and Robinson (2001), [American Economic Review](https://www.aeaweb.org/articles?id=10.1257/aer.91.5.1369). Historical-data critique: Albouy (2008 working paper, 2012 published comment), [NBER publication record](https://www.nber.org/papers/w14130). Authors' reply: Acemoglu, Johnson and Robinson (2012), [American Economic Review](https://www.aeaweb.org/articles?id=10.1257/aer.102.6.3077). The direct-effect equations and numeric sensitivities are original teaching illustrations. We have not independently recoded the original historical mortality data or adjudicated their debate.

**Related:** [Settler mortality](settler-mortality-instrument.md) · [Instrumental variables](instrumental-variables.md) · [LATE](local-average-treatment-effect.md) · [Counterfactual identification](counterfactual-identification.md) · [2024 chapter](../chapters/2024.md).

### Negative controls and competing histories

A credible challenge to a historical IV study should specify its competing causal history, not merely list abstract confounders. Identify a pathway, its timing, data that could measure it, and why the instrument would predict the alternative channel. A disease-ecology direct path might imply relationships with present-day disease prevalence even where measured institutional differences are small. But today's disease prevalence can itself be affected by institutions, so conditioning on it may remove a mediator and mislead. Negative controls and historical archival checks are useful only when their own causal roles are explained. Document all exclusions, coding revisions and specification searches to limit discretionary robustness fishing.

*Provenance: educational reconstruction, Version 3.4; unreviewed.*
