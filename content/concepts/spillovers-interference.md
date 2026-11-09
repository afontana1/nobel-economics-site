---
slug: spillovers-interference
title: "Spillovers, interference, and treatment saturation"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2019, 2021, 2009]
---

# Spillovers and interference: when treatment crosses unit boundaries

**Definition.** Standard potential-outcomes notation $Y_i(d)$ assumes one unit's treatment does not affect another unit's outcome, often called the no-interference part of SUTVA. In schools, labor markets, vaccination programs, microcredit, training, information diffusion and environmental policy this assumption can be implausible. A treated person may alter competitors' employment chances or neighbors' health. The policy question then involves **direct**, **indirect** and **total** effects, and estimation depends on exposure mapping and the treatment-assignment design.

## 1. A richer potential-outcomes model

With $N$ units, the most general notation is $Y_i(\mathbf D)$ where $\mathbf D=(D_1,\ldots,D_N)$ is the assignment vector. This is impossible to estimate without structure for large $N$. A common simplifying exposure map is:

$$
Y_i(D_i,S_i),\qquad S_i=\frac{1}{|\mathcal N_i|}\sum_{j\in\mathcal N_i}D_j,
$$

where $S_i$ is the treated share among neighbors $\mathcal N_i$. This assumes peer exposure depends on the share, not on which specific neighbor is treated or on their characteristics. Such exposure restrictions are scientific assumptions, not implied by randomization. Geographic distance, household contact and network topology may matter. Measurement of edges can be imperfect and itself treatment-dependent.

## 2. Direct and spillover effects are separate quantities

At fixed exposure $s$, a direct effect is $DE(s)=E[Y_i(1,s)-Y_i(0,s)]$. At fixed personal treatment $d$, a spillover effect is $IE_d(s_1,s_0)=E[Y_i(d,s_1)-Y_i(d,s_0)]$. A policy that moves treatment coverage from 20% to 80% changes both assignments and exposure. Its **total effect** must average over the induced joint distribution of $D_i$ and $S_i$, not simply multiply one individual's direct effect by the number newly treated.

Consider a linear toy outcome model:

$$
Y_i(d,s)=50+8d+4s-3ds.
$$

The direct effect is $DE(s)=8-3s$, falling from 8 at zero peer coverage to 5 at full coverage. Among untreated people the spillover from $s=0$ to $s=.5$ is $4(.5)=2$. For treated people the same spillover is $(4-3)(.5)=.5$. The $ds$ interaction means effects are not additive across individual and neighborhood treatment. These coefficients are entirely **synthetic**, not claims about any measured program.

## 3. Randomizing saturation and exposure

If whole communities are assigned different saturation rates and individual treatment is also randomized within them, one can sometimes identify direct and spillover contrasts separately. For example, randomly assign neighborhoods to have 25% or 75% of residents eligible for treatment, then randomly draw eligibility within each neighborhood. Compare untreated residents in high- and low-saturation neighborhoods for spillovers, and treated versus untreated residents within saturation arms for direct effects. Correct inference must recognize neighborhoods—not every individual within them—as part of the randomization structure. The design also requires limited interference *between* clusters; commuters and relatives can violate that boundary.

The estimand depends on whether random assignment affects eligibility, offers or actual treatment received. Noncompliance and spillovers can coexist, in which case conventional instrumental-variable exclusion assumptions may fail: an instrument that changes one participant's treatment can alter neighbors' outcomes. A Wald ratio intended to estimate a direct complier effect will not generally do so if eligibility also influences others through networks.

## 4. Failure cases in familiar designs

**Training displacement.** A local program increases employment for participants by helping them compete for a fixed number of vacancies. A comparison of participants with nonparticipants may show positive individual gains even when total local employment does not change, because some nonparticipants lose jobs. Scaling treatment can change the effect itself. A policy cost-benefit analysis must count effects on competitors as well as recipients.

