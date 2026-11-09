---
slug: cohort-pseudo-panel
title: "Cohort pseudo-panels from repeated cross sections"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2015, 2021]
---

# Cohort pseudo-panels: constructing longitudinal evidence without tracking individuals

**Definition.** A cohort pseudo-panel uses repeated independent cross-sectional surveys to track **groups of people with stable defining characteristics** across calendar time. A typical cohort consists of people born in a given period, sometimes further stratified by birth region or gender. Researchers observe different people in each survey wave, compute cohort-level means, and study their changes over time. This is not an individual panel: individual transitions, true within-person covariance and individual treatment paths generally cannot be recovered. It is useful where surveys are repeated but individuals cannot be recontacted, and for consumption, labor supply, poverty and demographic research.

## 1. From individual model to cohort equation

Suppose individual outcomes obey a linear model $y_{it}=\alpha_i+\beta x_{it}+\lambda_t+u_{it}$ where $\alpha_i$ is an unobserved fixed effect. For birth cohort $c$, the **population** cohort means satisfy:

$$
\mu_{yc,t}=\mu_{\alpha,c}+\beta\mu_{xc,t}+\lambda_t+\mu_{uc,t}.
$$

If membership of a cohort is stable, its mean individual fixed effect $\mu_{\alpha,c}$ may be approximately time-invariant. This motivates cohort fixed-effect regression. However, cross-sectional surveys measure *sample* cohort means $\bar y_{ct}=\mu_{yc,t}+\eta_{yct}$ and $\bar x_{ct}=\mu_{xc,t}+\eta_{xct}$. The sampling errors $\eta$ are not generally negligible for small cells. In particular, measurement error in $\bar x$ can attenuate the estimated coefficient, even when original individual survey variables are well measured.

## 2. Cohort construction, membership and sampling

Good cohort definitions are based on characteristics fixed before the outcomes or policies studied. Birth years are relatively safe, though age misreporting, migration, mortality and differential sampling can still change composition. A cohort defined by current employment or current household income is not stable: people enter and exit as outcomes change. A broad cohort gives more observations per cell and lower sampling variance but can merge people with very different responses. Narrow cells preserve heterogeneity yet produce noisy means. This is a bias-variance tradeoff with direct consequences for longitudinal inference.

A useful repeated-cross-section panel uses survey weights appropriate to each wave, clear age restrictions, harmonized variable definitions, and consistent population coverage. If a survey changes the definition of household consumption, the resulting cohort trend may reflect a questionnaire redesign rather than economic behavior. Cohort attrition differs from person-level attrition: independent repeated samples avoid failure to recontact the same individuals, but may still suffer nonresponse, changing migration and differential mortality.

## 3. Worked pseudo-panel calculation

Imagine the 1970–1974 birth cohort has survey samples of $n_{c1}=400$ in period 1 and $n_{c2}=500$ in period 2. Mean real household expenditure rises from 30 to 34 thousand monetary units. A younger 1975–1979 birth cohort rises from 27 to 30 over the same periods. The difference in group changes is $(34-30)-(30-27)=1$ thousand units. That is a **descriptive** difference in trends, not automatically a policy effect; cohorts differ in age, composition and potentially exposure. To interpret this as DiD, one needs an intervention with clearly differential cohort exposure and a defensible untreated parallel-trends assumption.

Suppose individual expenditures in the older cohort have standard deviation 20 in each period and respondents are independent. The estimated sampling standard error of the older cohort's change is:

$$
SE(\bar y_{c2}-\bar y_{c1})\approx\sqrt{\frac{20^2}{500}+\frac{20^2}{400}}
=\sqrt{1.8}\approx1.342.
$$

The apparent four-thousand-unit change is estimated with nontrivial sampling uncertainty. A complete design also accounts for survey stratification, clustering, weights and possible correlation across repeated samples. These numerical values are **synthetic**, not findings about a real birth cohort.

## 4. Estimation and errors-in-variables implications

When $\bar x_{ct}$ is noisy, regression of $\bar y_{ct}$ on $\bar x_{ct}$ can produce an attenuated slope: under classical independent measurement error, a simple illustration gives:

$$
\operatorname{plim}\widehat\beta=\beta
\frac{\operatorname{Var}(\mu_{xc,t})}
{\operatorname{Var}(\mu_{xc,t})+\operatorname{Var}(\eta_{xct})}.
$$

