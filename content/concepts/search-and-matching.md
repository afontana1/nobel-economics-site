---
slug: search-and-matching
title: "Search and matching: unemployment despite vacant jobs"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2010, 2006, 2021]
---

# Search and matching: why jobs and jobseekers coexist

**Definition.** Search-and-matching theory models the costly, uncertain time required for workers and firms to find acceptable partners. Its distinctive prediction is that **unemployment can coexist with vacancies**, even without wage rigidity, because offers, information, geography, and match quality are imperfect. It is not a theory that every unemployed worker is involuntarily idle or that a matching function alone identifies why unemployment changes. A stock of unemployed workers can generate a flow of hires, while an incumbent employee can quit or lose a job. See the [Beveridge curve](beveridge-curve.md), [vacancy creation](vacancy-creation.md), [wage bargaining](wage-bargaining.md), and the [2010 prize chapter](../chapters/2010.md).

## 1. Primitive environment and matching technology

Use continuous time, with unemployed people $U$, posted vacancies $V$, and new matches per unit time $M(U,V)$. The textbook Cobb–Douglas approximation is

$$
M(U,V)=A U^{\alpha}V^{1-\alpha},\qquad 0<\alpha<1,\ A>0.
$$

Here $A$ summarizes matching effectiveness **conditional on measured units and the maintained functional form**. Labor-market tightness is $\theta=V/U$. The job-finding rate for an unemployed worker and the vacancy-filling rate for a firm are, respectively,

$$
f(\theta)=\frac{M}{U}=A\theta^{1-\alpha},\qquad q(\theta)=\frac{M}{V}=A\theta^{-\alpha},\qquad f=\theta q.
$$

The last identity follows from counting **the same matches** from worker and firm sides. For $\alpha=1/2$, doubling tightness multiplies the worker's finding hazard by $\sqrt{2}$ but divides the vacancy's filling hazard by $\sqrt{2}$. Neither statement alone says how equilibrium vacancies respond to policy. With continuous-time intensities, $f$ and $q$ are hazard **rates**, not probabilities: a rate greater than one per year is possible. The probability of finding a job within duration $t$ under a constant hazard $f$ is $1-e^{-ft}$, not $ft$ for large $t$.

Not every establishment vacancy is observed; multiple applications, recruiting effort, on-the-job search, hiring from outside the measured unemployed pool, and vacancies with heterogeneous quality complicate aggregation. Firms often have internal hiring pipelines, and aggregate $A$ can shift when recruitment intensity changes even without a change in workers' skills. The survey by Petrongolo and Pissarides (2001) discusses such identification and aggregation concerns.

## 2. From individual spells to aggregate unemployment

Let $L$ be a fixed labor force, $u=U/L$, and $s$ an exogenous separation hazard for employed workers. In a benchmark without participation flows,

$$
\dot{u}=s(1-u)-f(\theta)u.
$$

A steady state requires $s(1-u^*)=f(\theta)u^*$, giving

$$
u^*=\frac{s}{s+f(\theta)}.
$$

This is a stock-flow identity under stationary hazards, not an assertion that separation is independent of wages or business conditions. For $s=.04$ and $f=.36$ per unit time, the steady unemployment share is $.04/.40=.10$. If improved recruiting changes $f$ to $.46$ while $s$ stays $.04$, the steady share drops to $.08$. The **transition** does not instantly reach $.08$: with constant hazards the solution is $u(t)=u^*+[u(0)-u^*]e^{-(s+f)t}$. A policy evaluation must distinguish stocks, transitions, and annualized versus monthly rates.

## 3. Worked matching example with units

Consider an artificial market with $U=100$ unemployed workers, $V=64$ vacancies and $A=.6$, $\alpha=.5$. Then $M=.6\sqrt{100\cdot64}=48$ matches per time unit. The implied rates are $f=.48$ and $q=.75$. Given 100 workers, the worker-to-vacancy ratio is not the same thing as the job-finding rate: it is $U/V=1.5625$. A vacancy's mean filling duration under a constant Poisson hazard is $1/.75=1.333$ time units; an unemployed worker's mean unemployment spell, absent exits for other reasons, is $1/.48\approx2.083$. Those expected durations are synthetic and are **not** forecasts for any actual country.

