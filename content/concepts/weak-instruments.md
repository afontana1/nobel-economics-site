---
slug: weak-instruments
title: "Weak instruments: identification, estimation, and reliable inference"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2021, 2013, 2024]
---

# Weak instruments: when the first stage does not identify the causal effect

**Definition.** An instrumental variable is *weak* when variation in the candidate instrument has too little predictive power for the endogenous regressor to support ordinary strong-identification approximations. Weak identification is distinct from an *invalid* instrument: a powerful predictor can fail exclusion, whereas a genuinely exogenous instrument can predict treatment only slightly. Both problems can coexist. In practice an apparently precise treatment regression may become highly unstable after introducing an IV, and conventional two-stage-least-squares confidence intervals can have incorrect coverage.

## 1. A structural equation and two separate requirements

For centered variables, write $Y_i=\beta D_i+u_i$ and $D_i=\pi Z_i+v_i$, with $E[Z_i u_i]=0$ and $E[Z_i^2]>0$. The moment condition is $E[Z(Y-\beta D)]=0$. Solving gives the population IV coefficient:

$$
\beta=\frac{E[ZY]}{E[ZD]}\quad\text{provided}\quad E[ZD]\ne0.
$$

*Exogeneity* is a restriction on the numerator's confounding component; *relevance* means the denominator does not vanish. Substituting $Y=\beta D+u$ into the sample ratio yields:

$$
\widehat\beta_{IV}-\beta=\frac{n^{-1}\sum_i Z_i u_i}{n^{-1}\sum_i Z_i D_i}.
$$

Under strong identification the denominator converges to a nonzero constant, giving a standard central-limit approximation. Under local-to-zero sequences $\pi=c/\sqrt n$, numerator and denominator fluctuate on the same asymptotic scale. Their ratio is not generally normally distributed, has heavy tails, and can be highly biased in a finite sample. Simply reporting a conventional $t$ statistic ignores the denominator's sampling uncertainty.

## 2. First-stage diagnostics are context dependent

The sample first stage regresses $D$ on instruments and all included exogenous covariates. Researchers report the excluded-instrument coefficient, its standard error, the relevant partial $R^2$, and an identification-strength diagnostic appropriate to the estimator, heteroskedasticity, and clustering. A familiar first-stage $F>10$ rule is **not** a universal theorem: its calibration depends on how many instruments and endogenous regressors are included, the desired bias/size tolerance, and the error covariance structure. With one instrument and conventional homoskedastic errors, the first-stage $F$ equals the squared first-stage $t$ statistic. That equivalence need not extend to clustered or complex GMM settings.

Another problem is *many weak instruments*. Adding a large group of individually feeble predictors can raise in-sample fit while magnifying finite-sample bias. Pretesting on the same outcomes and selecting the strongest apparent instruments inflates nominal significance. Diagnostic output should be accompanied by institutional arguments for exclusion, not substituted for them. The [instrumental-variables overview](instrumental-variables.md) explains why first-stage strength alone cannot confer causal validity.

## 3. Synthetic Wald calculations and sensitivity

Suppose an invented encouragement variable raises treatment take-up from $0.40$ to $0.44$ and raises mean outcomes from $50$ to $50.12$. The reduced form is $0.12$ and first stage $0.04$, implying $\widehat\beta=3$. If the measured reduced form were $0.16$, the same first stage would imply $4$; if the first stage were $0.02$, the original reduced form would imply $6$. These exercises show ratio instability, **not** the actual sampling distribution or a confidence interval.

For a second example, consider $\widehat\pi=0.04$ with conventional standard error $0.03$; the squared $t$ is $1.78$. Even if the IV point estimate were 3 and its conventional standard error 1, a normal interval of $[1.04,4.96]$ should not be trusted simply because the software prints it. Identification-robust inference, developed in the [Anderson–Rubin article](anderson-rubin-inference.md), instead tests each hypothesized coefficient without dividing by the uncertain first stage.

## 4. What a defensible analysis looks like

Begin by graphing treatment and outcome means by instrument status and timing. Show the first stage and reduced form separately, including sample sizes and the variation left after conditioning on controls. Specify what policy-induced *compliers* or margins are actually moved; under effect heterogeneity, even strong instruments target effects for particular populations. Examine exclusion pathways: direct effects, spatial spillovers, selection into exposure, general equilibrium responses, and measurement error in the instrument. Use weak-identification-robust tests and report their confidence set, which can be wide, disconnected, or unbounded. A wide set is evidence of limited information, not a software defect.

