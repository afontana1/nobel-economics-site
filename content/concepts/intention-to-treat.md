---
slug: intention-to-treat
title: "Intention-to-treat: assignment effects with imperfect compliance"
status: substantial-revision-unreviewed
related_prize_years: [2019, 2021]
revision: v3.4
---

# Intention-to-treat: assignment effects with imperfect compliance

## 1. Definition and the policy margin

An **intention-to-treat (ITT)** effect compares outcomes according to originally assigned treatment, whether or not assigned units comply. In a randomized offer of job training, it estimates what offering places does, not necessarily what actually attending training does. This distinction is central to program design: administrators can often assign invitations more readily than they can compel participation. In tightly controlled clinical settings the same idea protects the assignment comparison from endogenous switching; in economics, actual take-up and substitution can be central outcomes themselves.

The distinction is developed in the randomized-evaluation literature and clarified in the instrument/noncompliance framework of Angrist, Imbens and Rubin (1996). See [randomized controlled trials](randomized-controlled-trial.md), the [2019 chapter](../chapters/2019.md), and [LATE](local-average-treatment-effect.md).

## 2. Potential assignments versus potential receipt

For each unit define randomized offer $Z_i\in\{0,1\}$, actual program receipt $D_i(z)$, and outcome $Y_i(z)$ under assignment $z$. Assignment ITT is

$$
ITT_Y=E[Y_i(1)-Y_i(0)].
$$

When assignment is independent of potential outcomes, the population difference in arm means identifies this parameter. If the *only* path from assignment to outcome is program receipt, write $Y_i(z)=Y_i(D_i(z))$. Then, for binary receipt,

$$
Y_i(D_i(1))-Y_i(D_i(0))=
\{Y_i(1)-Y_i(0)\}\{D_i(1)-D_i(0)\},
$$

where the $Y_i(1)$ and $Y_i(0)$ on the right now denote potential outcomes under **receipt**, not assignment. This change of notation must be made explicit. Under exclusion and monotonicity, noncompliers who do not change receipt contribute zero to the assignment effect, giving

$$
ITT_Y=P(C)\cdot LATE,
\qquad ITT_D=P(C),
$$

where $C$ is the complier principal stratum. Hence $ITT_Y/ITT_D=LATE$ if $ITT_D>0$. Without exclusion, assignment can change information, motivation, access to other services or expectations directly, and the ratio is not generally a treatment effect.

## 3. Solved synthetic offer example

Suppose 200 eligible applicants are assigned evenly to invitation and control groups. Outcomes are measured for all. Mean monthly earnings are 2,300 in the invitation arm and 2,180 in the control arm. The assignment effect is $ITT_Y=120$ currency units per month. Training take-up is 70% in the invitation arm and 10% in the control arm, so $ITT_D=0.70-0.10=0.60$. Under the strong instrument assumptions, the implied complier treatment effect is

$$
LATE=\frac{120}{0.60}=200
\quad\text{currency units/month}.
$$

The 200-unit estimate is not the difference between attendees and nonattendees, and it is not necessarily the effect for every applicant. A 70% take-up rate among the invited is not itself the first stage because 10% of controls obtain training. With an invitation policy, the decision-maker may directly care about the assignment effect of 120 at the cost of inviting applicants, rather than an effect of taking training hypothetically forced on people who would not attend.

In a second illustration, suppose the program invitation increases receipt by 0.50 but directly raises earnings through a career-counseling email by 20 units even for nonparticipants. A treatment-only causal effect for compliers of 160 would generate $0.50(160)=80$ via receipt; the total assignment effect becomes $80+20=100$. The naive ratio $100/0.50=200$ misattributes the direct email channel to training and overstates the assumed treatment effect by 40.

## 4. Why as-treated estimates can mislead

An 'as-treated' difference compares those who actually joined versus those who did not. But joining may depend on motivation, baseline health, available childcare, family resources or expected gains. Random assignment no longer protects that comparison because $D$ was chosen after assignment. Similarly, deleting 'noncompliant' observations conditions on post-randomization behavior and may create selection bias. ITT preserves the original random contrast.

