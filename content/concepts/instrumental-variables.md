---
slug: instrumental-variables
title: "Instrumental variables and local causal effects"
status: scholarly-editorial-revision-unreviewed
related_prize_years: [2021, 2024, 2000]
revision: v5.4
---

# Instrumental variables: relevance, exclusion and whose effect is identified

## Question and identifying assumptions

An **instrumental variable (IV)** $Z$ is used to isolate variation in an endogenous exposure or treatment $D$ that can support a causal claim about an outcome $Y$. The central difficulty is that people, firms or regions do not usually select treatments randomly. Unobserved determinants of treatment may also affect the outcome, invalidating an ordinary least-squares treatment coefficient. An IV is not a magical substitute for experimental design: its causal interpretation rests on substantive, often contestable assumptions.

In a constant-effect linear structural model $Y=\alpha+\tau D+u$, the familiar requirements are **relevance** $\operatorname{Cov}(Z,D)\ne0$ and **exogeneity** $\operatorname{Cov}(Z,u)=0$. The **exclusion restriction** asserts that, in the maintained causal model, $Z$ affects $Y$ only through the modeled treatment $D$ and not through a separate direct pathway. It is useful to discuss exclusion separately from instrument assignment or independence: a randomized encouragement can still have a direct effect on the outcome. The number of valid instruments, treatment heterogeneity, equilibrium spillovers and functional form also matter.

The foundational sources include Imbens and Angrist's 1994 analysis of local average treatment effects and Angrist, Imbens and Rubin's 1996 potential-outcomes framework. A valid instrument can identify a **local** causal effect under monotonicity without identifying a population ATE. This is central to interpreting the [2021 Nobel research chapter](../chapters/2021.md), [causal inference](causal-inference.md), [natural experiments](natural-experiment.md), and [external validity](external-validity.md).

## The Wald estimand and why a denominator matters

For a binary instrument, let $\Delta_Y=E[Y\mid Z=1]-E[Y\mid Z=0]$ and $\Delta_D=E[D\mid Z=1]-E[D\mid Z=0]$. Provided $\Delta_D\ne0$, the population Wald ratio is

$$
\tau_W=\frac{\Delta_Y}{\Delta_D}.
$$

For example, if the difference in outcomes is 8 and the difference in treatment rates is $.20$, the ratio is $8/.20=40$ outcome units per induced treatment. This arithmetic is correct but interpretation depends on whether the instrument shifts outcomes only through the treatment, whether assignment is exogenous, and what population is moved by the instrument. The ratio is not automatically “the return for everybody.” An extremely small $\Delta_D$ also magnifies sampling and specification uncertainty.

For heterogeneous effects, define each person's potential treatment states $D_i(1)$ and $D_i(0)$, and treatment potential outcomes $Y_i(1)$ and $Y_i(0)$. A **complier** has $D_i(1)=1,D_i(0)=0$; an **always-taker** has both states equal to 1, a **never-taker** has both equal to 0, and a **defier** has $D_i(1)=0,D_i(0)=1$. Under random instrument assignment, exclusion, monotonicity $D_i(1)\ge D_i(0)$ and a positive first stage, the Wald ratio identifies

$$
LATE=E\left[Y_i(1)-Y_i(0)\mid D_i(1)>D_i(0)\right].
$$

Monotonicity rules out defiers for the chosen instrument contrast; it is a behavioral restriction, not a statement automatically implied by randomization. The instrument must not change what “treatment” means in a way that makes the binary potential-outcome model misleading. These assumptions enable a precise interpretation, but they are not all directly testable from the observed joint distribution.

## Worked example 1: heterogeneous effects and the complier population

Construct a population with 20% always-takers, 30% compliers and 50% never-takers. Everyone's untreated potential outcome is 10. Suppose the treatment effect is 2 for always-takers, 4 for compliers and 8 for never-takers. Instrument $Z$ is assigned randomly; it does not directly affect outcomes and induces treatment only among compliers. Under $Z=0$, only always-takers receive treatment, so $E[D\mid Z=0]=.20$. Under $Z=1$, always-takers and compliers receive it, so $E[D\mid Z=1]=.50$. The first stage is $.30$.

The untreated outcomes all equal 10, so with $Z=0$ mean outcome is $.2(12)+.3(10)+.5(10)=10.4$. With $Z=1$ it is $.2(12)+.3(14)+.5(10)=11.6$. The reduced form is $11.6-10.4=1.2$, and the Wald ratio is $1.2/.30=4$—exactly the complier effect. Yet the population ATE equals $.2(2)+.3(4)+.5(8)=5.6$. The IV estimand is **not** the population average because the instrument does not induce the never-takers or always-takers to change receipt.

That difference is substantive. Someone evaluating an encouragement-based training program might want the effect of encouraging the marginal participants; a nationwide mandate poses a different policy question. Reporting “IV says the average training effect is 4” without naming compliers would obscure the estimand.

