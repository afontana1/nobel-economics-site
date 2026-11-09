---
slug: natural-experiment
title: "Natural experiments: as-if random variation and credible counterfactuals"
status: substantial-revision-unreviewed
related_prize_years: [2021]
revision: v3.4
---

# Natural experiments: as-if random variation and credible counterfactuals

## 1. Definition and research lineage

A **natural experiment** is a change in exposure created by an event, administrative rule, geographical boundary, institutional lottery, or other mechanism outside the analyst's deliberate assignment. The phrase is **not a guarantee of randomization**. A policy adopted because officials anticipate economic conditions may be endogenous even when the researcher did not choose its timing. The analyst must argue why the change approximates a usable experiment for a specified effect and population.

The modern design tradition connects Campbell's quasi-experiment work, [difference-in-differences](difference-in-differences.md), [instrumental variables](instrumental-variables.md), and regression discontinuity. Card's empirical labor research and Angrist and Imbens's treatment-effect interpretation were central to the [2021 Nobel chapter](../chapters/2021.md). Each design answers a different question. An event that simply happens before an outcome is neither automatic identification nor a substitute for a control group.

## 2. Formalizing as-if assignment

Let $Z_i$ indicate exposure to an institutional shock and $Y_i(z)$ the corresponding potential outcome. For a clean *assignment effect*, the condition is

$$
\{Y_i(0),Y_i(1)\}\perp Z_i
$$

in the relevant population, or conditional independence given genuinely pre-shock attributes $X_i$. Under this assumption, positive probability of both assignments, consistency and no interference, a difference in conditional means identifies the average effect of $Z$. But the event may primarily alter *treatment take-up* $D_i$, and then $Z$ is an instrument rather than treatment itself. Exclusion additionally requires that $Z$ affect $Y$ only through the specified $D$, a much stronger statement than 'the shock was outside researchers' control.'

Consider a threshold-based rule with running variable $R_i$ and cutoff $c$. A sharp regression-discontinuity estimand is

$$
\tau_{RD}=\lim_{r\downarrow c}E[Y\mid R=r]-
\lim_{r\uparrow c}E[Y\mid R=r],
$$

where the first limit approaches the cutoff from the treated side. Causal interpretation needs continuity of potential-outcome expectations at the threshold absent treatment, no precise manipulation around the boundary, and correctly defined local treatment. The estimand applies **near the threshold**, not to every eligible household. In a fuzzy design the ratio of discontinuities in outcome and receipt has a local complier interpretation under additional assumptions.

## 3. Synthetic lottery and threshold examples

Suppose a city awards 100 scarce training slots through a fair lottery among 200 applicants. Average employment six months later is 62% among winners and 54% among losers. The assignment effect is $0.62-0.54=0.08$, or **8 percentage points**. The population is applicants, not all city residents. If only 80% of winners enroll while 20% of losers obtain similar training, the treatment first stage is $0.80-0.20=0.60$. Under strong IV assumptions, the local effect of actually receiving training is $0.08/0.60\approx0.1333$, or **13.33 percentage points** for compliers. Neither figure is inferred causally from these constructed means without the stated randomization and exclusion conditions.

For a cutoff example, suppose students with scores just above 70 receive tutoring. Extrapolated conditional mean grades at the cutoff are 75 just above versus 71 just below; the discontinuity is 4 grade points. If students can manipulate the eligibility score or an additional scholarship also begins at 70, the jump is not clean evidence of tutoring's isolated effect. The relevant diagnostics include bunching of scores, covariate discontinuities, alternative bandwidths and functional-form sensitivity. Never extrapolate a locally estimated jump to scores far from 70 without a structural or transport argument.

## 4. Classification matters: experiment versus instrument

A weather shock may change agricultural incomes, migration, government aid and health simultaneously. If used as an instrument for income in a health regression, its direct health effects violate exclusion. A political boundary may simultaneously alter taxes, school funding, policing and local amenities, so comparing homes on either side estimates a *bundle* unless the identifying contrast isolates a single margin. Similarly, the timing of a policy reform may reflect lobbying by already-growing firms. A calendar date does not magically randomize policy adoption.

A useful design table should specify: (i) who could have been exposed; (ii) how exposure was assigned; (iii) what exactly changed; (iv) whose potential outcomes are comparable; (v) which outcome horizons are credible; and (vi) what other channels accompany exposure. Placebo outcomes expected not to react can challenge the story, though a null placebo is not proof. Negative-control groups, density checks at thresholds and falsification dates are tests of implications, not tests of all unobserved assumptions.

## 5. Inference, institutional detail, and interpretation

Measurement can invalidate an otherwise persuasive contrast. When a rule is based on a score rounded in administrative records, the actual assignment threshold may differ from the observed cutoff. Outcomes observed only among surviving firms produce selection problems. Area-level treatments create geographic correlation; school-level lotteries with siblings can create cross-unit dependence. Report assignment units, policy dates, data vintage and any discretion in applying the rule. A local comparison requires a sufficiently narrow neighborhood for comparability and sufficient observations for precision; both are empirical judgments.

Unexpected shocks may have *anticipation effects*: agents can purchase assets or change school enrollment after an announcement but before implementation. A pre-policy outcome measured after the announcement is already partially treated. In repeated event studies, changing composition can create apparent effects when the units under observation differ after treatment. Institutional histories and archival evidence often determine whether an 'exogenous shock' narrative is plausible.

The policy counterfactual must distinguish average effects under a narrow shock from the outcome of a deliberate permanent policy. A lottery's effect on 100 participants may depend on slots being scarce; scaling to all eligible residents changes congestion and market prices. The measured estimate need not predict that equilibrium. [External validity](external-validity.md) is an independent part of the research argument.

## 6. Exercises, counterexample, and sources

**Problem A.** Lottery-winner outcome is 18, loser outcome 14, and program receipt rates are 0.6 and 0.1. **Solution:** assignment ITT $=4$, treatment first stage $=0.5$, complier Wald effect $=8$ under independence, exclusion, monotonicity and relevance.

**Problem B.** A policy is introduced when unemployment spikes. Is comparing before and after an as-if randomized experiment? **Solution:** not without a defensible counterfactual. Adoption responds to the very outcome being studied; consider a suitable comparison group and design.

**Problem C.** A threshold affects both tutoring and school admission. Can a grade-score jump be called the isolated tutoring effect? **Solution:** generally no; joint interventions obstruct that attribution unless additional information or design separates them.

**Original-research routes:** Card and Krueger (1994) illustrate a nonrandomized policy comparison ([NBER](https://www.nber.org/papers/w4509)); Angrist, Imbens and Rubin (1996) clarify instrumental assignment and noncompliance ([Harvard repository](https://dash.harvard.edu/entities/publication/73120378-82c1-6bd4-e053-0100007fdf3b)); Lee and Lemieux (2010) present conditions and practical checks for regression discontinuity ([journal](https://pubs.aeaweb.org/doi/10.1257/jel.48.2.281)). The lottery and threshold numbers above are newly constructed, not evidence from these papers. Research fidelity and original-study replication remain unverified.

**Related:** [Causal inference](causal-inference.md) · [DiD](difference-in-differences.md) · [LATE](local-average-treatment-effect.md) · [Counterfactual identification](counterfactual-identification.md) · [2021 Nobel chapter](../chapters/2021.md).

*Provenance: educational reconstruction, Version 3.4; unreviewed.*
