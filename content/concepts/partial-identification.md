---
slug: partial-identification
title: "Partial identification: bounds, assumptions, and policy decisions"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [1998, 2019, 2021]
---

# Partial identification: learning a credible set instead of a single number

**Definition.** A parameter is *point identified* if the observable distribution and maintained assumptions determine one value. It is *partially identified* if the same information restricts it to a set of values. The identified set differs fundamentally from a confidence interval: the former describes what population data can theoretically pin down under assumptions; the latter also reflects sampling uncertainty around that set. A narrow confidence interval around a misspecified point estimator is not a substitute for an honest identified set.

## 1. Potential outcomes with only one observed outcome

Let $Y(1)$ and $Y(0)$ be potential outcomes, $D$ treatment, and observed $Y=DY(1)+(1-D)Y(0)$. Without random assignment or comparability assumptions, the unobserved counterfactual mean in each group is unknown. Suppose $Y(d)\in[0,1]$, let $p=P(D=1)$, and define observed group means $m_1=E[Y\mid D=1]$ and $m_0=E[Y\mid D=0]$. ATE equals $E[Y(1)]-E[Y(0)]$. Without cross-group restrictions, bounds follow from the missing potential outcomes:

$$
E[Y(1)]\in[pm_1,pm_1+1-p],\quad E[Y(0)]\in[(1-p)m_0,(1-p)m_0+p].
$$

Subtracting the worst- and best-case endpoints yields the rectangular bound:

$$
ATE\in[pm_1-(1-p)m_0-p,\;pm_1+1-p-(1-p)m_0].
$$

These are assumption-light bounds for binary-scaled outcomes; they are not the tightest bounds under every conceivable joint restriction. Under random assignment and well-observed outcomes, the two observed treatment-group means directly identify the ATE, illustrating why design matters more than estimator complexity.

## 2. Exact numerical construction

Take a synthetic population with $p=.4$, $m_1=.7$, and $m_0=.5$. Then $E[Y(1)]\in[.28,.88]$ and $E[Y(0)]\in[.30,.70]$, giving:

$$
ATE\in[.28-.70,\,.88-.30]=[-.42,.58].
$$

The set spans substantial harm and benefit, despite the observed treated-versus-untreated difference of $.2$. The point comparison silently invokes comparability that these data do not establish. Now add monotone treatment response, $Y(1)\ge Y(0)$ for every unit. It rules out negative individual effects, so the ATE lower bound can be intersected with zero; this is a substantive, contestable assumption, not an automatic consequence of observing a policy.

For a second example suppose an experiment loses 20% of treated outcomes and 10% of control outcomes, while outcomes are truly bounded on $[0,100]$. Respondent means are 60 and 50. Full treatment mean is bounded by $[48,68]$ and full control mean by $[45,55]$, so the population treatment effect lies in $[-7,23]$. This combines randomization with worst-case outcome nonresponse; randomization does not fill in outcomes that were never recorded.

## 3. Selection trimming is a different, narrower estimand

Under monotonic selection (treatment can only increase the probability that an outcome is observed), one can sometimes bound the effect for people whose outcomes would be observed in either arm by trimming the treated observed-outcome distribution. If treated response is $.8$ and control response $.6$, the excess treated-observed fraction is $(.8-.6)/.8=.25$. Removing the top 25% or bottom 25% of observed treated outcomes yields opposite extreme means for the always-observed group, while the control observed mean provides a comparison under randomization and additional assumptions. This logic is associated with Lee's sample-selection bounds; it does not identify an all-population effect and requires clarity about whether observability itself can be affected in both directions.

Partial identification can incorporate other credible restrictions: monotone instrumental variables, known support, bounded treatment effects, rank restrictions, or bounded exclusion deviations. A useful set visibly shrinks as justified assumptions accumulate, but adding assumptions solely to force a narrow interval defeats the purpose.

## 4. From identified set to inferential uncertainty