## Worked example 2: direct effect and exclusion failure

Suppose treatment has a constant true effect $\tau=1$, an instrument shifts treatment probability by $\Delta_D=.40$, and the instrument also changes outcome by $.12$ through an **independent direct pathway**. The reduced form is then $\Delta_Y=\tau\Delta_D+.12=.52$, so

$$
\tau_W=\frac{.52}{.40}=1.3=1+\frac{.12}{.40}.
$$

The IV estimate overstates the actual treatment effect by $.30$. If the first stage were only $.04$, the same direct effect would produce a distortion of $3$ outcome units. This demonstrates why a relatively strong instrument can reduce **sensitivity to some violations**, but cannot establish the exclusion restriction. The numbers are synthetic and do not diagnose any real instrument.

A related mistake is to equate **instrument independence** with **exclusion**. A lottery offer may be randomized, yet also carry information or confer a benefit independently of attendance. Randomization validates the comparison of offer arms; exclusion requires a second substantive argument about channels from the offer to the outcome.

## Estimation, diagnostics and uncertainty

In linear models with multiple instruments, two-stage least squares first projects the endogenous treatment onto the space generated by instruments and included exogenous covariates, then uses the fitted component in the outcome equation. Standard errors must account for that estimation procedure; manually applying a naive second-stage ordinary least-squares standard error is not generally valid. Under heterogeneous treatment responses, multiple instruments may produce nontransparent weighting, so a single LATE story cannot always be attached to a generic 2SLS coefficient.

Researchers should report the reduced form, first-stage direction and magnitude, instrument design, target population, uncertainty and a credible account of exclusion. A traditional first-stage $F$ statistic alone is not enough: appropriate weak-identification inference depends on the model, the number of endogenous regressors, clustering, heteroskedasticity and instrument strength. Weak-instrument-robust methods such as the [Anderson–Rubin approach](anderson-rubin-inference.md) can be preferable where standard normal approximations become unreliable.

Historical instruments raise additional concerns about persistent environment, migration, institutions, measurement quality and geographic confounding. A correlation between settler mortality and later institutions does not by itself exclude other pathways from historical environments to modern income. The [2024 Nobel chapter](../chapters/2024.md) discusses institutional research, but no particular historical exclusion claim is settled by this teaching entry. The paper-level evidence and competing interpretations must be assessed separately.

## Policy use, external validity and negative tests

A thoughtful IV analysis asks who complies, whether the policy of interest would move the same people, and whether effects differ systematically across compliance types. Inspecting balance of predetermined covariates by instrument may help identify a blatant design failure but does not prove exclusion. A placebo outcome the treatment could not plausibly affect can reveal a direct pathway; failure to reject a placebo association does not guarantee validity. Instrument effects may be mediated through several treatment margins or general-equilibrium channels that violate the simplified model.

The estimate's economic significance also differs from social welfare. A treatment may increase the measured outcome for compliers but redistribute costs to noncompliers, affect unobserved outcomes, or require expensive encouragement. Those effects belong in the policy assessment rather than being attributed to the Wald ratio.

## Source-to-claim map

- [Imbens and Angrist (1994), *Identification and Estimation of Local Average Treatment Effects*](https://www.gsb.stanford.edu/faculty-research/publications/identification-estimation-local-average-treatment-effects): conditions for local effects under instrument-induced participation changes.
- [Angrist, Imbens and Rubin (1996), *Identification of Causal Effects Using Instrumental Variables*](https://dash.harvard.edu/entities/publication/73120378-82c1-6bd4-e053-0100007fdf3b): imperfect compliance and causal potential-outcome interpretation, under explicit assumptions.
- [2021 Nobel chapter](../chapters/2021.md): wider quasi-experimental research context. All numerical data in this article are classroom constructions, not reanalysis of those studies.

## Solved exercises

**Exercise 1.** Outcome reduced form $.12$, first stage $.03$. Find the Wald ratio and the result if the numerator is overstated by $.015$. **Solution:** $.12/.03=4$; correcting to $.105$ gives $3.5$, a change of $.5$.

**Exercise 2.** For the complier-population example, how much does the instrument change the average outcome? **Solution:** Only 30% compliers change treatment, each by effect 4, hence $.3(4)=1.2$, matching the reduced form.

**Exercise 3.** Why does a randomized scholarship offer not necessarily satisfy exclusion for schooling? **Solution:** The offer could affect finances, expectations or employment even among people whose schooling is unchanged. Those are potential direct pathways from the instrument to the outcome.

## Editorial status

**Version 5.4 — substantive editorial revision; no specialist certification.** Bibliographic identities and the scope of local-treatment-effect results were verified using author and institutional records; arithmetic was recalculated. No empirical instrument was certified exogenous, no original-paper theorem was fully reproved, and no claims of universal external validity are made.
