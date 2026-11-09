---
slug: cliometrics
title: "Cliometrics: models, archives, and historical counterfactuals"
status: substantive-first-pass-unreviewed
revision: v5.2
related_prize_years: [1993]
---

# Cliometrics: models, archives, and historical counterfactuals

## Meaning and historical motivation

Cliometrics is quantitative economic history: the explicit use of economic theory, historically situated data, statistical inference, and counterfactual reasoning to examine changes in living standards, institutions, technology, and markets. It is not the proposition that numbers replace narrative, or that a regression automatically establishes what happened. A historian must decide whether an archival series describes the population of interest, what transactions were excluded, and which social mechanisms could produce the observed pattern. The term became associated with the new economic history of the mid-twentieth century. Robert Fogel and Douglass North received the 1993 economics prize for major contributions to economic and institutional history; their work took different but complementary directions. See the [1993 research chapter](../chapters/1993.md), [social savings](social-savings.md) and [institutions](institutions.md).

The distinctive cliometric habit is to make an implicit comparison explicit. Instead of asking whether a railway was important because many tons traveled over it, ask what freight would have cost with canals, roads, adjusted production locations and substitute investment if that railway had not existed. Instead of assuming a legal reform raised growth because growth followed it, construct a defensible comparison and explain which competing influences might differ. These are questions about feasible historical alternatives, not abstract thought experiments disconnected from evidence.

## Potential outcomes, identification and the missing world

Suppose region $i$ has outcome $Y_i(1)$ with a transport innovation and $Y_i(0)$ without it. A causal effect is $\tau_i=Y_i(1)-Y_i(0)$. The historical record reveals at most one of these potential outcomes. The other must be inferred through a model, another place, a period before adoption, engineering cost estimates or some mixture. Even if adoption $D_i$ is observed, the difference in observed means has a selection term:

$$
E[Y\mid D=1]-E[Y\mid D=0]=E[Y(1)-Y(0)\mid D=1]+\{E[Y(0)\mid D=1]-E[Y(0)\mid D=0]\}.
$$

The second bracket need not vanish: railways were built where traffic or politically influential investors made them attractive. A naive treated-versus-untreated comparison can therefore misattribute preexisting opportunities to the technology. Likewise, a price series might reflect quality changes, seasonal selection, alternative currencies or a shifting basket of goods. An explicit causal framework can diagnose these concerns without claiming the data always identify a unique effect.

## Worked example 1: counterfactual freight costs

Imagine 100,000 ton-miles of grain shipped annually. Rail costs 2 cents per ton-mile and the best feasible canal-and-road alternative costs 3.5 cents, including transshipment. Holding volume and locations fixed, resource-cost saving is $(0.035-0.020)\times100{,}000=\$1{,}500$ per year. If historical national output were hypothetically $\$300{,}000$, this is $0.5\%$ of output. That percentage is not an estimate of a real country's railroad contribution. It is a disciplined calculation under a defined fixed-volume assumption. If the canal requires an uncounted new port, or freight volume responds to lower transport cost, the answer changes.

Suppose instead the substitute system can carry only 60,000 ton-miles and has marginal cost rising steeply thereafter. Using a uniform 3.5-cent price for all 100,000 units understates the scarcity and adjustment problem; alternatively, assuming the remaining 40,000 units simply vanish may overstate a loss by ignoring relocation and substitutions. The true counterfactual needs a supply curve for alternative carriage and a demand response. That is why historical detail is part of the economic model, not an inconvenient footnote.

## Worked example 2: a simple difference-in-differences design

Suppose wages in exposed districts rise from 10 to 16 units and wages in comparison districts rise from 9 to 12 after a reform. The difference-in-differences estimate is $(16-10)-(12-9)=3$ wage units. The calculation is correct but causal interpretation requires a parallel-trends premise: without the reform, exposed wages would have changed as comparison wages did. Pre-reform trajectories, industrial structure, migration and market integration should be examined. A one-year comparison with no pretrend evidence is not strong proof. If the reform caused workers to migrate between the groups, the comparison itself may be contaminated by the intervention.

