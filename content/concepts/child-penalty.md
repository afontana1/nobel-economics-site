---
slug: child-penalty
title: "Child penalties, event studies, and gender inequality"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2023, 1992, 2015]
---

# Child penalties: measuring labor-market changes after parenthood

**Definition.** A child penalty measures the difference in labor-market trajectories associated with the arrival of a child, often comparing mothers' and fathers' outcomes before and after the first birth. Relevant outcomes include annual earnings, employment, hours worked, hourly wages, promotion and occupational choice. It is an *event-study estimand* under an appropriate counterfactual strategy, not a universal biological constant or a direct measure of employer prejudice. It can reflect household specialization, social norms, labor demand, childcare constraints and institutional incentives.

## 1. Event-time framework

Let $k=t-G_i$ denote years relative to first childbirth for parent $i$ with first-birth date $G_i$. A simple descriptive design adjusts for age and calendar period, then plots predicted earnings changes $\widehat Y^g_k$ for gender $g$ against the prebirth reference $k=-1$. A ratio-style child penalty for mothers, relative to a counterfactual continuation, is sometimes expressed as:

$$
P_k=\frac{\widehat Y^{\text{counterfactual,mother}}_k-
\widehat Y^{\text{observed,mother}}_k}
{\widehat Y^{\text{counterfactual,mother}}_k}.
$$

The denominator matters: a 10-unit earnings loss is 20% of a 50-unit counterfactual but 10% of a 100-unit counterfactual. A design comparing mothers with fathers can subtract common lifecycle and calendar shocks only if the male trajectory provides a credible proxy for the mother's untreated path. Parenthood is not randomly assigned, and anticipation of children may alter employment decisions before birth.

## 2. Counterfactual construction and identifying risks

Suppose an event study includes year fixed effects, age indicators and parent-specific event-time terms. A model might be:

$$
Y_{it}^{g}=\alpha_i+\lambda_t+f_g(age_{it})+
\sum_{k\ne-1}\beta_k^g1\{t-G_i=k\}+u_{it}.
$$

The coefficients give differences from the chosen event reference after the modeled age and period adjustments, but their **causal** interpretation needs further assumptions. Economic shocks can affect both fertility timing and earnings; people who have children may differ from those who never do. Childbirth can trigger changes in time use and job search before a formal leave begins. Staggered event cohorts also invite composition and weighting issues familiar from dynamic DiD. Treat the father's response as an empirical benchmark, not a proof of what a mother's earnings would have been absent children.

## 3. Worked synthetic trajectory

For an illustrative couple, suppose annual earnings (thousands) in the year before birth are 50 for the mother and 50 for the father. Without childbirth, assume each would have earned 54 in event year +2. The father actually earns 54 and the mother earns 43. Under the posited counterfactual, the mother's earnings child penalty is $(54-43)/54\approx.2037$, or 20.37%. The father shows no decline relative to his hypothetical path. The gap between parents' actual earnings is 11, but that need not equal the entire causal effect on the mother if the father's earnings also respond to childbirth or the counterfactual trajectories differ.

A decomposition can use the accounting identity annual earnings = employment fraction $\times$ hours conditional on employment $\times$ hourly earnings, with attention to time units. If participation changes from 1 to .9, annual hours conditional on work from 2,000 to 1,800, and hourly earnings from 25 to 24, annual earnings change from $1\cdot2000\cdot25=50{,}000$ to $.9\cdot1800\cdot24=38{,}880$. These mechanisms are multiplicative: adding separate percentage changes without their interactions would not reproduce the total loss.

## 4. Why selection changes wage-based conclusions

Wages are only observed for employed people in many datasets. If labor-force exit after birth is concentrated among low-wage mothers, observed average hourly wages among remaining workers might increase even while the average wage opportunity of all mothers falls. Comparing wages conditional on employment therefore mixes wage effects and selection. Administrative earnings can provide more complete population coverage than worker-only wage surveys but may still miss informal work or migration. Childcare quality, access to leave, occupation and employer norms are also endogenous to prior choices; controlling for them can block channels through which parenthood affects earnings.

**Failure case.** A study uses future childless women as a control group and sees diverging earnings immediately before childbirth. It calls the later difference a parenting penalty without acknowledging anticipation, health selection or occupational sorting. A formally impressive event plot cannot establish the counterfactual if the compared populations have different trends. Another failure is comparing two countries and treating their difference in child penalties as the causal effect of parental leave policy without accounting for childcare supply, gender norms, taxes, age at birth and labor demand.

## 5. Economic mechanisms and welfare

Child penalties are not identical to discrimination, though discriminatory expectations and employer practices can contribute. Household bargaining, opportunity cost of time, childcare prices, inflexible hours, occupational sorting, social insurance, employer-provided amenities and preference changes can all influence observed trajectories. Parents may value caregiving time highly even when measured wages fall. A welfare analysis should count children's outcomes, parental utility, fiscal costs, distributional consequences and opportunity costs, not simply maximize formal earnings. Some policies can compress measured penalties by increasing employment while imposing other burdens; causal evaluation requires distinguishing outcomes and objectives.

## 6. Worked assessment

**Problem 1.** Baseline counterfactual earnings are 60 and observed earnings 42. **Solution:** child penalty is $(60-42)/60=.30$ or 30%. **Problem 2.** In a two-part model employment changes .95 to .80 while conditional pay is fixed at 40; unconditional expected earnings move from 38 to 32, a fall of 6 or 15.79%. **Problem 3.** If fathers' earnings rise after childbirth, can they be mechanically treated as the untreated potential outcome for mothers? **Solution:** not without additional assumptions, because fathers' outcomes may themselves be treatment-affected. **Problem 4.** If wage data exclude nonworkers, is hourly-wage regression on employed mothers an unconditional parenting effect? No; it conditions on potentially treatment-affected selection.

## Further interpretation: time use, anticipation and timing

A first birth is a dated event, but many economic adjustments begin earlier. Couples may change jobs, save, move, or reduce hours in anticipation of parenthood, so treating all years before birth as untreated can misstate the effect's timing. Fertility shocks that affect health can also directly affect employment and may violate a simple comparison with otherwise similar people. A useful robustness strategy distinguishes pregnancy, childbirth and formal leave dates when the data permit. It also shows whether estimated paths depend on the age at first birth, partner earnings, or occupation before parenthood.

A child penalty calculated from annual earnings is not equivalent to a penalty in hourly wages. Policies such as childcare subsidies may operate by raising hours or labor-force participation without changing wage offers. Conversely, firm flexibility may improve parental welfare without increasing measured earnings. Interpreting results requires choosing whether the policy objective is earnings equality, employment opportunity, time allocation, children's well-being, or total household welfare; those goals are related but not identical.


## Research provenance and remaining checks

Kleven, Landais and Søgaard (2019), [*Children and Gender Inequality: Evidence from Denmark*](https://doi.org/10.1257/app.20180010), analyze Danish administrative data with a dynamic event-study design; its [NBER working-paper record](https://www.nber.org/papers/w24219) documents the project history. These sources support attribution and design context; the 20.37%, 30% and other numbers above are **synthetic teaching examples** and not a replication of Denmark findings. Event-study controls, causal fertility timing and cross-country generalization warrant independent assessment before policy claims are made.

**Connections:** [Event-study design](event-study-design.md) · [Earnings gaps](earnings-gap.md) · [Treatment-effect heterogeneity](treatment-effect-heterogeneity.md) · [Survey attrition](survey-attrition.md) · [Labor allocation](full-income-time-allocation.md) · [2023 Nobel chapter](../chapters/2023.md).
