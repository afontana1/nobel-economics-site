---
slug: event-study-design
title: "Event-study identification and dynamic treatment effects"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2021, 2019]
---

# Event studies: causal effects before and after treatment

**What is an event study?** An event study indexes outcomes relative to the timing of a policy, birth, job loss, merger or treatment event. The phrase covers descriptive plots, financial-market announcement studies, and panel difference-in-differences designs. This article studies the **causal panel** use: estimating how treatment effects evolve over time while testing whether comparison groups plausibly represent untreated trends. A plotted coefficient at event time $k$ is not automatically causal, and an insignificant pretreatment coefficient does not demonstrate parallel trends.

## 1. Potential outcomes with staggered adoption

For unit $i$ and calendar period $t$, define first-treatment date $G_i$, with $G_i=\infty$ for never-treated units, and event time $k=t-G_i$. Let $Y_{it}(0)$ denote the outcome had unit $i$ not yet been treated; let $Y_{it}(g)$ represent the outcome under treatment beginning at $g$. A natural estimand is the group-time average treatment effect:

$$
ATT(g,t)=E[Y_{it}(g)-Y_{it}(0)\mid G_i=g],\qquad t\geq g.
$$

Dynamic effects aggregate $ATT(g,g+k)$ across groups eligible at event time $k$, with explicit **nonnegative weights** that identify which cohorts are included. If the treatment is irreversible, unexposed comparison units at time $t$ are those never treated or not yet treated. It is improper to treat early adopters as untreated comparisons for late adopters once early adopters have already received the program.

## 2. The simple two-period logic

Take a cohort $G=g$ and a comparison group $C$ not yet exposed in periods $g-1$ and $t$. Under consistency, no anticipatory effect at $g-1$, no uncontrolled spillovers and conditional or unconditional **parallel trends**:

$$
E[Y_t(0)-Y_{g-1}(0)\mid G=g]
=E[Y_t(0)-Y_{g-1}(0)\mid C],
$$

we obtain a cohort-specific estimator:

$$
ATT(g,t)=\{E[Y_t-Y_{g-1}\mid G=g]\}
-\{E[Y_t-Y_{g-1}\mid C]\}.
$$

This is a difference-in-differences estimate repeated for each cohort and event horizon. If comparison composition changes, baseline-weighting and missing-data assumptions matter. If people anticipate policy and change behavior before formal implementation, the putatively pre-event observations are already treated in an economic sense. Announced eligibility and actual implementation require distinct event definitions.

## 3. Why conventional two-way fixed-effect coefficients can mislead

A frequently estimated regression is:

$$
Y_{it}=\alpha_i+\lambda_t+\sum_{k\ne -1}\beta_k1\{t-G_i=k\}+\varepsilon_{it}.
$$

With staggered adoption and heterogeneous effects, the $\beta_k$ need not equal a clean average of the causal $ATT(g,g+k)$. Regression residualization may compare already-treated cohorts against differently treated cohorts. The resulting weights can be unintuitive or even negative, making an apparent lead coefficient nonzero despite no anticipation in any cohort. It is wrong to say that including unit and calendar-time fixed effects alone resolves this problem. Modern approaches instead estimate cohort-time effects using appropriate never-/not-yet-treated controls, or impute untreated potential outcomes from observations untreated at each period, then transparently aggregate.

**Synthetic calculation.** Cohort A adopts in year 3. Between years 2 and 4 its outcome goes from 20 to 32; a cohort that remains untreated over the window goes from 18 to 24. The two-period effect for A at year 4 is $(32-20)-(24-18)=6$. If a second cohort's comparable effect is 2 and both cohorts have equal eligible populations, their event-horizon average is $(6+2)/2=4$. An analyst who puts 80% weight on A instead reports $.8(6)+.2(2)=5.2$—a legitimate *different estimand* if those are declared population weights, not a universal treatment effect.

## 4. What pretrends can and cannot tell us

Event-time leads visualize outcome movements before treatment. A large systematic pretrend challenges the credibility of extrapolating control trends into the post-treatment period. Yet small pre-period samples can have low power, and conditioning on a successful pretrend test can itself distort inference. An absent pretrend does not establish the unobserved parallel-trends condition after treatment; differential shocks may begin with the event. Report individual leads, joint tests when useful, confidence bands, and the substantive size of plausible trend violations. Avoid interpreting noisy preperiod coefficients as evidence that effects start several years before an event without an actual anticipation mechanism.

**Counterexample.** A region adopts a worker-retraining program after its factories announce closures. Employment declines in anticipation. The measured event date is the program's legal start, but part of the employment effect is driven by layoffs scheduled before that date; neither a leads plot nor a regression coefficient isolates the program without accounting for the simultaneous shock. Similarly, treatment may be timed in response to local outcomes; absorbing year effects does not make timing as-if random.

## 5. Inference and responsible presentation

Treatment timing may cluster at states or hospitals, while outcomes are measured on individuals. Sampling thousands of people from only a handful of policy jurisdictions does not yield thousands of independent assignment units. Standard errors typically need clustering at the assignment level, with small-cluster inference or design-based alternatives when few groups exist. Event-time cells near the extremes may contain only early or late adopters. Plot the number and composition of contributing cohorts, use consistent baseline periods, explain never- versus not-yet-treated controls, and distinguish a balanced event horizon from one whose composition changes over time.

**Worked assessment.** (1) Two group-time effects are $-4$ and $-10$, with 25 and 75 eligible treated units. The population-weighted horizon effect is $(25(-4)+75(-10))/100=-8.5$. (2) If the control group becomes treated in the comparison period, the simple two-period formula is no longer an untreated counterfactual. (3) If a pre-event placebo estimate is .2 with standard error 2, failure to reject zero does *not* bound potential violations to .2; uncertainty is substantial. (4) Explain why average event-time estimates need their weights and risk sets disclosed rather than only their curves.

## Further identification details: risk sets and anticipation

A group-time estimator can use the same never-treated cohort repeatedly, but the cohorts contributing to a horizon must be eligible to be observed at that horizon. For example, a cohort treated just before the panel ends cannot contribute to a five-year-later effect. Dropping it changes composition. Weighting group effects by fixed baseline cohort size rather than by the observed current sample can prevent attrition from silently changing the policy target, provided sample inclusion is well measured. If individuals move between regions after adoption, location-based exposure and longitudinal individual exposure may diverge.

A careful sensitivity report asks how large a nonparallel post-period trend would be necessary to remove the estimated effect, not merely whether leads reject zero. Calendar-time controls address shocks shared by units; they cannot remove a shock that coincides with treatment for exactly the adopting cohort. Changing the event definition from announcement to implementation may change both the preperiod and the causal question. State whether the effect includes policy anticipation or only post-implementation exposure.


## Research map, applicability and limitations

Callaway and Sant’Anna (2021) formalize staggered group-time effects: [journal record](https://doi.org/10.1016/j.jeconom.2020.12.001). Borusyak, Jaravel and Spiess (2024) develop efficient imputation-based event-study estimators: [journal record](https://doi.org/10.1093/restud/rdae007). Neither paper is reproduced empirically here; the adoption dates, outcomes and weights above are **synthetic**. Verify precise inference assumptions and software implementations against the original articles before scholarly use. Financial-market event studies also require separate return-generating-model assumptions and should not be conflated with this panel-policy design.

**Related:** [Difference-in-differences](difference-in-differences.md) · [Treatment-effect heterogeneity](treatment-effect-heterogeneity.md) · [Child penalties](child-penalty.md) · [Cohort pseudo-panel](cohort-pseudo-panel.md) · [2021 Nobel chapter](../chapters/2021.md).
