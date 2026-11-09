---
slug: behavioral-field-experiments
title: "Behavioral field experiments: randomization, mechanisms and policy transport"
related_years: [2002, 2017, 2019]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Behavioral field experiments: randomization, mechanisms and policy transport

**Core question.** ITT, standard errors, mechanisms, clustered assignment and welfare. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## From a behavioral hypothesis to a research design

Behavioral field experiments investigate how information, attention, defaults, social norms, incentives or decision contexts influence real choices outside an entirely abstract laboratory setting. The distinguishing feature is an explicit experimental or quasi-experimental comparison, not the mere observation of an unusual choice. Randomization can identify an average effect of treatment assignment when implemented correctly, but it does not automatically reveal the mental mechanism causing the effect. An invitation, default, advertisement or reminder can change several dimensions at once. A rigorous study therefore defines the causal estimand, treatment implementation, measurement calendar and plausible mechanisms before analyzing results.


## Potential outcomes and the treatment contrast

For individual $i$, let $Y_i(1)$ denote the potential outcome under treatment and $Y_i(0)$ the outcome under control. With randomized assignment $Z_i$, consistency and no interference, a difference in average observed outcomes estimates

$$
 \tau=E[Y_i(1)-Y_i(0)],\qquad\widehat\tau=\overline Y_1-\overline Y_0.
$$

This **intention-to-treat** effect may differ from the causal effect of actually taking up treatment. If participants ignore a message or cannot access the offer, the assignment effect can be small even when an effective treatment is beneficial to compliers. Noncompliance adjustments require further assumptions; randomized assignment should not be described as random treatment receipt when uptake is voluntary.


## Numerical illustration and uncertainty

Imagine two groups of $200$ people independently assigned a simplified savings reminder or no reminder. Observed uptake is $62\%$ versus $50\%$, giving $\widehat\tau=.12$, or twelve percentage points. Under independent Bernoulli observations, a plug-in standard error is

$$
 \widehat{SE}=\sqrt{\frac{.62(.38)}{200}+\frac{.50(.50)}{200}}\approx0.04928.
$$

An approximate 95% normal interval is $0.12\pm1.96(0.04928)$, about $(.0234,.2166)$. This illustration is wholly synthetic; a real trial would consider randomization blocks, attrition, cluster assignment, finite-sample procedures and the pre-specified primary endpoint.


## Mechanism tests require more than randomization

A reminder may increase savings because it improves attention, but it may also change beliefs about deadlines, signal monitoring, raise perceived trust or merely increase salience of a subsidy. To distinguish these explanations, a factorial experiment could vary message timing, factual content and incentives. Even then causal mediation requires stronger assumptions about the mediator and its measurement. A placebo reminder can control for contact without controlling for every change in perceived obligations. Researchers should preregister mechanism hypotheses where possible and report the intervention as actually delivered, not just its intended psychological interpretation.


## Design threats: clustering and spillovers

When randomization occurs by school, village, workplace or household, outcomes within units may be correlated. Treating each person as independent produces exaggerated precision. The relevant standard errors often need cluster-level adjustments, and a small number of clusters may require randomization inference or specialized corrections. Treatment can spill from recipients to controls through conversation, competition or shared resources; contamination changes the estimand. Effects may also depend on whether a program is offered to a few individuals or rolled out universally. Such equilibrium effects are outside the reach of a simple two-arm comparison unless the design explicitly varies saturation.


## Behavioral welfare and external validity

Observed take-up is a behavior, not an unambiguous welfare measure. A program might encourage savings while increasing overdraft penalties among cash-constrained people. Welfare analysis should measure final resources, fees, autonomy, misunderstanding, mental health and distribution of effects, not only successful enrollment. Results from a short experiment with one bank and incentive schedule may not transport to another country or institution. Market experience can also change treatment effects over time; List’s [2003 study](https://doi.org/10.1162/00335530360535144) of endowment anomalies illustrates why context matters. The [behavioral welfare](behavioral-welfare.md) and [external validity](external-validity.md) pages expand these issues.


## Exercises and design checklist

**Exercise 1.** Compute the experimental uptake difference: $0.62-0.50=0.12$. **Exercise 2.** Under independent Bernoulli sampling, is a $0.12$ difference distinguishable from zero at a rough 5% normal threshold? **Solution:** $0.12/.04928\approx2.44$, so yes under this calculation, subject to design assumptions. **Exercise 3.** Why might assigning villages but analyzing independent people overstate precision? **Solution:** within-village outcomes share shocks and networks. **Exercise 4.** What else is required to claim the mechanism is reduced present bias? **Solution:** evidence isolating present bias from attention, beliefs and constraints.


## Primary source and reporting boundary

[Duflo, Glennerster and Kremer (2007)](https://doi.org/10.1016/S1573-4471(07)04061-2) is a methodological research toolkit; [List (2003)](https://doi.org/10.1162/00335530360535144) is an example of field evidence on economic choice. The hypothetical savings trial above is not drawn from either dataset. Related Nobel material includes [2002](../chapters/2002.md), [2017](../chapters/2017.md) and [2019](../chapters/2019.md). A publication-ready trial must provide a protocol, sampling frame, attrition analysis, pre-analysis plan, ethics review as appropriate, and reproducible data and code.

## Further applications and identification safeguards

### Extension: designing a factorial test of mechanism

Imagine a two-by-two design that randomizes whether a message is a reminder and whether it contains a peer-comparison statement. Four groups permit separate estimation of each component and an interaction, rather than attributing the whole effect of a bundled message to social norms. The design requires enough units per arm, a predeclared outcome and clear randomization procedures. If different arms change both information and perceived surveillance, the interaction estimate still does not isolate a unique psychological mechanism. Researchers can ask participants about beliefs, but post-treatment survey responses may themselves be shaped by the intervention. Distinguishing psychological pathways requires triangulation with design manipulations and behavioral outcomes.

### Extension: reporting a credible result

A reproducible study should release or document the assignment algorithm, inclusion criteria, treatment delivery records, original outcome definition and treatment dates. Outcomes measured after selective attrition require bounds or justified missing-data assumptions. If researchers test many behavioral endpoints, unadjusted significance thresholds can yield false positives; pre-analysis plans and multiplicity-aware reporting improve interpretation. Ethical constraints matter: a messaging experiment involving debts or welfare eligibility should not mislead people about legal rights. Policy transport demands replication in diverse settings and measurement of costs, distribution and unintended responses. A statistically significant twelve-point take-up effect can be valuable, but by itself it does not establish increased long-run welfare or a universal behavioral law.

### Additional diagnostic check

Randomization-based confidence intervals also depend on the implementation and finite sample. If one hundred people form each treatment group but entire neighborhoods are assigned together, using the nominal individual sample size will exaggerate precision. Analysts should record the randomization unit at design time, assess possible spillovers, and report which treatment contrast was prespecified. A null effect may be informative if compliance and measurement were strong, but a noisy small trial cannot establish that a behavioral mechanism is absent everywhere. Study quality is not proportional to the number of statistically significant endpoints.

## Related concepts and study path

[randomized controlled trial](randomized-controlled-trial.md) · [cluster randomization](cluster-randomization.md) · [external validity](external-validity.md) · [behavioral welfare](behavioral-welfare.md) · [endowment effect](endowment-effect.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
