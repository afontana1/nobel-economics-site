---
slug: randomized-controlled-trial
title: "Randomized controlled trials: assignment, estimation, and threats to design"
status: substantial-revision-unreviewed
related_prize_years: [2019, 2021]
revision: v3.4
---

# Randomized controlled trials: assignment, estimation, and threats to design

## 1. What the experiment identifies

A **randomized controlled trial** (RCT) assigns eligible units to an offer or intervention using a known random mechanism. Under consistency, no relevant interference, and complete follow-up, random assignment makes treated and untreated potential outcomes comparable **in expectation**. It does not guarantee identical groups in the realized sample or protect a study from implementation failure. Economic experiments operate under budget, organizational, ethical and equilibrium constraints, so the meaning of the treatment must be specified precisely.

The potential-outcomes logic has roots in Neyman's analysis of experiments and Rubin's modern causal framework. Duflo, Glennerster and Kremer's 2007 toolkit develops design and analysis in development economics; Banerjee, Duflo and Kremer's 2019 Nobel recognition highlights experimental approaches to poverty research. See the [2019 chapter](../chapters/2019.md), [causal inference](causal-inference.md), and the separate article on [experimental economics](experimental-economics.md) for induced-value market laboratories.

## 2. Finite-population derivation and uncertainty

For a fixed eligible population of $N$ units, let $Y_i(1)$ and $Y_i(0)$ be fixed potential outcomes, and $Z_i$ the random assignment, with exactly $n_1$ treated and $n_0=N-n_1$ controls. The finite-population average treatment effect is

$$
\tau_N=\frac1N\sum_{i=1}^N[Y_i(1)-Y_i(0)].
$$

Under complete randomization, every unit has assignment probability $n_1/N$. Therefore the difference in observed arm means,

$$
\widehat\tau=\frac1{n_1}\sum_iZ_iY_i-
\frac1{n_0}\sum_i(1-Z_i)Y_i,
$$

satisfies $E_Z[\widehat\tau]=\tau_N$. Expectation $E_Z$ is taken over the assignment mechanism while holding potential outcomes fixed. This is a **design-based**, not model-based, argument. Its exact finite-population variance under complete randomization is

$$
\mathrm{Var}_Z(\widehat\tau)=\frac{S_1^2}{n_1}+
\frac{S_0^2}{n_0}-\frac{S_\tau^2}{N},
$$

where $S_1^2,S_0^2$ are finite-population outcome variances and $S_\tau^2$ is the variance of unit treatment effects. Since no unit reveals both potential outcomes, $S_\tau^2$ is generally not identified. Omitting its nonnegative term gives the classical conservative variance estimate in this design. Under unequal assignment probabilities, stratification, or clusters, reproduce the actual assignment mechanism rather than borrowing this formula uncritically.

## 3. Numerical assignment and precision

Construct an experiment with 80 program offers and 80 controls. At follow-up, the mean score in the offer arm is 52 and the control mean is 47, yielding an intention-to-treat estimate of $5$ score points. Suppose each arm has a sample outcome variance of $100$, with independent unit-level randomization and no complicated design. Then

$$
\widehat{SE}=\sqrt{100/80+100/80}=\sqrt{2.5}\approx1.581.
$$

A conventional normal approximation gives $5\pm1.96(1.581)$, approximately $[1.90,8.10]$. This constructed interval illustrates uncertainty arithmetic; a real trial should follow its randomization distribution, outcome distribution, finite-sample conditions, and analysis plan. The arm difference does not automatically measure the causal effect of *taking up* the program when only some people comply.

A rough pre-design calculation under equal arm sizes, common variance $\sigma^2$ and a target detectable difference $\delta$ uses

$$
n_{\text{per arm}}\approx\frac{2\sigma^2(z_{1-\alpha/2}+z_{1-\beta})^2}{\delta^2}.
$$

With $\sigma=10$, target $\delta=5$, and normal quantiles $1.96$ and $0.84$, this is $2(100)(2.8)^2/25=62.72$, so about **63 per arm** before attrition or design effects. It is a planning approximation, not a power guarantee; multiple testing, cluster dependence, treatment heterogeneity and covariates alter the actual calculation.

## 4. Failure modes and design choices

