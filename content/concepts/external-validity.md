---
slug: external-validity
title: "External validity, transportability, and scaling economic evidence"
status: substantial-revision-unreviewed
related_prize_years: [2019, 2021]
revision: v3.4
---

# External validity, transportability, and scaling economic evidence

## 1. What transportability asks

**External validity** concerns whether a causal effect identified in one study setting predicts outcomes for another population, policy version, or historical period. Internal validity asks whether the original design identifies its chosen effect; external validity asks how that effect changes when the intervention and environment change. They are related, not interchangeable. Donald Campbell's work on validity threats helped formalize this distinction long before modern field experimentation. The [2019 Nobel chapter](../chapters/2019.md) discusses randomized evaluation in development economics, while the [2021 chapter](../chapters/2021.md) addresses credible causal inference from natural experiments.

A precise trial effect among volunteers in a single district cannot simply be multiplied by the number of eligible individuals nationwide. Differences in baseline resources, teacher training, prices, network spillovers, political enforcement, and the decision to join may change individual treatment effects and market equilibrium. **Transportability is an empirical and structural claim**, not a reward for small p-values.

## 2. Deriving population reweighting

Let $S_i=1$ indicate study membership and $S_i=0$ membership in a target population. For treatment $D\in\{0,1\}$, let $\tau(x)=E[Y(1)-Y(0)\mid X=x,S=1]$. Suppose treatment is randomized within the study, effect heterogeneity is adequately captured by measured **pre-treatment** covariates $X$, and selection exchangeability for effects holds:

$$
E[Y(1)-Y(0)\mid X=x,S=1]
=E[Y(1)-Y(0)\mid X=x,S=0].
$$

Also require overlap: every target covariate profile with positive probability has a chance of appearing in the study. Then the target average treatment effect is

$$
ATE_{target}=\int \tau(x)\,dF_{target}(x).
$$

For discrete strata this is $\sum_x P_{target}(X=x)\tau(x)$. The target covariate distribution—not the study's distribution—determines the weighting. An inverse-odds sampling weight can be proportional to $P(S=0\mid X)/P(S=1\mid X)$; its exact normalization and sampling scheme matter. When only a selected range of $X$ appears in the study, extrapolation outside support cannot be identified by reweighting alone.

## 3. Full synthetic stratification example

Imagine an experiment that separately estimates effects of $4$ points for rural households and $1$ point for urban households. The study sample is 70% urban and 30% rural, so its sample-weighted effect is $0.7(1)+0.3(4)=1.9$ points. The intended national target is only 20% urban and 80% rural. Under conditional effect transportability, the national effect is instead

$$
ATE_{national}=0.2(1)+0.8(4)=3.4.
$$

If a reader quoted the experimental 1.9 as the national effect, the discrepancy of $1.5$ points would arise from population composition even though every stratum-specific estimate was correct. Conversely, if rural delivery quality deteriorates during scale-up and the rural effect drops from 4 to 2, the true scaled weighted average would become $0.2(1)+0.8(2)=1.8$. Covariate reweighting alone cannot discover an effect change caused by the rollout itself.

For a second illustration, suppose a small tutoring program raises student scores by 6 points at a cost of 10 units per student. Doubling participating schools might raise hiring costs or reduce tutor quality. The original cost-effectiveness ratio $6/10=0.6$ score points per cost unit ceases to be an adequate projection when the marginal cost and marginal effect shift. Report both the scale and the implementation technology.

## 4. Why treatment effects differ across places

Heterogeneity may come from *moderators*: age, initial achievement, local prices, bureaucratic capacity, or baseline access to services. Measured heterogeneity can guide reweighting, but unmeasured differences remain. Trial sites are often chosen for good partnerships and reliable data; these features may be complements to the treatment. Program operators may be unusually skilled early adopters. A successful pilot can select locations where the policy is already most promising.