The sample lower and upper bound estimates are themselves uncertain. A standard confidence interval for one plug-in endpoint need not deliver the desired coverage for a partially identified parameter, especially when bounds are estimated with correlation or intersect at the truth. A procedure must specify whether it covers the entire identified set or the true point known only to belong to it. Bootstrap behavior can be irregular around binding inequalities. If competing assumptions yield disjoint identified sets, it is better to disclose the contradiction than average the intervals into an aesthetically pleasing estimate.

For policy decisions, bounds can be useful even when wide. If the **entire** identified set implies positive net benefits after credible costs, one conclusion follows without point identification. If it straddles the decision threshold, more data or stronger justified assumptions are required. Heterogeneous impacts and distributional concerns may still overturn an aggregate welfare recommendation.

## 5. Exercises and failure modes

**Exercise 1.** With $p=.5$, $m_1=.8$, $m_0=.2$, the lower ATE bound is $.4-.1-.5=-.2$ and upper is $.4+.5-.1=.8$. **Exercise 2.** If outcome support is $[0,10]$ rather than $[0,1]$, scale the missing-component bounds by ten, keeping observed units consistent. **Exercise 3.** For treated response $.9$, control response $.6$ and monotone selection, the fraction of treated respondents to trim is $(.9-.6)/.9=1/3$. **Exercise 4.** Is a policy effect in $[-2,3]$ "statistically insignificant"? That expression is insufficient: it is an identification range, possibly before accounting for sampling variation.

**Failure case:** An investigator assumes away attrition after reading a favorable complete-case estimate. That assumption is neither measured nor justified; showing the sensitivity of the identified set to alternative response models is more defensible.

## Foundational reading and connections

Manski (1990), [*Nonparametric Bounds on Treatment Effects*](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p319-23.html), develops assumption-light bounds; Lee (2009), [selection trimming and sharp bounds](https://doi.org/10.1111/j.1467-937X.2009.00536.x), treats a particular selection problem. Links: [counterfactual identification](counterfactual-identification.md), [survey attrition](survey-attrition.md), [external validity](external-validity.md), [missing not at random](missing-not-at-random.md), and [2019 experiments chapter](../chapters/2019.md).

**Provenance:** All numbers synthetic. These simplified cases are not reproductions of Manski's or Lee's empirical results, and formal sharpness and confidence-set proof checks remain for specialist review.


## 6. Sharpness, inference, and communication

Calling a bound *sharp* means every parameter value within the reported range is attainable by some full-data distribution compatible with the maintained model and observed population distribution. It is stronger than merely obtaining two inequalities by algebra. For the simple binary-scaled treatment model with unrestricted missing potential outcomes, one can choose counterfactual outcomes at their support endpoints to attain the extremes; interior values follow by appropriate mixtures. But when common latent constraints or dependence restrictions are added, intersecting separately calculated bounds may fail to be sharp. Specialist proofs are required in complicated models.

A confidence region for a partially identified effect must account for uncertainty in both endpoints. For example, the population identified set could be $[-.42,.58]$, while a finite sample may estimate the lower and upper endpoints noisily as $[-.50,.65]$. Reporting the latter as a conventional 95% confidence interval without a coverage argument confuses estimation with identification. Moment-inequality methods address precisely this distinction, although the choice of critical values and treatment of binding inequalities matters.

A policy evaluation can turn this uncertainty into a decision rule. Let a policy cost $c$ per treated individual in the same units as the effect. If the entire identified set is above $c$, positive net benefit is consistent with all admissible models. If the set straddles $c$, one cannot claim a robust decision from the data alone; additional information or explicit decision criteria are needed. If there are important distributional or spillover effects, a scalar ATE bound may be insufficient even when it excludes zero.

**Solved comparison.** Suppose two defensible restrictions yield parameter ranges $[-2,5]$ and $[1,4]$ and both must hold. Their intersection is $[1,4]$. If the second restriction is controversial, report both ranges; do not silently substitute the intersection for the weaker-assumption result. If the restrictions instead produce disjoint sets, the maintained model assumptions may be jointly incompatible with the data rather than providing two estimates to average.

