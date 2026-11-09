---
slug: earnings-gap
title: "Earnings gaps: decomposition, selection, and causal interpretation"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2023, 1992, 2021]
---

# Earnings gaps: description is not attribution

**Definition.** An earnings gap is a comparison of measured earnings between groups—such as women and men, graduates and nongraduates, migrants and natives, or workers in different regions. It may concern hourly pay, annual earnings, earnings conditional on employment or per-capita household income. These are different quantities: annual earnings combine employment probability, hours and pay rates. A gap is a descriptive statistic until a causal design or defensible structural model identifies what generated it. An unexplained statistical component is not automatically discrimination, nor does a small unexplained component prove discrimination is absent.

## 1. Choose denominator and population before calculating

For mean annual earnings $\bar Y_A$ and $\bar Y_B$, a conventional relative gap is $(\bar Y_A-\bar Y_B)/\bar Y_A$, using group A as reference. For example, if men average 60 and women 45 thousand units, this definition gives $(60-45)/60=25\%$. Using female earnings as denominator gives $(60-45)/45=33.33\%$. Neither is a mathematical error, but reporting a percentage gap without specifying denominator is ambiguous. Mean versus median comparisons also respond differently to top-tail inequality. Annual earnings among all working-age adults can show a larger gap than hourly wages among full-time employees because participation and hours are included.

A basic accounting identity is:

$$
E[AnnualY_g]=P(Employed_g)\times E[Hours_g\times Wage_g\mid Employed_g],
$$

which does not generally equal $P(Employed)\times E[Hours\mid Employed]\times E[Wage\mid Employed]$ unless a covariance term is handled. Under a simplified constant conditional wage and hours case, the product identity is convenient. More generally $E[HW]=E[H]E[W]+Cov(H,W)$: ignoring covariance can misstate the source of the gap.

## 2. The Oaxaca–Blinder style decomposition

For each group $g\in\{A,B\}$, suppose a linear earnings model $E[Y_g\mid X_g]=X_g'\beta_g$. With sample covariate means $\bar X_A,\bar X_B$, the difference in modeled means can be written:

$$
\bar X_A'\beta_A-\bar X_B'\beta_B
=(\bar X_A-\bar X_B)'\beta_A+\bar X_B'(\beta_A-\beta_B).
$$

The first piece associates the gap with differences in *measured characteristics*, using group A's coefficients as the reference wage structure. The second concerns different coefficients at group B's characteristics. Choosing $\beta_B$ or a pooled reference instead changes the decomposition. This is an accounting identity within the specified model, not a direct decomposition into merit and discrimination. Unobserved work experience, job quality, occupational sorting, employer discretion and endogenous choices can affect both pieces; importantly, some observed covariates can themselves be downstream of discrimination.

## 3. Numerical example with honest interpretation

Suppose wages depend on a measured skill index. Group A has mean skill 4, group B mean skill 3. The reference structure predicts pay $10+5\times skill$ for group A and $8+4\times skill$ for group B. Predicted group means are $10+5(4)=30$ and $8+4(3)=20$, a gap of 10. Using A's coefficients as reference:

$$
\underbrace{(4-3)\times5}_{\text{characteristics}=5}
+\underbrace{[(10-8)+(5-4)\times3]}_{\text{coefficient component}=5}=10.
$$

Exactly half the gap is assigned to each part in this **constructed** example. But skill could be mismeasured, returns could be nonlinear, and employment selection could produce different observed groups. The coefficient component of five is not a validated estimate of discrimination. If discrimination affects skill acquisition opportunities, some discrimination may appear in the first component instead.

## 4. Selection into observed employment

Comparing hourly pay among workers excludes nonworkers. Suppose one group has employment rate .9 and mean earnings conditional on employment 50, while another has employment rate .6 and conditional mean 45. Unconditional average earnings are $.9(50)=45$ and $.6(45)=27$. The annual gap is 18, much larger than the conditional gap of 5. Comparing only employed workers hides extensive-margin differences. But imputing potential wages for nonworkers introduces assumptions about the outcome not observed. Sample-selection models such as Heckman's inverse Mills correction address specific forms of selection with parametric and exclusion conditions; they cannot convert any adjusted gap into a causal result.

