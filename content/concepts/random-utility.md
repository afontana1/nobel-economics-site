---
slug: random-utility
title: "Random utility: logit choice, scale identification and counterfactuals"
related_years: [2000, 2002, 2017]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Random utility: logit choice, scale identification and counterfactuals

**Core question.** Logit probability/odds, IIA, scale normalization and causal interpretation. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Why choices vary even among similar people

Random-utility models describe discrete decisions when preferences, opportunities, or researcher-observed attributes differ across people or moments. A decision maker selects the option giving greatest latent utility; the econometrician observes only some systematic determinants. The residual term can capture unmeasured tastes, momentary disturbances and measurement error, so it need not mean the person literally draws arbitrary preferences each time. Daniel McFadden developed the conditional logit framework and its econometric foundations. The same model can be used in marketing, transportation, public-program take-up, and behavioral-experiment response analyses—but interpretation depends on the sampling and choice-set assumptions.


## From latent utility to probabilities

Write utility of option $j$ for person $i$ as $U_{ij}=V_{ij}+\epsilon_{ij}$, where $V$ includes observed price, time and product features. If the errors are independent and identically distributed type-I extreme value with the conventional scale normalization, the choice probabilities are

$$
 P_{ij}=\frac{\exp(V_{ij})}{\sum_{k\in\mathcal J_i}\exp(V_{ik})}.
$$

Only utility differences determine choices, so adding the same constant to all alternatives changes nothing. Multiplying all utilities by a positive constant while appropriately rescaling the unobserved error distribution also leaves choice probabilities unchanged. The utility scale is therefore not separately identified by choice data without normalizations.


## Numerical two-alternative benchmark

Suppose $V_A=1.2$ and $V_B=0.4$. Then $P_A=1/(1+e^{-0.8})\approx0.68997$, while $P_B\approx0.31003$. The odds ratio is $P_A/P_B=e^{0.8}\approx2.22554$. If a price rise lowers $V_A$ by $0.5$, its utility difference falls to $0.3$ and the predicted choice share becomes approximately $0.57444$. This is a model-based comparative-static calculation, not an observed purchase effect or a proof that people experience utility on an absolute cardinal scale.


## Independence of irrelevant alternatives

Basic multinomial logit imposes $P_A/P_B=\exp(V_A-V_B)$ independent of the attributes or presence of other options. If red and blue buses are near-perfect substitutes but an independent outside option is not, adding another color may inappropriately draw proportionally from all existing alternatives. This is the classic independence-of-irrelevant-alternatives limitation. Nested logit, mixed logit and flexible random coefficients can allow different substitution patterns, at the cost of added assumptions and computation. Researchers should avoid treating goodness of fit on existing alternatives as evidence that a new product’s market shares are identified.


## Estimation, experiments and selection

For independent individual choices, the log likelihood is the sum of logged modeled probabilities for selected alternatives. Alternative-specific price responses can be estimated if relevant variation exists and choice sets are measured. But a regression of choices on observed prices may be biased when unobserved product quality drives both price and demand. Randomly assigned prices can help identify local causal response in an experiment; extrapolating to an entirely new pricing regime still requires structural assumptions. Panel data allow stable random tastes and repeated decision-making to be modeled, but correlated errors and attrition must be addressed. The [behavioral field experiments](behavioral-field-experiments.md) article develops design-based causal effects separately.


## Welfare and interpretation

Logit consumer-surplus calculations require a monetary price coefficient, a defined population, and maintained utility assumptions. Unobserved choice-set restrictions, default friction or misinformation may make welfare interpretation particularly fragile. A lower willingness to choose an option does not prove it harms an individual’s well-being; constraints and attention can affect choice. The [consumer welfare](consumer-welfare.md) and [behavioral welfare](behavioral-welfare.md) entries distinguish structural welfare calculations from causal treatment effects. The model is also distinct from prospect theory, which imposes a reference-dependent value transformation rather than a particular random-error distribution.


## Problems and diagnostics

**Exercise 1.** Show that adding $7$ to $V_A$ and $V_B$ does not change either probability. **Solution:** multiplying numerator and denominator by $e^7$ cancels. **Exercise 2.** Compute the odds ratio when $V_A-V_B=.8$. **Solution:** approximately $2.22554$. **Exercise 3.** Why is it problematic to represent three almost identical products as independent logit errors? **Solution:** their diversion ratios may be far more concentrated among one another than IIA allows. **Exercise 4.** Is a fitted logit coefficient automatically causal? **Solution:** no; endogenous prices and selection can confound it.


## Research attribution

The foundation is [McFadden (1974), *Conditional Logit Analysis of Qualitative Choice Behavior*](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf), linked to the [2000 Nobel chapter](../chapters/2000.md). The numerical utilities are constructed for teaching, and the error normalization is explicit. Original empirical work requires detailed choice-set definitions, sampling weights and robustness to substitution patterns; a simple logit probability alone is not a credible behavioral welfare estimate.

## Further applications and identification safeguards

### Extension: substitution, elasticities and welfare

With a continuous price $p_A$ in systematic utility $V_A=\alpha_A-\eta p_A$ and $\eta>0$, the own-price derivative in binary logit is $\partial P_A/\partial p_A=-\eta P_A(1-P_A)$. For a baseline $P_A\approx.69$ and $\eta=.2$, the derivative is roughly $-.0428$ per unit price. It is a local probability response conditional on the utility and scale normalizations, not a structural demand elasticity for all markets. The discrete-choice compensating-surplus calculation often uses a log-sum term divided by a marginal utility-of-income parameter; it can be highly sensitive to assuming that parameter is constant across people. Choice probability and social welfare should never be treated as the same object.

### Extension: comparing estimators under context effects

Random assignment of the default alternative can change an estimated logit intercept even if the physical product attributes stay the same. One explanation is a switching cost; another is that defaults communicate expert recommendations. A simple logit coefficient on the default indicator does not distinguish the channels. Nested or mixed logit can relax substitution patterns but still requires reliable choice-set construction and exogenous variation for causal claims. With repeated choices, an unobserved stable taste term will correlate errors within person, so independent standard errors are generally unsuitable. Forecasts for newly introduced products may fail because consumers form new reference points or learn attributes that were unobserved in the estimation sample. Report out-of-sample calibration, uncertainty and welfare sensitivity rather than only classification accuracy.

### Additional diagnostic check

For a price coefficient measured in utility units per dollar, the implied willingness-to-pay conversion requires a stable and credible marginal utility of income. If the sample includes people with substantially different incomes, one common conversion coefficient may give misleading aggregate welfare. Random taste coefficients can help, but their assumed distribution matters in extrapolation. Counterfactual exercises should separate a change in an alternative’s observed attributes from a change in the feasible choice set or a change in market equilibrium prices. Each counterfactual involves different assumptions and may require separate evidence.

## Related concepts and study path

[behavioral field experiments](behavioral-field-experiments.md) · [behavioral welfare](behavioral-welfare.md) · [consumer welfare](consumer-welfare.md) · [endowment effect](endowment-effect.md) · [choice architecture](choice-architecture.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
