---
slug: new-keynesian-phillips
title: "New Keynesian Phillips curve"
status: deep-concept-revision-unreviewed
related_prize_years: [2026, 2006, 1995, 2004]
revision: v2.8
---

# New Keynesian Phillips curve: future prices, marginal cost and inflation today

**Definition.** The forward-looking New Keynesian Phillips curve (NKPC) describes inflation produced by firms that cannot all reset prices simultaneously. Under specific assumptions, current inflation depends on **expected future inflation** and the real marginal cost of producing output. It is not a universal stable tradeoff between unemployment and inflation and does not imply the central bank can painlessly control inflation by making an announcement.

## 1. The price-setting mechanism

A firm sells a differentiated good with demand elasticity $\varepsilon>1$. If it could choose its price freely and faced constant nominal marginal cost $MC$, its unconstrained price is a markup $P=\varepsilon MC/(\varepsilon-1)$. But firms may face costs, contracts or practical obstacles to frequent price adjustment. In the baseline Calvo model, each firm independently receives an opportunity to change its nominal price with probability $1-\theta$ each period. The expected fixed-price spell is $1/(1-\theta)$ periods in the stationary geometric setting.

A firm allowed to reset price at date $t$ knows that its chosen price may apply in several future states. Therefore it cares about expected future costs, discounting and demand. Schematic optimality requires a sum of discounted expected nominal markups over the duration of the price to balance:

$$
\sum_{k=0}^{\infty}\theta^kE_t\left[Q_{t,t+k}Y_{t+k|t}\left(P_t^*-\frac{\varepsilon}{\varepsilon-1}MC_{t+k}\right)\right]=0.
$$

Here $P_t^*$ is the reset price, $Q$ incorporates discounting and suitable units, and $Y_{t+k|t}$ is the demand at the inherited reset price. This is a schematic equation with suppressed equilibrium-specific indexing; it shows why future expected costs matter, not a universal firm first-order condition for every demand system.

## 2. From optimal reset prices to aggregate inflation

In a zero-steady-state-inflation benchmark, a common log-linearization produces:

$$
\pi_t=\beta E_t\pi_{t+1}+\lambda\widehat{mc}_t,
\qquad \lambda=\frac{(1-\theta)(1-\beta\theta)}{\theta}.
$$

The marginal-cost gap $\widehat{mc}_t$ is distinct from observed wage growth. It depends on productivity, labor disutility, markups and other wedges. If $\widehat{mc}_t\approx\xi x_t$ for an output gap $x_t$, the NKPC becomes:

$$
\pi_t=\beta E_t\pi_{t+1}+\kappa x_t+u_t,\qquad\kappa=\lambda\xi.
$$

The cost-push disturbance $u_t$ captures shocks or wedges beyond the benchmark, such as a variable desired markup, when correctly modeled. Do not interpret an observed correlation between inflation and the output gap as an estimate of the structural $\kappa$ without identifying expectations and cost shocks.

## 3. Numerical derivation and sensitivity

Set $\beta=.99$, $\theta=.75$ and $\xi=1.2$. Then $\lambda=(.25)(1-.7425)/.75\approx.08583$ and $\kappa\approx.103$. If next-period inflation is expected to be 2% (0.02), $x_t=.01$ and $u_t=0$, the current period's inflation is approximately $.99(.02)+.103(.01)=.02083$, or 2.083%. The gap adds roughly 0.103 percentage point here, not 10.3 percentage points. If costs independently rise, $u_t$ shifts inflation even with a zero gap. Treat this as a **toy log-linear calculation**, not an actual economy forecast.

As $\theta$ approaches one, prices are adjusted less often and the simple slope becomes flatter under fixed other parameters. But price microdata reveal different sectors, sales, changes in product composition and heterogeneous price durations. Real rigidities can also make marginal cost respond differently to output, changing $\xi$. A flat estimated inflation-output relation may reflect anchored expectations, weak shock variation or omitted cost disturbances; it is not necessarily direct evidence of highly sticky prices.

## 4. Expectations, dynamics and policy