Interference changes estimands even when individual response functions stay constant. Vaccination, information networks, tutoring and labor-market training may generate spillovers. A saturation rate of 10% need not forecast the effect of universal treatment because neighborhood exposure and competition change. In general equilibrium, a training program may raise the income of participants by reallocating jobs from nonparticipants; economy-wide gains may be less than the sum of partial-equilibrium gains. Treat a market-wide rollout as a new intervention requiring either fresh variation or a defensible structural model.

Policy changes can also create **different versions of treatment**. An intervention delivered by an NGO with intensive monitoring may not correspond to a routine public program. Whether a target effect is meaningful therefore depends on specifying staff training, dosage, enforcement, subsidies and substitution between services. 'Same program name' is not the same causal treatment.

## 5. A defensible generalization workflow

First state the target population and policy decision: is the issue effect among low-income households next year, effects under national expansion, or welfare across all taxpayers? Second document selection into original sites and participation. Third investigate pre-treatment effect modifiers and whether the target contains unsupported profiles. Fourth reweight or model stratum effects with uncertainty propagation. Fifth conduct sensitivity analysis for unobserved moderators and implementation changes. Sixth track price, migration and spillover channels that may invalidate individual-level extrapolation. Independent replication in varied sites can reveal how effect estimates respond to context, but an average across studies must explain its weighting and study-selection process.

A useful design distinguishes *transporting an effect* from *transporting the sign of an effect*. Two studies may both report positive effects but with very different sizes; a decision can still reverse if implementation costs differ. Also distinguish a treatment effect on a proxy outcome from a welfare improvement: a test-score increase is not itself a monetary valuation, and a consumption rise might reflect costly borrowing rather than improved long-run welfare.

## 6. Exercises and original-source trail

**Problem A.** Two strata have effects $(2,10)$, sample weights $(0.8,0.2)$ and target weights $(0.3,0.7)$. **Solution:** sample effect $=0.8(2)+0.2(10)=3.6$; target effect $=0.3(2)+0.7(10)=7.6$ if effects transport within strata.

**Problem B.** A new country contains farms with technology never observed in any trial site. Does propensity-score reweighting identify the target effect? **Solution:** no. Positivity/support fails, so a model or new experiment is needed.

**Problem C.** Training raises participant earnings but lowers earnings of competing workers. Can the participant ATE be multiplied by national program size to infer net social welfare? **Solution:** no. Displacement, fiscal cost, prices, and spillovers enter the policy counterfactual.

**Source-to-claim map:** Campbell (1957) supplied an early validity framework ([historical paper](https://rogosateaching.com/somgen290/campbell_1957.pdf)). Duflo, Glennerster and Kremer (2007) discuss field-trial implementation and inference ([Handbook record](https://www.sciencedirect.com/science/article/pii/S1573447107040612)); Miguel and Kremer (2004) study treatment externalities ([research record](https://emiguel.econ.berkeley.edu/research/worms-identifying-impacts-on-education-and-health-in-the-presence-of-treatment-externalities/)). The numerical examples are synthetic transport calculations, not results of these studies. Full source verification and empirical reanalysis remain outstanding.

**Related:** [RCT](randomized-controlled-trial.md) · [Cluster randomization](cluster-randomization.md) · [ITT](intention-to-treat.md) · [Natural experiment](natural-experiment.md) · [2019 chapter](../chapters/2019.md).

### Decision thresholds and value of new evidence

External-validity uncertainty can matter more than sampling uncertainty when effects are highly context-dependent. Suppose a program costs 3 points of resources per beneficiary and the projected benefit ranges from 1.8 to 3.4 across credible delivery conditions. A precise estimate of 3.4 in the original sample does not settle a nationwide investment decision: the relevant forecast may straddle the cost threshold. Piloting in a representative high-risk subgroup, measuring implementation fidelity, and observing spillovers can have more decision value than adding another thousand observations to the original favorable site. Report scenarios without quietly assigning them invented probabilities.

*Provenance: independently written teaching example, Version 3.4; unreviewed.*