Now hold $U$ fixed and increase vacancies to $V=100$. Matches rise to $60$; the worker finding rate rises to $.60$, while the firm's filling rate **falls** to $.60$. Vacancies increase hiring but congest one another. A recruitment subsidy can therefore benefit unemployed workers while reducing the productivity of an individual vacancy. It can also draw people into the labor force, modifying $U$ rather than holding it fixed.

## 4. Value functions: why productivity does not map one-to-one into wages

Let employed flow earnings be $w$, unemployment flow value be $b$, and discount rate $r$. Write worker value functions with a finding hazard $f$ and separation hazard $s$:

$$
rW=w+s(H-W),\qquad rH=b+f(W-H).
$$

Subtracting gives the worker surplus, $W-H=(w-b)/(r+s+f)$ **if $w$ and the hazards are treated as fixed**. The firm with a filled job has flow revenue $y-w$, so its value relative to no job is $J=(y-w)/(r+s)$ when there is no employed capital cost or continuation option. These simplified values show how outside opportunities and separation influence the division of output. The complete equilibrium also specifies vacancy posting, free entry, and wage formation; see [wage bargaining](wage-bargaining.md) and [vacancy creation](vacancy-creation.md). One cannot substitute arbitrary wages and tightness into the equilibrium equations and call the result a general equilibrium.

## 5. Efficiency and failed intuition

A private match creates gains for a worker and firm but also changes the probability that *other* workers and vacancies meet. This congestion and thick-market effect creates a search externality. Under particular assumptions, an appropriate bargaining share can internalize it; the [Hosios condition](hosios-condition.md) is not a universal efficiency theorem. Another important failure case is a geographically segmented market: adding vacancies to an unreachable region does not create the same hires as adding accessible vacancies locally. Equally, the model's worker count is not an ethical measure of people's worth; health, unpaid work, and caregiving affect participation.

## 6. Empirical strategy and competing explanations

A credible matching-function estimate needs the timing of vacancy postings and hires, independent measures of recruiting intensity, and careful treatment of vacancy survival. Regressions of log hires on log vacancies and log unemployment can have simultaneity because expected hiring affects postings. Administrative vacancy records can include duplicate advertisements, while survey unemployment excludes some jobseekers. Separations may respond endogenously to productivity; the basic stock-flow calibration that treats $s$ as fixed can understate job destruction in downturns. One should estimate a joint process for flows, composition, and job quality rather than announce an outward Beveridge shift as proof of skill mismatch. Follow [natural-rate unemployment](natural-rate-unemployment.md) for a distinct concept and [causal inference](causal-inference.md) for designs that identify policy effects.

## 7. Solved exercises

**Exercise A.** With $A=.4$, $\alpha=.5$, $U=225$, $V=100$, compute matches, $f$, and $q$. **Solution:** $M=.4(15)(10)=60$; $f=60/225=.26667$; $q=60/100=.6$. The rates refer to a common time unit; they cannot be interpreted as a causal effect of hiring subsidies.

**Exercise B.** If separations are $s=.03$ and finding hazard is $f=.27$, what are steady unemployment and the convergence rate? **Solution:** $u^*=.03/.30=.10$ and convergence exponent $.30$ per time unit. Halving $s$ does not halve $u$ unless $f$ is large relative to $s$ and unchanged. This is why a stock is a nonlinear function of flow hazards.

**Exercise C, counterexample.** Suppose two regions have $(U,V)=(100,0)$ and $(0,100)$ and prohibit migration. A national matching function applied to $(100,100)$ could predict positive matches, but separate regional matching functions predict zero in both regions. **Lesson:** aggregate matching success is not invariant to geographic aggregation or eligibility constraints.

## 8. Research provenance, limits and linked reading

**Primary/original research and overview:** [Diamond (1982), search coordination](https://doi.org/10.1086/261099); [Mortensen and Pissarides (1994), job creation and destruction](https://doi.org/10.2307/2297896); [Petrongolo and Pissarides (2001), matching-function evidence](https://doi.org/10.1257/jel.39.2.390). These links identify published research, not a claim that the synthetic example duplicates any published dataset. The Cobb–Douglas function and fixed-$s$ equations above are pedagogical simplifications. Original-paper proofs, parameter estimates, and the external validity of any labor-market policy application require separate specialist review. Further links: [matching markets](matching-markets.md), [wage bargaining](wage-bargaining.md), [2010 laureates](../chapters/2010.md), and [research bibliography](../catalog/bibliography.md).
