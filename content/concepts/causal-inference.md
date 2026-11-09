---
slug: causal-inference
title: "Causal inference and counterfactuals"
status: scholarly-editorial-revision-unreviewed
related_prize_years: [2021, 2024, 2019, 2000]
revision: v5.4
---

# Causal inference: counterfactual questions, identification and credible evidence

## Define the causal question before using data

**Causal inference** is the attempt to determine how an intervention changes an outcome compared with what would have happened *without that intervention* for the same target units. This is different from predicting outcomes or observing associations. A well-posed question specifies the intervention, alternative, outcome, population, timing, and whether one person's treatment can affect another person's outcome. For example, estimating the effect of offering training is not the same estimand as the effect of attending training or the effect of mandating training for everyone.

For binary treatment $D_i\in\{0,1\}$, define potential outcomes $Y_i(1)$ and $Y_i(0)$. Individual treatment effect is $\tau_i=Y_i(1)-Y_i(0)$; a population average treatment effect is

$$
ATE=E\left[Y_i(1)-Y_i(0)\right].
$$

Only one treatment state is usually realized for an individual, so both outcomes cannot be observed simultaneously at the same time. Under **consistency** and a well-defined treatment, observed outcome is $Y_i=D_iY_i(1)+(1-D_i)Y_i(0)$. Without a credible way to identify the missing counterfactual distribution, an average difference in observed outcomes need not measure a causal effect. See [instrumental variables](instrumental-variables.md), [natural experiment](natural-experiment.md), [difference-in-differences](difference-in-differences.md), [external validity](external-validity.md), and the [2021 Nobel chapter](../chapters/2021.md).

## The selection-bias decomposition

Define the average treatment effect on the treated as $ATT=E[Y(1)-Y(0)\mid D=1]$. Add and subtract the treated group's unobserved mean under no treatment to obtain

$$
\begin{aligned}
E[Y\mid D=1]-E[Y\mid D=0]
&=E[Y(1)\mid D=1]-E[Y(0)\mid D=0]\\
&=ATT+\{E[Y(0)\mid D=1]-E[Y(0)\mid D=0]\}.
\end{aligned}
$$

The term in braces is a selection difference in *untreated potential outcomes*. It can be positive, negative or zero, and is generally unobserved. Thus the raw comparison does not identify ATT unless this term vanishes by design or defensible assumptions. Even if it vanishes, ATT may differ from ATE when effects are heterogeneous across participants and nonparticipants.

The key question is not simply whether one can control for many covariates. It is whether a proposed adjustment set consists of suitable **pre-treatment causes** and blocks all relevant confounding paths without opening collider paths or removing part of the treatment effect through a mediator. Conditioning on post-treatment variables can bias an otherwise credible design.

## Assumptions behind standardization

For observational identification using measured pretreatment covariates $X$, a familiar sufficient set of assumptions is: **conditional exchangeability** $(Y(0),Y(1))\perp D\mid X$; **positivity** $0<P(D=1\mid X=x)<1$ wherever the target population has support; and **consistency** for a defined treatment version. Absence of interference is often added for the simple individual potential-outcomes notation. Under these conditions, an average causal effect can be identified by the standardization formula

$$
ATE=E_X\left[E[Y\mid D=1,X]-E[Y\mid D=0,X]\right].
$$

The inner expectations are observed conditional means; the outer expectation uses the **target population's** distribution of $X$. Exchangeability is not testable from treated-control balance alone, since unmeasured confounders may remain. Positivity can fail when particular kinds of people are never eligible for one of the two treatments. Consistency can fail as a useful approximation when the label “treatment” hides materially different interventions.

## Worked example 1: standardization versus a misleading mean difference

Suppose 60% of the target population is in a low-baseline-earnings group and 40% in a high-baseline-earnings group. Within the low group, the mean earnings are 12 if treated and 10 if untreated; within the high group, means are 30 if treated and 26 if untreated. Assume these differences identify causal effects *within each group* because conditional exchangeability holds. The stratum-specific effects are 2 and 4, so the population ATE is $.6(2)+.4(4)=2.8$.

Now suppose **80% of observed treated workers** are high-baseline, but **only 20% of observed untreated workers** are high-baseline. The raw observed treated mean is $.2(12)+.8(30)=26.4$, while the observed control mean is $.8(10)+.2(26)=13.2$. The naive difference is 13.2, far larger than the standardized ATE 2.8. The example's composition imbalances explain the discrepancy; neither value is real-world earnings evidence.