**School assignment.** Students admitted to a selective school affect peer quality, teacher allocation and waitlists. Assigning a student to one school changes another student's opportunity. The assignment mechanism can be individually strategy-proof while welfare effects are general equilibrium and depend on the full matching. The no-interference version of a school-treatment ATE may not exist as a stable individual quantity.

**Geographic spillover.** If a municipality adopts an environmental rule and neighboring counties experience cleaner air, those neighbors are contaminated controls. This may bias a difference-in-differences contrast toward zero when neighbors benefit. Alternatively, polluting firms may relocate to neighbors, biasing the contrast in the opposite direction.

## 5. Network estimation and identification dangers

Observing that friends have similar outcomes does not reveal causal peer effects. Homophily (similar people forming friendships), common shocks (same teacher or neighborhood), and simultaneity (friends influence each other at once) create the reflection problem. Time-varying networks may be responses to treatment. Network instruments need exclusion restrictions that are often difficult to defend. Explicitly map treatment and interference paths, collect neighbor identities where ethically permissible, and use randomized variation in exposure where available.

When exposure follows a smooth geographic kernel instead of a bounded network, researchers may specify a distance-decay model and estimate its parameters. Misspecification can produce deceptively precise indirect effects. Sensitivity analysis should vary neighborhood definitions and study whether results change as the network boundary expands.

## 6. Exercises with answers

**Problem 1.** In the toy model above, compute direct effect at $s=.6$. **Solution:** $8-3(.6)=6.2$. **Problem 2.** For untreated units, raising $s$ from .2 to .8 changes predicted outcome by $4(.8-.2)=2.4$. **Problem 3.** If individual treatment is randomized but communities have fixed rates of assignment, can an ordinary individual-level standard error ignore community clustering? **Solution:** generally no; treatment exposure and errors can be correlated within communities. **Problem 4.** Can a randomized offer instrument identify the private treatment effect if it also changes untreated friends' outcomes? **Solution:** exclusion for a simple no-interference IV estimand fails; the policy estimand and network response must be modeled.

## Further design issue: market equilibrium and exposure distributions

A treatment can produce benefits locally and still have offsetting system-wide effects. For example, tutoring may improve the grades of assigned students while changing the classroom composition experienced by untreated classmates. Randomizing classrooms can identify some within-school mechanisms, but reallocating teachers or peer groups across the entire district may alter the response. Likewise, a subsidy can raise one firm's employment while drawing workers away from competing firms. These are not necessarily failures of experimental implementation; they are different estimands at different policy saturations.

When evaluating network spillovers, specifying a radius such as one kilometer assumes a particular contact structure. Spillovers might propagate through supply chains or shared social media groups instead. One practical check compares estimates under several plausible exposure definitions, but choosing the definition that produces the strongest result is outcome-driven specification search. A prespecified exposure model, transparent assignment probabilities and sensitivity to boundary choices make the analysis more informative. Negative spillovers should be included in social cost-benefit calculations even when the treated group's direct effect is positive.


## Research route and limitations

Miguel and Kremer (2004), [economics research and field-study record](https://emiguel.econ.berkeley.edu/research/worms-identifying-impacts-on-education-and-health-in-the-presence-of-treatment-externalities/), study treatment externalities in school-based deworming. Their design motivated methods for measuring geographic spillovers, but the numerical model here is not from that paper. Rosenbaum (2007), [Interference Between Units in Randomized Experiments](https://doi.org/10.1198/016214506000001112), discusses interference concerns in randomized designs. Attribution and publication metadata were checked; exact replication and full theorem verification remain outstanding. These examples are synthetic teaching calculations, not estimated spillover coefficients.

**Related:** [Cluster randomization](cluster-randomization.md) · [Experimental economics](experimental-economics.md) · [External validity](external-validity.md) · [Causal DAGs](causal-directed-acyclic-graphs.md) · [Synthetic control](synthetic-control.md) · [2019 Nobel chapter](../chapters/2019.md).