This familiar attenuation formula is a **simplified case**, not a universal result for correlated errors, multiple regressors and cohort fixed effects. Survey data may permit estimation of sampling variances, with corrections or errors-in-variables procedures. Increasing cohort sizes reduces noise; if group means have differing precision, appropriately motivated weighting can improve efficiency. Fitting fixed effects to a pseudo-panel does not magically remove the time-varying composition error that arises when different people enter each cohort cell across waves.

## 5. Age, period and cohort: an identification triangle

For any observation, calendar period equals age plus birth year (up to rounding). A regression with saturated age, period and cohort effects contains exact linear dependence without additional restrictions. A cohort trend can reflect lifecycle earnings profiles, recession effects or generation-specific conditions. Analysts should state identifying restrictions rather than treating age-period-cohort coefficients as separately revealed by the dataset. When a reform affects only certain birth cohorts, institutional assignment rules and differential exposure may provide quasi-experimental variation, but contemporaneous shocks and anticipatory behavior remain threats.

**Failure case.** A pseudo-panel of university graduates defined by *current* degree attainment is used to study long-run wage growth. People acquire degrees over time, so the apparent cohort of graduates changes membership, and observed mean wage growth mixes composition with economic returns. Defining cohorts by birth year and an education characteristic measured before the exposure would reduce this particular instability. A second failure is cross-border migration: birth-cohort identity remains fixed, but the sampled resident population no longer has stable composition.

## 6. Practical workflow and solved questions

Document sampling frame, exact cohort boundaries, cell sample sizes, survey weights, harmonized units, standard errors of cohort means and effects of cell-size thresholds. Evaluate whether population-level cohort quantities—not individual transition probabilities—are scientifically adequate for the question. Consider replicating trends across independent surveys if available. For causal inference, specify the counterfactual cohort trend and compare with appropriate control cohorts, not merely with the cohort's own past.

**Exercise 1.** A cohort mean rises 8 and another cohort's mean rises 5. **Solution:** the differential change is 3, but without parallel trends it is not a causal effect. **Exercise 2.** Halving each cell's sample size approximately multiplies the standard error of a mean by $\sqrt2$ under simple random sampling. **Exercise 3.** Why is age-period-cohort separation underidentified without constraints? Because period = age + birth cohort, so regressors are collinear. **Exercise 4.** A birth cohort has 10,000 respondents in one wave but only 100 in another; should both observations receive equal precision weight? Not automatically; sampling variances differ substantially.

## Further application: cohort trends and survey redesign

Suppose an educational reform applies to people born in 1980 or later. Repeated surveys can compare trends for birth cohorts just above and below the reform boundary, but those cohorts also differ in age at the survey date. An event-study interpretation requires explicit modeling of age profiles, survey-year shocks and the reform's actual eligibility date. Migration can change the probability of appearing in the national sampling frame, particularly if reform effects affect location choices. Even with a fixed birth year, the set of *resident sampled people* changes over time. Census linkage or additional external demographic series can help characterize that composition.

Cell-size diagnostics should display the minimum, median and variation in respondent counts by cohort and wave. A trend driven by one small cell is not as reliable as a trend repeated across large stable samples. Investigators should also test whether inflation adjustments and survey weights were harmonized consistently; a nominal earnings series can show artificial cohort effects when price deflators or survey definitions change. These checks are essential before interpreting cohort fixed effects as economic behavior.


## Primary source and limits

Angus Deaton's 1985 [Journal of Econometrics paper](https://doi.org/10.1016/0304-4076(85)90134-4) develops pseudo-panels, cohort averaging and errors-in-variables implications; the [author's publication page](https://deaton.scholar.princeton.edu/publications/panel-data-time-series-cross-sections) confirms the 1985 publication. The calculations above are invented teaching examples, not reconstructions of Deaton's data. Independence and variance calculations use simplified random-sampling assumptions; independent verification of more advanced covariance corrections is pending.

**Related:** [Event-study designs](event-study-design.md) · [Difference-in-differences](difference-in-differences.md) · [Survey attrition](survey-attrition.md) · [Earnings gaps](earnings-gap.md) · [External validity](external-validity.md) · [2015 Nobel chapter](../chapters/2015.md).
