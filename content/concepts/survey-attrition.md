---
slug: survey-attrition
title: "Survey attrition, missing outcomes, and causal identification"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2019, 2021, 2000]
---

# Survey attrition: when the outcomes disappear

**Definition.** Attrition is the failure to observe follow-up outcomes for some units originally included in a survey, panel or experiment. It can arise from nonresponse, migration, death, record linkage failures, withdrawal or an outcome being undefined under some treatment states. Attrition is not equivalent to mere reduction in sample size: when the probability an outcome is observed depends on treatment, potential outcomes or unmeasured risk, the remaining respondents need not be representative. Random assignment at baseline does not guarantee a causal comparison among responders. This article focuses on identification and transparent sensitivity analysis, not merely filling missing cells with plausible numbers.

## 1. Defining the observation process

Let treatment assignment be $D\in\{0,1\}$, potential outcome $Y(d)$, and potential response indicator $R(d)\in\{0,1\}$. Observed data contain $R=R(D)$ and $Y=Y(D)$ only when $R=1$. A complete-case contrast is:

$$
\Delta_{obs}=E[Y\mid D=1,R=1]-E[Y\mid D=0,R=1].
$$

Even if $D$ is randomized, this is generally not $E[Y(1)-Y(0)]$ because conditioning on $R=1$ can select different people in treatment and control. If treatment influences participation and unobserved outcome propensity also influences participation, $R$ is a collider. Randomization identifies the distribution of assignment, not the missing counterfactual outcomes among nonresponders.

A stronger condition, **missing completely at random** (MCAR), requires response independent of the relevant outcomes and treatment variables. A weaker **missing at random** (MAR) condition states that after conditioning on fully observed baseline covariates $X$ and treatment $D$, missingness carries no additional information about the outcome: $R\perp Y(d)\mid D=d,X$, together with response positivity. **Missing not at random** (MNAR) permits dependence on the missing outcome itself; nonparametric point identification is generally lost without extra assumptions or data.

## 2. Deriving inverse-response weighting

Suppose MAR holds, $p_d(X)=P(R=1\mid D=d,X)>0$, and assignment is randomized. For a fixed arm $d$, condition on $X$:

$$
E\!\left[\frac{RY}{p_d(X)}\middle| D=d,X\right]
=\frac{E[R\mid D=d,X]E[Y(d)\mid D=d,X]}{p_d(X)}
=E[Y(d)\mid X].
$$

Averaging recovers the arm mean, under the stated conditional independence and consistent measurement. Observations with small response probability get large weights and can cause high variance. Model misspecification, lack of overlap and unmeasured dropout motives remain serious; fitting a sophisticated response model does not establish MAR. In trials, baseline health, prior outcomes and contact history may predict response. Conditioning on post-treatment variables can change the estimand or introduce collider bias, so the information timeline matters.

**Numerical example.** A randomized treatment group has two equally large baseline strata. In stratum A response rate is .80 and respondent mean is 10. In stratum B response rate is .40 and respondent mean is 20. Under MAR within strata, the estimated treatment-arm population mean is $.5(10)+.5(20)=15$. The naïve pooled respondent mean weights A twice as much as B: $(.8(10)+.4(20))/(.8+.4)=13.333$. The 1.667 difference is a selection-composition effect, *not* evidence that 1.667 is a treatment effect.

## 3. Bounds without ignorability

If outcomes lie in $[0,100]$, 80% of a treatment arm is observed and respondent mean is 60, then its full mean lies in:

$$
.8(60)+.2(0)\leq E[Y(1)]\leq .8(60)+.2(100),
$$

so $48\leq E[Y(1)]\leq68$. Suppose control response is 90% and respondent mean is 50: $45\leq E[Y(0)]\leq55$. Without restrictions on missing outcomes, ATE therefore lies between $48-55=-7$ and $68-45=23$. These are **worst-case** bounds using invented numbers; they are wide precisely because missing outcomes are not known. Monotone-response or rank assumptions can sharpen bounds but must be defended, not hidden inside software defaults.

