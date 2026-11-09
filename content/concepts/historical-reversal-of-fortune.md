---
slug: historical-reversal-of-fortune
title: "Historical reversal of fortune: colonial institutions and development"
status: substantive-first-pass-unreviewed
revision: v5.2
related_prize_years: [1993, 2024]
---

# Historical reversal of fortune: colonial institutions and development

## The puzzle and the original research

The **historical reversal of fortune** describes a striking empirical pattern reported by Acemoglu, Johnson and Robinson: among many territories colonized by European powers, places proxied as relatively prosperous around 1500 were often relatively poor by the late twentieth century, while certain previously less urbanized areas became much richer. Their 2002 *Quarterly Journal of Economics* article relates the reversal to changes in economic institutions associated with European colonial rule and subsequent industrialization. It does not establish that all precolonial prosperity can be measured accurately, that every colony followed the pattern, or that geography and other forces did not matter. See [institutions](institutions.md), [cliometrics](cliometrics.md), and the prize chapters for [1993](../chapters/1993.md) and [2024](../chapters/2024.md).

The underlying argument is historical, not simply a negative cross-country regression. Colonizers faced different incentives in territories with large, settled populations and in areas with conditions favoring extensive European settlement. The resulting patterns of power, rights and extraction could shape investment opportunities later. A society productive under one regime of trade and technology might be disadvantaged by institutions that failed to encourage later industrial capital formation. Institutional persistence and political power are important intermediate hypotheses; the existence of a reversal alone cannot identify the mechanism.

## Measurement and the inverse relationship

Let $U_{i,1500}$ denote a historical proxy, such as urbanization, and $y_{i,1995}$ a later income measure. A descriptive cross-sectional regression can be written

$$
\log y_{i,1995}=\alpha+\beta U_{i,1500}+X_i'\gamma+\varepsilon_i.
$$

A negative $\beta$ would summarize an inverse association, not an institutional causal effect. Urbanization proxies income only if the mapping from urban population concentration to economic surplus is sufficiently stable across settings. Different land tenure, climate, urban definitions, survey coverage and population-density constraints complicate that assumption. In addition, today's national borders need not correspond to the location of earlier polities. The construction of the sample matters as much as the sign of a coefficient.

The institutional mechanism can be represented conceptually by a sequence: past settlement and social structure influence colonial strategies; colonial institutions alter later constraints and investments; industrialization then rewards certain types of economic organization. For an actual causal test, one needs evidence for each link and attention to other channels. A simple mediation regression does not automatically distinguish institutions from selective migration, population displacement, ecological shocks or human-capital change.

## Worked example 1: a reversal in ranks

Consider three entirely hypothetical territories A, B and C. Historical prosperity proxies are 8, 5 and 2 units, respectively. Their later incomes are 2, 5 and 8 units. The initial and later rank orders are exact reversals: A ranks first then third, C third then first. The mean of each series is 5; deviations are $(3,0,-3)$ and $(-3,0,3)$. Their cross-product sum is $-18$, while the sum of squared deviations in each series is 18, so the sample correlation is $-1$. These invented numbers illustrate what a reversal statistic measures, not the degree of reversal in the published historical data.

Even a perfect descriptive reversal cannot say whether colonization caused the pattern. Perhaps the same technology that favors one type of land in an agricultural economy later favors another region for unrelated reasons. Conversely institutions might change without a full rank reversal if geographic advantages remain large. The paper's case for an institutional interpretation comes from combining chronology, mechanisms and additional evidence, not from treating a correlation as a self-proving experiment.

## Worked example 2: what an omitted channel does

Suppose the true hypothetical relation is $y=10+2I+3G$, where $I$ is institutional protection and $G$ is a geographic market-access measure. Territory X has $I=1,G=0$, yielding $y=12$. Territory Y has $I=0,G=1$, yielding $y=13$. A naive comparison would suggest that weaker institutions accompany higher income, even though the model has a positive institutional coefficient. With both $I$ and $G$ observed, the structural margins can be distinguished in principle. In a real historical panel, $I$ and $G$ may be measured poorly and respond to each other, so adding controls is not enough to establish causality.

A stronger design might examine different institutional trajectories within comparable ecological zones, use local records on property rights, or exploit a credible institutional discontinuity. Every design needs explicit assumptions about how colonization, migration, disease, war and trade affected observations. Historical data commonly lack the breadth of contemporary surveys, so transparent uncertainty intervals and triangulation across sources are essential.

## Historical timing and evidentiary caution

The original authors used urbanization and population density as indicators of development before modern national-income accounts and emphasized the relevance of industrialization to later divergence. Those series do not directly measure household welfare, autonomy or distributive justice. A territory can have high urban density supported by coercive extraction; it does not follow that most residents enjoyed high living standards. The economic unit observed in 1500 may encompass several communities whose descendants were transformed or displaced. A rigorous presentation should never treat colonial categories as neutral or assume uninterrupted population continuity.

Empirical critiques can challenge selection into the colonial sample, proxy validity, the measurement of settlements, the timing of change, and interpretation of institutional indicators. The research program remains influential precisely because it makes a broad historical hypothesis empirically contestable. Replication resources exist for the published article, but reproduction of tables does not resolve alternative causal explanations or normative evaluation. It is important to distinguish the literal empirical claim from sweeping statements such as geography does not matter or every present inequality results from the same colonial cause.

## Distribution, policy and boundary cases

Present-day policies cannot undo history by copying a single institutional score. Reform options depend on coalitions, property rights, inclusion, state capacity and international economic conditions. A secure contract regime can encourage investment but can also stabilize the gains of historically privileged owners. A meaningful distributional assessment must track whose rights are recognized, who benefits from investment, who loses access to land, and whether political voice improves. Aggregate GDP is one outcome, not the entire welfare criterion.

A failure case is inferring institutional causation from a negative two-variable scatterplot alone. A second is assuming population density is a universal income measure across farming systems. A third is treating the geographic extent of a current country as a stable historical unit or assuming all colonial administrations pursued identical policies. The most credible conclusions are conditional: describe the setting and sample, specify the hypothesis, and present alternative mechanisms with evidence that could distinguish them.

## Source-to-claim map

- [Acemoglu, Johnson and Robinson (2002), *Reversal of Fortune*](https://doi.org/10.1162/003355302320935025): published original argument and evidence.
- [NBER working paper 8460](https://www.nber.org/papers/w8460): author abstract and accessible working-paper record (2001).
- [MIT author's replication-data archive](https://economics.mit.edu/people/faculty/daron-acemoglu/data-archive): original data-and-program repository; not independently reproduced here.

## Exercises and worked solutions

**Exercise 1.** Two imaginary regions have early scores 9 and 3, later incomes 4 and 10. Is their ranking reversed? **Solution:** Yes, first is initially higher and later lower; with only two regions this does not establish why.

**Exercise 2.** If $y=10+2I+3G$, find $y$ at $I=2,G=1$. **Solution:** $10+4+3=17$ units.

**Exercise 3.** Why might preindustrial population density be an imperfect prosperity proxy? **Solution:** Productivity, cropping, settlement systems, demographic shocks and coercion affect density independently of per-person consumption. Validation requires independent records and context.

## Editorial status and provenance

**Version 5.2, unreviewed teaching manuscript (9 November 2026).** All numerical examples are hypothetical teaching constructions, not measured historical observations or results replicated from the cited publications. References support the research question and attribution; checking publisher records is not a full paper audit. Independent scholarly, historical-data and mathematical review is required before treating this article as authoritative.
