---
slug: beveridge-curve
title: "Beveridge curve: vacancies, unemployment and labor-market adjustment"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2010, 2006, 2021]
---

# Beveridge curve: vacancies and unemployment

**Definition.** The Beveridge curve is an empirical relationship between vacancy rates and unemployment rates, frequently downward-sloping across stages of a business cycle. It is a *locus of combinations* of two stocks, not a structural law that mandates a downward slope at every date. An outward movement may reflect matching efficiency, separation rates, hiring intensity, measured vacancies, or transition dynamics; it is **not automatically evidence of skill mismatch**. The concept connects [search and matching](search-and-matching.md), [vacancy creation](vacancy-creation.md), and the [2010 Nobel chapter](../chapters/2010.md).

## 1. Matching technology and steady-state locus

Normalize the labor force to one, so unemployment is $u=U/L$ and vacancies $v=V/L$. Let matches per labor-force member be $m=A u^\alpha v^{1-\alpha}$, job separations occur at hazard $s$, and unemployed workers find jobs at $f=m/u$. Unemployment evolves according to

$$
\dot u=s(1-u)-A u^\alpha v^{1-\alpha}.
$$

In a steady state, inflows equal outflows. Rearranging yields the **steady-state Beveridge locus**:

$$
s(1-u)=A u^\alpha v^{1-\alpha},\qquad
v=\left[\frac{s(1-u)}{A u^\alpha}\right]^{1/(1-\alpha)}.
$$

Holding $s$ and $A$ fixed, higher $u$ is associated with lower $v$ along the locus. Log differentiation provides a useful elasticity:

$$
\frac{d\log v}{du}=\frac{-1/(1-u)-\alpha/u}{1-\alpha}<0.
$$

This derivative refers to a particular steady-state benchmark; it does not imply that the observed path during a recession obeys the same derivative. Demand can fall, vacancies can adjust quickly, and unemployment can rise only after layoffs and slow reemployment. The dynamic trajectory often traces a loop rather than a fixed curve.

## 2. Numerical construction and interpretation

Take $s=.02$, $A=.5$, $\alpha=.5$. At unemployment $u=.10$, steady-state hiring must equal $.02\cdot.90=.018$ per labor-force member. The matching equation gives

$$
.018=.5\sqrt{.10v}\quad\Rightarrow\quad v=\frac{(.018/.5)^2}{.10}=.01296.
$$

Thus the steady-state vacancy rate is 1.296% in this invented economy. If unemployment is $.08$ at unchanged $A,s$, the necessary steady flow is $.02(.92)=.0184$ and $v=(.0184/.5)^2/.08=.016928$, or 1.6928%. These two points form a downward-sloping locus. A policymaker must not read them as two simultaneous causal experiments: equilibrium wages, labor force composition, and aggregate demand could respond as well.

Now reduce matching efficiency from $A=.5$ to $.4$ while keeping $u=.10$ and $s=.02$. To sustain the same flow of $.018$, vacancies must rise to $v=(.018/.4)^2/.10=.02025$. This is an *outward shift* in the model, but the data may show the same pattern when firms post more duplicated advertisements or when separation rates rise. It is unsafe to infer $A$ from one unemployment–vacancy point without separate information about hires and separations.

## 3. Movements, shifts, and time aggregation

A cyclical demand shock can reduce vacancy postings before the unemployment stock responds; the economy moves left and then up through the diagram. A productivity recovery can raise postings before accumulated long-term unemployment dissipates. Hysteresis is not proven by persistence alone, and the short-run relation may be positively sloped during extraordinary reallocations. A structural shift in searching behavior or geographic barriers can move the curve, as can labor-force participation changes that alter the denominator of unemployment rates.

Vacancy stocks come from employer surveys or online listings, which differ in treatment of part-time jobs, repeated advertisements, agency postings, and jobs advertised without a firm intention to hire. Hiring rates are flows over intervals; vacancies and unemployment are snapshots. Simply comparing monthly hires to an end-of-month vacancy count without correcting timing can bias a calibrated matching efficiency. The origin of a shift matters for policy: a vacancy subsidy does little for inaccessible jobs but may speed meetings if recruitment effort is scarce.