## 5. Identification of mechanisms is a separate research task

A randomized audit experiment that sends equivalent fictitious applications with randomized perceived identity can identify discrimination at that application stage under its design assumptions. It does not automatically measure the lifetime wage gap or differences in promotion. A natural experiment shifting childcare availability may help evaluate labor-supply mechanisms, but its direct effect on employer demand and household decisions must be considered. Childbirth event studies reveal dynamic changes but depend on counterfactual assumptions. A full mechanism analysis distinguishes entry, promotion, occupational choice, wage negotiation, training, family leave, unemployment spells and tax-benefit interactions.

**Failure case.** A researcher controls for current occupation when estimating the contribution of gender to pay, and concludes that remaining gap equals unequal pay for identical work. If earlier discriminatory hiring pushed applicants into different occupations, occupation is a mediator, so the “controlled” estimate excludes part of a potentially important causal pathway. Conversely, failing to account for legitimate job-level differences can exaggerate pay inequality for a narrower equal-work question. Which variables belong in the model depends on the target estimand, not an automatic list of controls.

## 6. Reporting and solved exercises

Specify group composition, sample coverage, inflation adjustments, hours, employment, mean or median, earnings definitions and confidence intervals. Provide decomposition sensitivity to reference wage structure and covariate sets; investigate selection and omitted dimensions. Beware of comparing different ages or using an unconditional gap to make a claim specifically about equal pay for equal work. If the desired policy change is paid leave, childcare or anti-discrimination enforcement, separately identify the effect of that intervention.

**Exercise 1.** Men have mean 80, women 64. **Solution:** percentage shortfall relative to men is $(80-64)/80=.20$. **Exercise 2.** In the constructed skill model, what changes if group B's coefficients serve as reference? **Solution:** measured-characteristic component becomes $1\times4=4$, while the coefficient component becomes 6; the total remains 10. **Exercise 3.** Does a coefficient component of 6 prove illegal discrimination? No; it summarizes model differences conditional on included characteristics. **Exercise 4.** Explain why an employment gap can raise annual earnings inequality despite equal conditional hourly wages. The employment probability enters unconditional annual earnings.

## Further measurement note: distribution, time and workplace context

A mean wage gap may be driven by a small number of high earners, while a median wage gap can move differently as the wage distribution changes. Reweighting workers to a common age or industry distribution changes the target: it describes a standardized comparison rather than the raw population experience. Conditioning on current industry, employer and job title can clarify within-job remuneration but may erase important channels of sorting. Researchers should provide both the raw gap and transparent adjusted comparisons, naming the control set and its possible causal role.

Longitudinal data can track whether gaps arise at hiring, after promotion, during career interruptions or after parenthood. Repeated cross sections cannot generally establish the same individual's wage progression, and selection into employment can alter observed composition. Labor-market policies may change the fraction employed, hours, or wages simultaneously. A policy that reduces an hourly-pay gap but widens an employment gap can have ambiguous effects on annual income inequality. No single regression coefficient summarizes all these outcomes or establishes a morally complete welfare assessment.


## Sources and unresolved verification

Oaxaca (1973), [*Male–Female Wage Differentials in Urban Labor Markets*](https://inequality.stanford.edu/sites/default/files/media/_media/pdf/Classic_Media/Oaxaca_1973_Discrimination%20and%20Prejudice.pdf), and Blinder (1973), [*Wage Discrimination: Reduced Form and Structural Estimates*](https://www.jstor.org/stable/144855), are foundational regression-decomposition contributions; publication attribution should be checked against final journal editions in a specialist review. Kleven, Landais and Søgaard (2019), [child-penalty research](https://doi.org/10.1257/app.20180010), develops an event-study application relevant to lifetime gender gaps. All 30/20, 50/45 and other examples here are synthetic, not estimates from these papers. Neither discrimination nor mechanism attribution is verified by package tests.

**Connections:** [Child penalty](child-penalty.md) · [Inverse Mills ratio](inverse-mills-ratio.md) · [Treatment-effect heterogeneity](treatment-effect-heterogeneity.md) · [Event-study design](event-study-design.md) · [Survey attrition](survey-attrition.md) · [2023 Nobel chapter](../chapters/2023.md).