Selective loss to follow-up can still invalidate an observed ITT comparison. Suppose low earners in the control group are less likely to answer the survey. The mean among interviewed controls may rise, lowering the observed ITT even if treatment assignment was perfect. Pre-analysis plans should state how missing outcomes will be handled. Bounding the impacts of missingness, recording administrative outcomes, and analyzing attrition as an outcome can reveal uncertainty that complete-case estimates conceal.

Treatment contamination can dilute an assignment contrast even without bias for the **effect of assignment under the actual environment**. For instance, teachers in control schools may copy materials from treated schools. The estimated ITT can reflect a policy with knowledge diffusion, rather than the effect of an isolated program. Define the intervention to match the policy question.

## 5. Heterogeneity, uncertainty, and welfare

Statistical inference for the arm contrast should use the actual randomization unit, including any clusters or strata. A conventional standard error treating individually observed pupils as independent after school-level randomization is too optimistic. Precision may be improved using pre-treatment covariates, but outcome-dependent reclassification of subjects is not an appropriate substitute. For binary outcomes report percentage-point differences, not ambiguous percent changes; confidence intervals and baseline risks matter.

A positive ITT does not imply that every person benefits, that take-up should be mandated, or that the effect will transport to a wider rollout. The invitation itself can have administrative costs or opportunity costs. Suppose a policy invitation costs 40 units and produces an average benefit valued at 120: a gross net of 80 might seem favorable, but the cost of delivering training, budget financing, externalities and horizon of benefits still need accounting. An effect on earnings is not equal to net welfare.

## 6. Worked exercises and source map

**Problem A.** Invitation raises test score by 3 points and take-up by 0.75. **Solution:** ITT is 3; assuming independence, exclusion, relevance and monotonicity, LATE is $3/.75=4$ points for compliers.

**Problem B.** In a trial, 20% of invited people switch to control and 15% of controls obtain treatment. Should a researcher discard them? **Solution:** no; assignment-based ITT retains the original random split. Estimate a compliant-treatment effect only under a separate IV identification strategy.

**Problem C.** Why is a 'treatment among compliers' effect not identified merely by selecting those who complied with their own assignment? **Solution:** principal strata depend on both unobserved counterfactual receipt decisions; selecting observed compliers introduces post-assignment selection.

**Sources and provenance:** Angrist, Imbens and Rubin (1996), *Identification of Causal Effects Using Instrumental Variables* ([Harvard archived publication](https://dash.harvard.edu/entities/publication/73120378-82c1-6bd4-e053-0100007fdf3b)); Imbens and Angrist (1994) for LATE ([Stanford journal record](https://www.gsb.stanford.edu/faculty-research/publications/identification-estimation-local-average-treatment-effects)); Duflo, Glennerster and Kremer's field toolkit ([MIT record](https://dspace.mit.edu/entities/publication/a9c74e8f-f0ed-4de2-a2f3-29ce3a09ad4a)). All examples here are synthetic and calculated for teaching; no original trial has been reanalyzed. Formal statements still require specialist review.

**Connected:** [RCT](randomized-controlled-trial.md) · [LATE](local-average-treatment-effect.md) · [Cluster randomization](cluster-randomization.md) · [External validity](external-validity.md) · [2019 Nobel chapter](../chapters/2019.md).

### Assignment contrasts under stratified designs

If a lottery is stratified by district, estimate the district-specific offer effects and combine them using predeclared target weights. A single unweighted difference among all individuals can misrepresent a design when treatment probabilities differ by stratum. For example, if more urban participants are invited than rural participants, the raw treated-control contrast may also encode an urban-rural composition difference even though assignment was randomized inside each district. The analysis should reproduce the known assignment probabilities, with uncertainty derived from the same design. This does not change the conceptual ITT target; it changes how its estimator and standard errors should be constructed.

*Provenance: educational reconstruction, Version 3.4; unreviewed.*
