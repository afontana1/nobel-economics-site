---
slug: natural-rate-unemployment
title: "Natural-rate unemployment, matching frictions and inflation"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2006, 2010]
---

# Natural-rate unemployment, matching frictions and inflation

## 1. A benchmark, not an immutable constant

The **natural rate of unemployment** is a model-dependent reference level consistent with prevailing real labor-market forces and appropriately anticipated nominal conditions. It need not equal zero, a welfare-optimal unemployment rate, the unemployment level observed in a particular year, or an exact central-bank policy target. Phelps and Friedman emphasized that anticipated inflation cannot indefinitely purchase unemployment below this benchmark in their expectations-adjusted analysis. Later Diamond–Mortensen–Pissarides search models explain how equilibrium unemployment can arise even when vacancies coexist with jobseekers.

The terms *natural rate*, *NAIRU* (non-accelerating-inflation rate of unemployment), *equilibrium unemployment* and *efficient unemployment* are often used loosely. They refer to different models or measurement exercises. A structural job-flow steady state can differ from an inflation-stabilizing unemployment threshold if wage rigidity, supply shocks or changing expectations are important. It can also differ from the socially efficient rate when search externalities exist.

## 2. A job-flow derivation

Let $u_t$ be the fraction of workers unemployed, $s$ the per-period probability that an employed worker separates, and $f$ the per-period probability that an unemployed worker finds a job. Under a constant labor force and flows measured over consistent intervals,

$$
u_{t+1}=u_t+s(1-u_t)-fu_t.
$$

At a steady state, $u_{t+1}=u_t=u^*$, hence

$$
0=s(1-u^*)-fu^*,\qquad u^*=\frac{s}{s+f}.
$$

If $s=.02$ and $f=.38$ per month, steady unemployment is $.02/.40=.05$, or 5%. An improvement to $f=.48$ at the same separation rate lowers $u^*$ to $.02/.50=.04$. The algebra establishes the direction inside this simple model; it does not tell us whether real-world hiring improvements are caused by training, aggregate demand or institutions.

The adjustment dynamic is $u_{t+1}-u^*= (1-s-f)(u_t-u^*)$. For $s+f<1$, convergence is monotone. When $s+f>1$ in a coarse time interval, the deviation alternates sign although probabilities remain bounded. Data commonly use continuous-time hazards or more careful timing to avoid discrete-flow approximations.

## 3. Endogenous job finding and vacancy creation

A matching function $M(U,V)=A U^\eta V^{1-\eta}$ converts unemployed workers $U$ and vacancies $V$ into matches. With tightness $\theta=V/U$,

$$
f(\theta)=M/U=A\theta^{1-\eta},\qquad
q(\theta)=M/V=A\theta^{-\eta}.
$$

More vacancies per unemployed worker raise the job-finding rate but lower the probability that any given vacancy fills. Equilibrium tightness depends on the cost of vacancies, expected match surplus, wage bargaining and productivity. A wage rule and a free-entry condition are required to close the model; the matching function by itself does not identify a natural unemployment rate.

A productivity improvement may increase expected match value and vacancy creation, raising $f$ and lowering steady unemployment. But technological displacement can simultaneously increase separations, and market power or wage-setting institutions can change vacancy incentives. The reduced-form relation between unemployment and inflation therefore does not provide a complete theory of the flow rates.

## 4. Inflation connection and interpretation

In a reduced-form Phillips relation $\pi_t=\pi_t^e-\alpha(u_t-u_t^n)+s_t$, the natural-rate parameter $u_t^n$ is the unemployment benchmark at which inflation equals expectations when $s_t=0$. If policy holds unemployment below this reference and expectations adjust in a particular way, inflation may accelerate. This is a *conditional* mechanism. It does not follow that $u_t^n$ is directly observable or fixed; an analyst must estimate it jointly with inflation expectations, cost shocks and slope parameters.

In many empirical models, the NAIRU is represented by a latent process such as $u_t^n=u_{t-1}^n+\xi_t$ and estimated using a state-space filter. The filter allocates observed movements between changing slack, shifting expectations and disturbances according to maintained smoothness and variance assumptions. A narrow confidence interval conditional on one filter is not proof of small uncertainty about the underlying concept. Different inflation measures or search models can give different estimates.

## 5. Efficient versus equilibrium unemployment