**Selective attrition:** imagine 20 of 80 treated participants drop out, especially those with low outcomes. The observed treated mean among 60 survivors can be biased upward even if assignment was initially perfect. Reporting baseline covariate balance is not a sufficient response; compare missingness rates by arm, recover outcomes when possible, and conduct credible bounds or sensitivity analysis. Imputing missing outcomes using only optimistic assumptions is not validation.

**Noncompliance:** assignment $Z$ and treatment received $D$ differ. The arm difference estimates the effect of *assignment*, not the average effect of treatment received. Under exclusion, random assignment, relevance, and monotonicity, the assignment can serve as an instrument identifying a complier-specific [LATE](local-average-treatment-effect.md). Per-protocol comparisons of compliers against noncompliers ordinarily destroy the randomized comparison.

**Interference:** tutoring one student may alter classmates' achievement, or deworming one child may change infection risk for nearby children. Stable individual potential outcomes indexed only by own treatment are then incomplete; consider [cluster randomization](cluster-randomization.md), saturation designs and explicitly measured spillovers.

**Multiple versions and consent:** the treatment offered by a charismatic project team may not match routine government rollout. Excluding those who decline enrollment can change the target population. Institutional review, informed consent, and genuine equipoise matter independently from statistical efficiency.

## 5. Analysis before seeing the outcomes

A reproducible trial specifies its sampling frame, randomization unit, treatment allocation probability, primary outcomes, measurement timing, handling of multiple hypotheses, missingness plan, compliance recording and clustering. Registering hypotheses can deter selective outcome reporting, but exploratory analysis is legitimate when labeled as such. Covariate adjustment based on pre-treatment variables can improve precision; adjusting for post-treatment variables can break the causal interpretation. Stratified designs should respect the original blocks in analysis; clustered assignment needs cluster-aware uncertainty and sufficiently many independent clusters.

Effect size and welfare are distinct. An education intervention may raise test scores modestly but cost far less than alternatives. Conversely, a precisely estimated improvement in a narrowly selected sample might not justify expensive scale-up. Transporting an estimate across countries or years depends on program delivery, baseline risk, prices, policy environment and who participates; see [external validity](external-validity.md). Replicating randomization does not replicate the institutional setting.

## 6. Solved exercises and research ledger

**Exercise A.** Offered and control means are 63 and 57, respectively. **Solution:** the ITT is $63-57=6$ outcome units. If take-up differs across arms by $0.75$ and exclusion/monotonicity hold, the illustrative Wald effect for compliers would be $6/.75=8$, not a universal treatment effect.

**Exercise B.** A researcher randomizes at the school level but reports individual-independent standard errors. **Solution:** clustering at the assignment level matters because common teachers, administrators and shocks make pupils in one school dependent.

**Exercise C.** Does a p-value below 0.05 imply a socially efficient program? **Solution:** no. Identification, estimation uncertainty, external validity and welfare accounting are separate questions.

**Source-to-claim map:** Random-assignment design and practical field-trial concerns: Duflo, Glennerster and Kremer, *Using Randomization in Development Economics Research: A Toolkit* ([MIT working-paper record](https://dspace.mit.edu/entities/publication/a9c74e8f-f0ed-4de2-a2f3-29ce3a09ad4a), [2007 Handbook chapter](https://www.sciencedirect.com/science/article/pii/S1573447107040612)). Prize attribution: [2019 Nobel release](https://www.nobelprize.org/prizes/economic-sciences/2019/press-release/). The equations above are textbook finite-population derivations, not quotations from these sources. Field-survey protocol and numerical examples are synthetic; original trial replications are pending.

**Connected:** [ITT](intention-to-treat.md) · [LATE](local-average-treatment-effect.md) · [Cluster randomization](cluster-randomization.md) · [External validity](external-validity.md) · [2019 Nobel chapter](../chapters/2019.md).

### Randomization inference and the analysis population

For a sharp null that treatment changes no unit's outcome, a randomization test can recompute the test statistic over all assignments allowed by the actual design. This tests the sharp null, not directly the same composite average-effect null usually assessed by a normal confidence interval. When outcomes are skewed, assignment is blocked, or samples are small, the distinction can matter. Report precisely who was randomized: if enrollment required consent before the lottery, the causal target is the consenting sample. Including late joiners because they received treatment creates post-randomization sample selection. Report the planned estimand before adding subgroup analyses; a subgroup selected because it appeared significant often requires multiplicity correction and independent replication.

*Provenance: original educational reconstruction, Version 3.4; unreviewed.*
