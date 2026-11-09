---
slug: missing-not-at-random
title: "Missing not at random: pattern-mixture models and sensitivity analysis"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2015, 2019, 2021]
---

# Missing not at random: when nonresponse depends on unseen outcomes

**Definition.** Outcome data are *missing not at random* (MNAR) relative to a chosen collection of observed covariates when the probability of observing an outcome still depends on its unobserved value or other unobserved information. Under missing at random (MAR), conditioning on recorded covariates suffices for the response mechanism to ignore the missing outcome. These are assumptions about unobserved comparisons; a diagnostic test using respondents alone generally cannot verify either one.

## 1. Three mechanisms and a selection model

Let $Y$ denote the target outcome, $X$ recorded characteristics, and $R=1$ when $Y$ is observed. Missing completely at random means $R$ independent of $(Y,X)$; MAR means $P(R=1\mid Y,X)=P(R=1\mid X)$; MNAR permits dependence on $Y$ even after fixing $X$. A typical selection model parameterizes:

$$
\operatorname{logit}P(R=1\mid Y,X)=\alpha+X'\gamma+\delta Y.
$$

If $\delta\ne0$, individuals with otherwise identical observed covariates can respond differently depending on their latent outcome. Respondents do not reveal $\delta$ directly, since the required $Y$ values are missing for nonrespondents. A missingness model fitted to responders only cannot identify this parameter without extra distributional assumptions, a validation sample, follow-up randomization, or a defensible instrument for response.

A pattern-mixture formulation instead specifies the missing-outcome distribution directly. For means, let $\mu_1=E[Y\mid R=1]$ and $\mu_0=E[Y\mid R=0]$. With response rate $p$, the target mean is an identity:

$$
E[Y]=p\mu_1+(1-p)\mu_0.
$$

The observed data identify $p$ and $\mu_1$, not $\mu_0$. A sensitivity parameter $\Delta=\mu_0-\mu_1$ yields $E[Y]=\mu_1+(1-p)\Delta$. This transparent decomposition often communicates uncertainty better than assigning a single imputed value to everyone who disappeared.

## 2. Worked tipping-point sensitivity

Suppose a synthetic earnings survey retains 75% of participants and respondent mean earnings equal 40. Assuming MAR without conditioning would suggest 40. If nonrespondents are believed to average 8 less, set $\Delta=-8$; then the full mean is $40+0.25(-8)=38$. If they average 20 less, the full mean is 35. These figures are alternative *assumptions* about missing units, not estimates of their actual outcomes.

For a constructed two-arm study, suppose treatment response is 80% with respondent mean 50, and control response is 90% with respondent mean 45. Let the unobserved mean among nonrespondents be 10 less than observed in each arm. Treatment full mean is $.8(50)+.2(40)=48$, control mean $.9(45)+.1(35)=44$, giving an adjusted difference 4 rather than the complete-case difference 5. If the treatment deficit is 30 and the control deficit is 0, the full means become 44 and 45, reversing the apparent effect. The assignment might be randomized, but outcome availability is not.

## 3. Identification alternatives and their costs

With a known outcome support $Y\in[L,U]$, assumption-free mean bounds are $p\mu_1+(1-p)L\le E[Y]\le p\mu_1+(1-p)U$. For the 75%-response example on a defensible hypothetical $[0,100]$ scale, the bounds are $[30,55]$. If earnings genuinely can exceed 100 or be negative, those artificial support bounds do not apply to raw earnings. One might instead bound top-coded or transformed earnings, clearly naming the different estimand.

Administrative data linkage, randomized intensive tracking, repeated outcome measurements, or credible proxy models can narrow uncertainty but introduce their own measurement and privacy issues. Inverse-probability weights correct MAR under correct response probabilities and positivity; they do not automatically correct MNAR. Multiple imputation drawn from a MAR model carries the MAR assumption into every imputed dataset. Adding twenty imputations does not produce twenty independent sources of identifying information.

## 4. Practical reporting and robustness