Researchers may supplement these calculations with instrumental variables, linked census records, historical geographic information, family reconstructions or price indices. Instruments require both relevance and an exclusion restriction; neither can be confirmed just because a first-stage statistic looks convincing. Placebo years, alternative outcome definitions, surviving documentary accounts and sensitivity bounds are practical ways to test fragile inferences.

## What a rigorous historical data workflow entails

Begin with the population represented by the records: taxable land is not all land, registered births are not all births, and surviving firms are not the firms that failed. Record changes in jurisdiction, accounting conventions, geographic borders, ages, prices and currency units. Quantities recorded for fiscal purposes may be strategically misreported. Distinguish a physical count from a calculated estimate and document how each missing observation was handled. When merging datasets, preserve provenance and report how many records remain unmatched.

Next specify the mechanism: prices may transmit scarcity, bargaining power may change observed wages, or land rights may affect investment by changing expected returns. The mechanism dictates which comparisons are useful and which controls are bad controls. For example, conditioning on post-reform investment when estimating the total effect of a reform could remove part of the very effect of interest. Historical narratives help distinguish preexisting causes from intervening channels. An equation alone cannot settle the timing of a rebellion, an epidemic or an administrative decree.

## Interpretation, distribution and failure cases

Aggregate growth need not be an improvement for everyone. An innovation that reduces shipping costs may raise land rents in connected districts while displacing workers elsewhere; a policy can increase marketed output while reducing informal rights or household security. Cliometric studies should examine heterogeneity across groups, locations and generations and consider whether estimates are net of forced labor, environmental damage and other unpriced costs. Social categories recorded in historical sources can reflect the classifications of authorities rather than the identities or choices of the people classified.

A failure case is a precise-looking coefficient based on a systematically mismeasured denominator. Another is a transport counterfactual that allows no substitute despite documentary evidence of extensive river trade. Yet another is attributing a discontinuity at a country's border to institutions without accounting for ecology, security or selective settlement. A useful study often reports a range of estimates under explicit assumptions instead of one confident figure. Replication means reproducing the original calculations and documenting adjustments; independent interpretation remains necessary.

## Source-to-claim map

- [NBER on Fogel and North's 1993 prize](https://www.nber.org/news/robert-w-fogel-and-douglass-c-north-won-1993-nobel-prize-contributions-economic-history): attribution and overview, not validation of our toy estimates.
- [Fogel, *Railroads and American Economic Growth* (1964)](https://books.google.com/books/about/Railroads_and_American_Economic_Growth.html?id=HxloAAAAIAAJ): historical counterfactual and railway social savings.
- [Fogel, *Notes on the Social Saving Controversy* (1979)](https://doi.org/10.1017/S0022050700096285): explicit discussion of counterfactual debate and measurement limits.

## Exercises with worked solutions

**Exercise 1.** Freight volume is 80,000 ton-miles; rail costs $0.02 and an alternative costs $0.03 per ton-mile. What is the fixed-quantity resource saving? **Solution:** $(0.03-0.02)\times80{,}000=\$800$. This is not a general-equilibrium welfare estimate.

**Exercise 2.** Exposed prices move 8 to 12 and controls 7 to 9. Calculate difference in differences. **Solution:** $(12-8)-(9-7)=2$. Parallel trends still require independent support.

**Exercise 3.** Can an archive containing only surviving enterprises estimate a technology's effect on firm survival without other data? **Solution:** Not reliably: selection on survival removes failed enterprises, so the sample excludes part of the outcome distribution. Seek registries, exit records or explicit selection bounds.

## Editorial status and provenance

**Version 5.2, unreviewed teaching manuscript (9 November 2026).** All numerical examples are hypothetical teaching constructions, not measured historical observations or results replicated from the cited publications. References support the research question and attribution; checking publisher records is not a full paper audit. Independent scholarly, historical-data and mathematical review is required before treating this article as authoritative.