**Lee-style selection idea.** Under randomized assignment and a monotonicity assumption that treatment changes selection in one direction for every unit, one can trim an appropriate tail of the more frequently observed arm to bound treatment effects among always-observed units. This targets a selected principal stratum, not necessarily the ATE for all randomized people. If treatment makes some people more likely and others less likely to respond, monotonic selection fails and the bound need not be valid. Do not equate this with trimming arbitrary outliers.

## 4. Assessment and design decisions

At the design stage collect baseline outcomes, contact methods, administrative IDs where permissible, reasons for missingness and independent follow-up samples. Record whether outcomes are structurally undefined (earnings for a person who never works) or simply unrecorded (earnings of a worker lost to the survey). Those are different causal questions. Compare attrition rates by assignment and baseline risk; report response-adjusted and complete-case estimates, alongside sensitivity to outcomes for nonresponders. An intention-to-treat estimate is *not* automatically unbiased when outcome availability differs across arms.

**Failure case.** Treatment improves earnings for participants who obtain stable employment, but it also leads unemployed recipients to move frequently and disappear from follow-up. Respondent earnings could rise even if average earnings in the target population do not. Random assignment does not cure the selective follow-up. A response-weighted analysis only cures it if response is ignorable conditional on observed variables; here unobserved employment prospects may determine migration.

**Solved exercises.** (1) If 30% of a trial's treated arm is missing and observed mean is 20 with outcome range $[0,40]$, its full mean is in $[14,26]$. (2) Control response rate .8 and observed mean 30 on $[0,40]$ yields full mean bounds $[24,32]$. Thus ATE is bounded by $[14-32,26-24]=[-18,2]$ without other assumptions. (3) Why is comparing age and sex among respondents insufficient to establish missing at random? Because unobserved motivation, untreated outcomes or post-treatment experiences can still predict missingness. (4) What does trimming bound? Under its assumptions, an always-observed stratum effect; not the total-population effect.

## Further analysis: tracking effort and selection mechanisms

Survey designs can randomize *follow-up intensity*, offering higher contact effort to a random subset of initially missing participants. This can reveal outcomes for people who would otherwise remain unobserved and support sensitivity checks, though its interpretation depends on whether follow-up effort itself changes the outcome being measured. Administrative matches can expand coverage, but matching failure may still depend on migration, occupation, legal status or health. Recording the reason for nonresponse does not guarantee that the reason fully explains selection.

When reporting outcome bounds, an analyst should state the scale restrictions explicitly. If earnings can be negative or arbitrarily large, a bound constructed from an invented $[0,100]$ scale is inapplicable. Bounding income after top-coding is possible only for that transformed outcome or under additional tail assumptions. Sensitivity parameters can quantify how much the unobserved mean among nonresponders would have to differ from the observed mean to overturn conclusions. Such analyses communicate dependence on assumptions instead of claiming missingness has disappeared.


## Research and provenance

Heckman (1979), [Econometrica research record](https://ideas.repec.org/a/ecm/emetrp/v47y1979i1p153-61.html), develops a selection-correction approach for a specified outcome/selection system. Rosenbaum and Rubin (1983), [Biometrika record](https://doi.org/10.1093/biomet/70.1.41), provide balancing-score ideas relevant to response modeling. These are **different assumptions and estimators**; neither justifies weighting without conditional-response independence. All examples here are synthetic, not claimed empirical results. Specialized bounds literature and source-level proof checks remain for a second editorial pass.

**Related:** [Inverse-probability weighting](inverse-probability-weighting.md) · [Inverse Mills ratio](inverse-mills-ratio.md) · [Randomized controlled trial](randomized-controlled-trial.md) · [External validity](external-validity.md) · [Causal DAGs](causal-directed-acyclic-graphs.md) · [2019 Nobel chapter](../chapters/2019.md).
