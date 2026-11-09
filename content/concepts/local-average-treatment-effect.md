---
slug: local-average-treatment-effect
title: "Local average treatment effects: who an instrument identifies"
status: substantial-revision-unreviewed
related_prize_years: [2021]
revision: v3.4
---

# Local average treatment effects: who an instrument identifies

## 1. The parameter and the original result

The **local average treatment effect (LATE)** is the average causal effect of treatment for people whose treatment status changes because a particular instrument changes. It is neither the population average treatment effect (ATE) nor automatically the effect for everyone who actually receives treatment. The identification theorem of Imbens and Angrist (1994), developed in potential-outcomes terms with Angrist and Rubin (1996), changed how economists interpret instrumental-variables estimates under heterogeneous effects. See the [2021 Nobel chapter](../chapters/2021.md) and [instrumental variables](instrumental-variables.md).

An instrument might be a randomly assigned offer, a lottery win, or an eligibility rule; its value must not itself alter the outcome through unmodeled channels. The term **local** refers to the instrument-induced margin of treatment decisions, not necessarily a geographically small population. Different instruments can identify different groups of compliers and hence different causal averages even in the same population.

## 2. Derivation with principal strata

For binary instrument $Z\in\{0,1\}$ and binary treatment $D$, define potential receipt $D_i(1)$ and $D_i(0)$. Define outcome potentials $Y_i(d)$ under treatment receipt $d$. Assume: (a) $Z$ is independent of these potential variables; (b) **exclusion** so that $Z$ changes outcomes only by changing $D$; (c) **monotonicity**, $D_i(1)\ge D_i(0)$, ruling out defiers; and (d) a nonzero first stage.

Units fall into always-takers $(D(0),D(1))=(1,1)$, never-takers $(0,0)$, and compliers $(0,1)$ under monotonicity. Independence and exclusion imply

$$
E[Y\mid Z=1]-E[Y\mid Z=0]
=E[(Y(1)-Y(0))(D(1)-D(0))].
$$

For always-takers and never-takers, $D(1)-D(0)=0$. For compliers, it equals one. Similarly,

$$
E[D\mid Z=1]-E[D\mid Z=0]
=E[D(1)-D(0)]=P(\text{complier}).
$$

Therefore, under the assumptions,

$$
\frac{E[Y\mid Z=1]-E[Y\mid Z=0]}{E[D\mid Z=1]-E[D\mid Z=0]}
=E[Y(1)-Y(0)\mid D(1)>D(0)].
$$

This is the **Wald ratio**. The numerator alone is the intention-to-treat effect of assignment on the outcome; the denominator is the first-stage effect of assignment on receipt. The derivation depends critically on how the principal strata are defined and why monotonicity and exclusion apply in the particular institution. Principal-stratum membership is generally unobserved for individuals.

## 3. Fully worked synthetic example

Suppose an encouragement campaign changes program take-up from 20% to 60%; the first-stage difference is $0.60-0.20=0.40$. Suppose average earnings under assignment are 7.2 and 4.0 thousand currency units, a reduced form of $3.2$. Then

$$
\widehat{LATE}=\frac{7.2-4.0}{0.60-0.20}=
\frac{3.2}{0.4}=8\text{ thousand units}.
$$

Under monotonicity the share of compliers is 40%; the remaining population consists of always-takers and never-takers in unknown shares subject to the observed receipt rates. If there are no defiers, the observed 20% taking treatment without encouragement are always-takers, and 40% are compliers, leaving 40% never-takers. This decomposition is specific to the stylized binary setup.

If the true average gain for always-takers were 2 and for never-takers were 0, LATE would still equal 8. The population ATE would instead be $0.2(2)+0.4(8)+0.4(0)=3.6$. We cannot infer that ATE from the observed Wald ratio without additional assumptions or data about unobserved treatment responses. The different values are consistent with exactly the same instrument-specific complier effect.

## 4. Failure cases and weak instruments

**Exclusion failure:** if the encouragement directly boosts confidence and earnings by an additional $0.8$ thousand units even without training, the reduced form could be $3.2+0.8=4.0$, while the first stage stays $0.4$. Wald now reports $4/0.4=10$, overstating the assumed treatment effect for compliers of 8 by 2. A randomized instrument is not automatically an excluded instrument.