## 4. Unemployment duration and heterogeneity

Long-term joblessness may reduce search efficiency if skills depreciate, networks weaken, or employers screen on duration; those mechanisms require additional evidence. Let types $i$ have distinct $A_i$ and vacancy pools $v_i$. Total matches are $\sum_i A_i u_i^\alpha v_i^{1-\alpha}$, which need not equal $A (\sum_i u_i)^\alpha(\sum_i v_i)^{1-\alpha}$ for a constant $A$. As a counterexample, put unemployed workers in one sealed regional market and vacancies in another: a national matching formula predicts hires where none are feasible. The term **mismatch** should therefore be tied to occupational, spatial, informational or qualification constraints, not merely an outward aggregate point.

Unemployment rates exclude some discouraged workers and reflect classification choices. A fall in the labor-force denominator can reduce measured unemployment without improving the probability that a particular person finds a suitable job. Firm vacancies may also rise with unfilled low-quality jobs while wages remain unattractive; search frictions and wages should be modeled jointly. The [Hosios condition](hosios-condition.md) explains one narrow efficiency benchmark, while [natural-rate unemployment](natural-rate-unemployment.md) concerns longer-run labor-market regularities rather than a uniquely desirable unemployment target.

## 5. Causal designs and policy evaluation

One empirical strategy estimates hires by region and occupation, combining vacancy microdata with unemployment inflows, job-to-job transitions and duration distributions. Another uses time-varying separation series, rather than attributing every movement to matching efficiency. An exogenous policy or recruiting-platform rollout could identify a local change in matching technology, but spillovers between regions undermine a naive treated-versus-control comparison. Wage responses, migration, employer entry and job quality are important outcomes beyond unemployment levels. If a treatment increases postings but not hires, the curve could shift without a welfare improvement.

To test whether the static formula is credible, plot predicted steady-state hires against observed flow hires, inspect residual autocorrelation, and compare results across vacancy-data providers. Evaluate whether a model estimated before a large institutional shift can forecast after it. Changes in measurement and regime are competing hypotheses, not minor details to be hidden in an error term. Connected methods include [structural breaks](structural-break.md), [difference-in-differences](difference-in-differences.md), and [external validity](external-validity.md).

## 6. Solved exercises and failure cases

**Exercise A.** With $s=.03$, $u=.10$, $A=.6$ and $\alpha=.5$, calculate the steady vacancy share. **Solution:** $s(1-u)=.027$; $v=(.027/.6)^2/.1=.02025$. Compare this 2.025% vacancy rate with data measured at the same frequency, not a stock of *annual* advertisements.

**Exercise B.** At a fixed unemployment rate, matching efficiency declines by 20%. What happens to the required vacancy rate if $\alpha=.5$ and separations do not change? **Solution:** $v$ is proportional to $A^{-2}$. It increases by $(1/.8)^2=1.5625$, or 56.25%. This is a conditional comparative static; observed vacancies need not rise that much.

**Exercise C, counterexample.** Vacancies jump immediately after a temporary surge in recruitment, while worker job finding adjusts with delay. Both vacancies and unemployment may be high during transition. Does this contradict search theory? **Solution:** No. The downward locus was a *steady-state* restriction holding matching efficiency and separations fixed; its dynamic path is different.

## 7. Sources and review status

[Mortensen and Pissarides (1994)](https://doi.org/10.2307/2297896) provides a fundamental job-flow framework; [Petrongolo and Pissarides (2001)](https://doi.org/10.1257/jel.39.2.390) surveys empirical matching functions. The illustrative numbers here are constructed and are not estimates of either study. Source verification establishes publication identity, not replication of the studies. All equilibrium, measurement and distributional claims remain open to expert review. Follow [search and matching](search-and-matching.md), [vacancy creation](vacancy-creation.md), [wage bargaining](wage-bargaining.md), [2010 Nobel chapter](../chapters/2010.md), and the [bibliography](../catalog/bibliography.md).