Iterating the textbook equation forward under an appropriate boundedness condition gives inflation as a discounted expected sequence of marginal-cost gaps and shocks. Current inflation can therefore respond to news about expected future costs. Yet expectations themselves may be backward-looking, heterogeneous, survey-dependent or strategically shaped by a central bank's credibility. Assuming all households and firms instantly infer the full general equilibrium from an announcement is an especially strong empirical assumption.

Inflation stabilization can conflict with output stabilization when cost-push shocks drive inflation up as output weakens. This tradeoff differs from a purely demand-driven shock, for which stable inflation and a closing output gap may coincide. Under some models, optimal policy responds to **changes** in the output gap and inherits earlier commitments. That distinction is a key part of Woodford's contribution to welfare-based monetary analysis and to Kydland–Prescott's broader problem of policy time consistency.

## 5. Identification and common errors

A researcher might measure nominal price changes at stores, derive marginal cost from wage and productivity data, measure inflation expectations by surveys, and estimate an NKPC. Each step introduces errors: surveys may not capture decision makers' true information sets; marginal cost depends on imputed markups; shock regressors can correlate with omitted demand forces; and output gaps are revised. Instrumental-variable estimation may help with simultaneity but only when the proposed instruments satisfy exclusion and relevance. Cross-country differences in pricing patterns can also reflect differences in measurement rather than different structural parameters.

**Exercises.** (1) Recompute the slope at $\theta=.5$: $\lambda=.5(1-.495)/.5=.505$, yielding $\kappa=.606$ at $\xi=1.2$. Explain why the much steeper curve depends on the stylized Calvo assumption. (2) With $E_t\pi_{t+1}=0$, $\kappa=.5$, and $u=.02$, find the output gap that exactly stabilizes inflation: $x=-.04$. Why might a central bank reject such a large contraction? It values output and employment stabilization too.

**Primary reading:** Calvo (1983), [*Staggered Prices in a Utility-Maximizing Framework*](https://doi.org/10.1016/0304-3932(83)90060-0); Woodford (2003), [publisher](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices); [2026 research chapter](../chapters/2026.md). The particular coefficients are model dependent and require proof checking against the full stated economy.

**Related:** [New Keynesian IS](new-keynesian-is.md) · [Taylor principle](taylor-principle.md) · [Rational expectations](rational-expectations.md) · [Credible commitment](credible-commitment.md).


## 6. Forward solution and why the terminal condition matters

Iterate $\pi_t=\beta E_t\pi_{t+1}+\kappa x_t+u_t$ forward $H$ periods:

$$
\pi_t=\beta^H E_t\pi_{t+H}
+\sum_{j=0}^{H-1}\beta^jE_t(\kappa x_{t+j}+u_{t+j}).
$$

If $\beta^H E_t\pi_{t+H}\to0$ under a legitimate boundedness condition, current inflation reflects the discounted expected future sequence of marginal-cost or output-gap pressures and cost shocks. This shows how credible expected policy matters: firms resetting prices consider future conditions. But it also exposes a limitation. If long-horizon expectations are unanchored, the terminal term cannot casually be assumed away. An inflation-target policy must help explain why the terminal equilibrium condition is credible.

**Impulse exercise.** Set $\beta=.9$, $\kappa=.1$, no cost shocks, and suppose the expected output gap equals +2% today, +1% next period and zero afterward. Then $\pi_t=.1(.02)+.9(.1)(.01)=.0029$, or 0.29 percentage point in log approximation. If expected next-period output is instead negative one percent, current inflation drops to $0.11$ point. These are partial paths with assumed expectations, not identified structural shocks.

## 7. Price dispersion and welfare complications

With staggered nominal prices, firms temporarily charge different relative prices even when their technologies are identical. Households substitute across goods, causing production to become inefficiently dispersed. Thus monetary-policy welfare costs include price dispersion and variation in real output, not merely a statistical inflation variance. Trend inflation can alter the distribution of relative prices and the approximation coefficients; extrapolating a zero-inflation linearization to sustained high inflation can be especially misleading.

Real wage stickiness, imported input prices, tax changes and energy shocks can shift inflation independently of domestic demand. A regression omitting these changes may estimate an apparent Phillips slope that is neither a stable causal effect nor the Calvo parameter. A rigorous application compares the microdata on repricing with measured costs, expectation surveys, and alternative dynamic models.