The ATT, weighting effects by treated-group composition, equals $.2(2)+.8(4)=3.6$. The treated group's counterfactual untreated mean is $.2(10)+.8(26)=22.8$. The selection term is $22.8-13.2=9.6$, and the decomposition checks: $ATT+\text{selection}=3.6+9.6=13.2$. This calculation demonstrates why one must label the **target estimand**, the adjustment population and the source of unconfoundedness instead of conflating ATT and ATE.

## Worked example 2: assignment, receipt and a local effect

Randomly offer a training program to 100 applicants and assign 100 to control. Suppose mean outcomes are 42 in the offer arm and 39 in control; the difference is $ITT_Y=42-39=3$ outcome units. If 75% of those offered attend and none of the controls attend, the corresponding treatment-receipt difference is $ITT_D=.75$. Under suitable additional assumptions—random offer, exclusion of direct offer effects, monotonic compliance, a nonzero first stage and no interference—the Wald ratio is $3/.75=4$. This represents an average receipt effect for **people whose participation was changed by the offer**, not automatically the effect for everyone.

Offering a program could itself improve morale, provide useful information or affect social networks, breaking the exclusion restriction. Attrition might also vary by arm, making the measured means incomparable even with initial randomization. Assignment to treatment and treatment actually received must not be silently merged.

## Research designs and their failure modes

Randomized trials make assignment independent of potential outcomes **in expectation** when properly implemented; finite samples may be imbalanced, and noncompliance, missing outcomes and spillovers complicate analysis. A difference-in-differences design requires a defensible counterfactual trend condition, not just comparable baseline levels. Regression discontinuity requires continuity of appropriate potential-outcome relationships at the cutoff and careful attention to manipulation and local interpretation. Instrumental variables require a relevant, exogenous instrument and credible exclusion; the resulting effect may be local to compliers. Structural models impose further functional and behavioral restrictions. These methods answer different questions and can be complementary.

Statistical significance does not establish identification. Very precise estimates can be precisely wrong if assumptions fail. Conversely, credible studies may have wide uncertainty intervals. Reporting should distinguish statistical sampling uncertainty from specification uncertainty, measurement problems, effect heterogeneity, publication selection, and external validity.

## Welfare, ethics and transportability

An intervention that increases average earnings by 3 could still cost more than 3 to provide, displace other workers, or harm a subgroup. Costs, distributional weights, spillovers, lost leisure, and long-term adjustment belong in a separate welfare calculation. Transporting effects to another location requires studying differences in treatment delivery, populations and institutions; a randomized estimate in one setting is not universally portable by virtue of randomization alone.

When interference is significant—vaccination, networks, environmental policy, market-level trade shocks—an individual's potential outcome may depend on others' assignments. One must redefine the estimand (such as a policy-level effect), model exposure, or use designs that address spillovers explicitly. The traditional two-potential-outcome shorthand is then inadequate on its own.

## Source-to-claim map

- [Rubin (1974), *Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies*](https://doi.org/10.1037/h0037350): potential-outcome treatment-effect research lineage and experimental/observational distinctions.
- [Hernán and Robins, *Causal Inference: What If*](https://miguelhernan.org/whatifbook): accessible treatment of consistency, exchangeability, positivity, and longitudinal identification assumptions; a methodological synthesis, not the origin of every design.
- [Angrist, Imbens and Rubin (1996)](https://doi.org/10.2307/2291629): causal interpretation of instrumental-variable estimates under imperfect compliance. The two worked examples above are synthetic and were not taken from these papers.

## Exercises with solutions

**Exercise 1.** If an observed treated-control difference is 6 and the untreated-potential-outcome selection term is +4, what is ATT? **Solution:** $ATT=6-4=2$; this is not necessarily ATE.

**Exercise 2.** With stratum population weights $.25$ and $.75$, and effects 8 and 0, what is ATE? **Solution:** $.25(8)+.75(0)=2$. Using weights from only treated participants instead would generally estimate a different quantity.

**Exercise 3.** If a randomized offer raises the outcome by 2 and uptake by $.5$, can $2/.5=4$ be called the ATE unconditionally? **Solution:** No. Under exclusion, monotonicity, random assignment and other IV conditions it is the effect for compliers, which may differ from population ATE.

## Editorial status

**Version 5.4 — substantive editorial revision, not a certified causal analysis.** The bibliographic identities and methodological scope of cited works were checked; examples were independently recalculated. No empirical dataset was analyzed and no claim that a particular observational design satisfies its assumptions has been established.