With multiple endogenous variables, the smallest strength-relevant eigenvalue and conditional first-stage information matter, rather than one overall regression fit. When errors are correlated within regions or sites, the effective sampling unit and appropriate cluster-robust diagnostics must be identified before inference. Sensitivity analysis for an exclusion failure is separate from the problem of a small first stage: even a perfectly measured weak instrument does not repair an invalid causal pathway.

## 5. Failure cases, policy interpretation, and exercises

**Failure case A:** A school-leaving-law instrument predicts education weakly after adding state and cohort controls. Exclusion might remain defensible, but the data may no longer distinguish large positive from moderate negative returns. **Failure case B:** An economic shock strongly predicts treatment but directly changes households' resources. A high first-stage $F$ does not rescue exclusion. **Failure case C:** Investigators choose among 80 candidate instruments by the strongest first-stage statistics and fail to account for that search; conventional post-selection confidence intervals are not calibrated.

**Exercise 1 (solved).** Reduced form $0.09$, first stage $0.03$: Wald effect $3$. If an allowed direct effect of the instrument is $0.015$, the adjusted ratio is $(0.09-0.015)/0.03=2.5$. **Exercise 2 (solved).** First-stage coefficient $0.06$, homoskedastic standard error $0.02$: $t=3$, hence the one-instrument conventional $F=9$. Explain why this is not a verdict that exclusion holds: it is a relevance statistic only. **Exercise 3 (solved).** If the first stage equals zero in the population, the ratio defining IV is undefined; identification-robust methods can correctly signal lack of a finite identified range rather than inventing a precise point estimate.

## Sources, provenance, and neighbors

**Primary research and review:** Stock, Wright and Yogo (2002), [*A Survey of Weak Instruments and Weak Identification in GMM*](https://doi.org/10.1198/073500102288618658), on anomalous asymptotics and robust tests; Anderson and Rubin (1949), [original estimation study](https://doi.org/10.1214/aoms/1177730090), on inference without solving a noisy ratio. See the [2021 natural-experiments chapter](../chapters/2021.md), [2013 GMM chapter](../chapters/2013.md), [overidentification tests](overidentification-tests.md), and [partial identification](partial-identification.md).

**Scope:** All numerical cases above are synthetic. No paper-specific empirical claim was replicated; the derivation is a pedagogical specialization. Original proofs, finite-sample performance and choice of weak-IV critical values need expert checking in the intended empirical setting.


## 6. Local identification and information geometry

The first-stage parameter measures how strongly the distribution of an endogenous treatment moves with an otherwise credible instrument. To see why repeated sampling does not automatically solve weakness, suppose the instrument coefficient approaches zero as the sample expands. If it equals a fixed nonzero number, the first-stage signal grows relative to estimation noise as sample size increases. If instead it equals $c/\sqrt n$, that signal-to-noise ratio need not diverge. Increasing the number of observations along such a sequence does not produce the conventional normal approximation for a ratio of two noisy estimates. This *local-to-zero* construction is a rigorous warning against relying only on large-$n$ slogans.

A graphical reading of reduced-form versus first-stage estimates is useful. Plot the reduced-form difference on the vertical axis and first-stage difference on the horizontal axis, together with their joint uncertainty ellipse. Every ray through the origin corresponds to a possible IV ratio. If the ellipse approaches or crosses the vertical axis, the implied range of slopes can be enormous or unbounded. Conventional delta-method intervals effectively linearize around one estimated ratio; that approximation is fragile near a zero denominator. This geometric account helps explain why weak-IV-robust confidence sets can be disconnected.

In a many-instrument specification, report how the coefficient changes when scientifically justified instruments are added or removed and whether they predict treatment out of sample. Strong *in-sample* prediction by numerous flexible instruments can reflect overfitting rather than reliable identifying information. Statistical regularization may stabilize prediction while requiring adjusted inference. The core substantive question remains whether the variation induced by the instrument is plausibly exogenous to unobserved potential outcomes.

**Research design exercise (solved).** Imagine two randomized encouragements with first-stage effects $.02$ and $.20$, respectively, and proportional reduced-form effects $.06$ and $.60$. Both imply a ratio of 3. The second provides stronger treatment variation, but that alone does not prove both encouragements act solely through treatment. If one also changes information, attitudes, or network exposure, its IV interpretation may fail despite numerical agreement. Report the behavior of identified populations and the causal pathway for each encouragement.