Job search creates matching externalities. A vacancy helps workers find jobs but can displace the probability that other vacancies match; unemployment affects firms' filling probabilities. Under special bargaining conditions—the Hosios condition—the decentralized search equilibrium can internalize these externalities. Otherwise equilibrium vacancies can be too high or too low relative to the social optimum. This means a naturally occurring steady state need not maximize welfare.

Institutional variables matter for both equilibrium and efficiency: unemployment insurance can improve search quality and insurance but may alter acceptance and posting incentives; firing rules, payroll taxes, education, geographic mobility and anti-discrimination policy can affect transitions. A change that mechanically lowers measured unemployment may still worsen job quality or participation. The unemployment *rate* alone cannot summarize labor-market welfare.

## 6. Data quality and causal evidence

Flow calculations require consistent hazard timing and definitions of job-to-job versus employment-to-unemployment moves. Changes in participation can make the unemployment rate fall while employment fails to grow. Geographic and demographic composition affect matching efficiency. Surveys and administrative records may disagree about separations and job starts. At business-cycle frequency, vacancy posting and separation rates respond endogenously to demand, so observing a correlation with unemployment does not identify the effect of any single policy.

One empirical strategy estimates job-finding and separation hazards from longitudinal worker panels and compares simulated unemployment paths with measured series. Another tests inflation expectations and labor-market slack with multiple alternative benchmarks. The research question determines which natural rate is appropriate: a stable state of job flows, an inflation forecast conditioning variable, or a welfare benchmark.

## 7. Exercises with solutions

**A. Flow equilibrium.** If separation probability $s=.03$ and job finding $f=.27$ monthly, compute steady unemployment. **Solution:** $u^*=.03/.30=.10$ or 10%.

**B. Comparative statics.** Keeping $s=.03$, if $f$ rises to .47, what is $u^*$? **Solution:** $.03/.50=.06$, or 6%.

**C. Matching intensity.** With $A=.5$, $\eta=.5$, and $\theta=4$, find $f$ and $q$. **Solution:** $f=.5\sqrt4=1$ and $q=.5/\sqrt4=.25$ per modeled period; the boundary $f=1$ warns against extrapolating the continuous matching formula to arbitrary discrete periods.

**D. Inflation interpretation.** With $u^n=4$, $u=5$, $\pi^e=2$, $\alpha=.5$, $s=0$, compute $\pi$. **Solution:** $\pi=2-.5(1)=1.5$; it is only a model-based contemporaneous forecast.

## 8. Duration, comparative statics and measurement

In the basic monthly flow model, the expected number of months unemployed before finding a job is $1/f$ when the job-finding event follows a geometric hazard and each month is an independent opportunity. With $f=.25$ per month, expected unemployment duration is four months. Lowering separations $s$ reduces steady unemployment even without changing duration; increasing job finding $f$ both lowers steady unemployment and shortens expected spells. These mechanisms require different policies and empirical measures.

Comparative statics are explicit:

$$
\frac{\partial u^*}{\partial s}=\frac{f}{(s+f)^2}>0,\qquad
\frac{\partial u^*}{\partial f}=-\frac{s}{(s+f)^2}<0.
$$

With $s=.02$, $f=.38$, a .01 increase in $f$ changes steady unemployment by approximately $-.02(.01)/(.4)^2=-.00125$ (a 0.125-percentage-point decline). The exact new steady-state rate is $.02/.41\approx4.878\%$, about .122 percentage points below 5%. The derivative approximation is accurate for a small change.

Unemployment counts exclude some nonparticipants who want work. A policymaker interested in labor-market slack should additionally examine employment-to-population ratios, hours, underemployment, vacancy filling and transitions into nonparticipation. These data do not collapse into a single universally correct 'natural' rate.

## 9. References and connections

- [Phelps (1967)](https://doi.org/10.2307/2552025) and [Friedman (1968)](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf): expectations and long-run unemployment benchmark.
- [Mortensen and Pissarides (1994), job creation and destruction](https://doi.org/10.2307/2297896): search-friction labor-market development.
- [Diamond (1982), *Aggregate Demand Management in Search Equilibrium*](https://doi.org/10.1086/261099): search equilibria and decentralized market frictions.

See [search and matching](search-and-matching.md), [Beveridge curve](beveridge-curve.md), [Hosios condition](hosios-condition.md), [expectations-augmented Phillips curve](expectations-augmented-phillips.md), and the [2010 Nobel chapter](../chapters/2010.md). Numerical hazards and parameters are invented and have not been estimated for a national labor market. **Status: substantive teaching revision, unreviewed.**