**Monotonicity failure:** suppose some individuals enroll only when *not* offered a program because the offer creates stigma. These defiers contribute negatively to the first-stage difference; the Wald ratio becomes a signed combination of complier and defier effects, not necessarily a convex mean. Checking whether uptake rises in every observable subgroup offers only a limited diagnostic, because counterfactual take-up for each person is not observed.

**Weak first stage:** if the encouragement changes receipt from 50% to 51%, a reduced form of 0.08 gives $0.08/0.01=8$, but estimation uncertainty can be enormous; a small denominator amplifies measurement noise. Standard confidence intervals derived under strong instruments can fail badly. Weak-IV robust procedures, careful first-stage reporting and instrument relevance diagnostics are essential.

**Spillovers:** if treated participants share training materials with untreated friends, exclusion or unit-level potential outcomes may fail. The effect of assignment can include spillovers even when one person's own receipt is unchanged. Specify what the instrument affects and what treatment means before naming a Wald ratio as a complier causal effect.

## 5. Empirical design, policy relevance, and interpretation

A published LATE study should provide institutional evidence for relevance, exclusion and monotonicity, the treatment and instrument distributions, a reduced-form estimate, a first-stage estimate with uncertainty, the target complier population, and possible channels that would violate exclusion. Present confidence intervals that respect weak instruments when necessary. Covariate-adjusted IV estimates require interpretation with their conditioning and weighting assumptions. With continuous instruments or multivalued treatments, a single simple binary-complier story usually no longer describes the parameter without extensions such as marginal treatment effects.

A policy maker may care about treatment for everyone eligible rather than the instrument-induced subset. A positive LATE for those who accept an offer is insufficient to show that mandatory participation benefits those who currently refuse. Selection into compliance can be economically informative: people with high time costs may be reluctant even if the program works for less-constrained people. External validity requires explaining which incentive margins a proposed policy would move.

## 6. Exercises and research pointers

**Problem A.** Assignment raises receipt from 0.25 to 0.55 and outcome from 10 to 11.5. **Solution:** first stage $0.30$, reduced form $1.5$, $LATE=1.5/0.30=5$ under the IV assumptions.

**Problem B.** If encouragement produces an outcome effect directly equal to 0.6 and a first stage of 0.3, what happens? **Solution:** Wald includes an upward contribution of $0.6/0.3=2$ above the treatment-induced complier effect.

**Problem C.** Explain why a high estimate for compliers does not by itself imply a high ATE. **Solution:** always-takers and never-takers may have different treatment gains; the instrument reveals their compliance types only indirectly, not their missing treatment outcomes.

**Source map:** Imbens and Angrist (1994), *Identification and Estimation of Local Average Treatment Effects* ([Stanford journal record](https://www.gsb.stanford.edu/faculty-research/publications/identification-estimation-local-average-treatment-effects); [NBER working version](https://www.nber.org/papers/t0118)) establishes the instrumental-treatment-effect interpretation. Angrist, Imbens and Rubin (1996) develop the noncompliance potential-outcomes formulation ([Harvard repository](https://dash.harvard.edu/entities/publication/73120378-82c1-6bd4-e053-0100007fdf3b)). All quantities above are invented demonstrations and not estimates from either article. Paper-specific empirical reproduction and specialist proof review are not complete.

**Related:** [Instrumental variables](instrumental-variables.md) · [ITT](intention-to-treat.md) · [Randomized trials](randomized-controlled-trial.md) · [Natural experiment](natural-experiment.md) · [External validity](external-validity.md) · [2021 chapter](../chapters/2021.md).

### Interpretation across policy changes

Consider two separate instruments for training attendance: a bus subsidy and an email invitation. The subsidy may change participation among people with transportation constraints, whereas the email may change participation among people who were unaware of the program. Even if both pass the identifying assumptions, their Wald ratios need not agree because their complier populations differ. Do not pool those ratios blindly into a universal training effect. Heterogeneous effects, instrument-specific treatment margins, measurement error in receipt, and uncertainty about who is induced all affect how an IV result should guide policy. A transparent report should present both the numerator and denominator, not just the ratio.

*Provenance: educational reconstruction, Version 3.4; unreviewed.*