A responsible report separates *who was scheduled to be observed* from *who actually supplied usable data*. Present response rates by assignment, geography, cohort, risk score and treatment timing, not just one overall percentage. Compare baseline measures among respondents and nonrespondents, while acknowledging that agreement on observed covariates does not settle unobserved-outcome selection. State whether an outcome is missing, undefined, censored, or recorded as zero. Assess worst-case bounds, principled sensitivity ranges for $\Delta$, and the smallest deviation from MAR needed to overturn the substantive conclusion.

A selection-model or shared-parameter approach can posit a joint model of response and outcomes; a pattern-mixture approach can state alternative distributions for nonresponse. Neither earns empirical credibility solely through convergence or model fit on observed outcomes. When a policy changes migration, mortality, employment, or access to data systems, availability of outcomes is itself potentially post-treatment. Colliders introduced by conditioning on response may create apparent associations even when the treatment is randomized.

## 5. Solved exercises and counterexamples

**Exercise A.** At $p=.6$, $\mu_1=20$, $\Delta=-5$, full mean $20+.4(-5)=18$. **Exercise B.** If $Y\in[0,40]$, $p=.6$, respondent mean 20, possible full means lie in $[12,28]$ without additional assumptions. **Exercise C.** A treatment changes participation but not potential wages, yet participant-only mean wages rise. This is compatible with pure compositional selection; the change in observed wages does not by itself identify the effect on offered wages. **Exercise D.** Would randomizing reminder intensity necessarily identify missing wages? Only if reminders change *observability* without altering underlying earnings and satisfy the intended instrumental assumptions.

**Failure case:** An analyst claims that ten imputation chains plus a nonresponse regression "solve" missing data. If both rely on MAR when nonresponse responds to unseen outcomes, their precision reflects model assumptions rather than recovered information.

## Research sources, neighbors, and provenance

Heckman (1979), [selection bias and outcomes](https://ideas.repec.org/a/ecm/emetrp/v47y1979i1p153-61.html); Lee (2009), [bounds with treatment-dependent selection](https://doi.org/10.1111/j.1467-937X.2009.00536.x). Read [survey attrition](survey-attrition.md), [sample-selection models](sample-selection-models.md), [partial identification](partial-identification.md), [inverse-probability weighting](inverse-probability-weighting.md), and [2019 experimental-development chapter](../chapters/2019.md).

All values are synthetic and the illustrative response mechanism is not claimed as an original study's measured process. Specialist review of identification and empirically plausible sensitivity ranges remains pending.


## 6. Nonresponse sensitivity as a family of estimands

It is useful to draw a *tipping-point curve*. Set the hypothetical nonrespondent mean difference $\Delta$ on the horizontal axis and the implied population effect on the vertical axis. The curve is linear for one group, with slope $1-p$. Thus when nonresponse is small, moderately different missing outcomes may have limited impact on the mean, but when nonresponse is extensive, the same range of assumptions can dominate the conclusion. For two treatment arms, the effect depends on two sensitivity parameters and their potentially correlated institutional causes. Displaying a two-dimensional grid can be more honest than assuming the same deficit for both groups.

**Solved tipping-point calculation.** In the example with treatment respondent mean 50 and response $.8$, and control respondent mean 45 and response $.9$, write treatment deficit $a$ and control deficit $b$ relative to respondents. The full mean effect is $5-.2a+.1b$. It crosses zero when $.2a-.1b=5$. If control nonrespondents resemble respondents ($b=0$), treatment nonrespondents need to average 25 less ($a=25$) to erase the observed treatment advantage. The calculation says what unobserved difference would be required, not how plausible it is. Substantive evidence about migration, employment or illness is needed to evaluate plausibility.

The analysis should also distinguish sensitivity to *missing covariates* from missing outcomes. When a baseline confounder is missing, conditioning on observed covariates may not establish exchangeability. Even if outcome response is MAR conditional on a complete covariate set, missing covariates may require a separate model and additional information. If treatment affects whether the outcome is defined at all—such as a wage among employed people—one may need principal-stratum or bounding estimands rather than impute an undefined wage as zero.

External follow-up information is especially valuable. A random intensive-contact subsample of nonrespondents can partially validate imputation and reveal how outcome distributions differ, but only if contacted outcomes are measured comparably and intensive contact does not itself affect the measured outcome. Administrative matching is not automatically complete: matchability can be selective, creating a second layer of missingness. Report those selection steps as separate stages of the data-generating process.

