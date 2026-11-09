---
slug: phillips-curve-acceleration
title: "Phillips-curve acceleration and adaptive expectations"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2006, 1995]
---

# Phillips-curve acceleration and adaptive expectations

## 1. The distinction between levels and changes

**Phillips-curve acceleration** refers to a conditional prediction: in certain expectations-augmented inflation models, keeping labor-market pressure persistently stronger than its sustainable benchmark can cause the *rate of inflation* to keep rising, rather than simply staying high. A positive inflation rate is a continuing increase in prices; accelerating inflation means that the inflation rate itself increases from one period to the next. A movement from 2% to 3% inflation is an acceleration; a constant 3% inflation rate is not.

This reasoning was essential to Phelps's and Friedman's challenges to the notion of a permanent unemployment–inflation trade-off. It is not an unrestricted law linking any low unemployment observation to runaway inflation. The result depends on how forecasts adjust, how labor-market slack affects pricing and how supply disturbances evolve.

## 2. Derivation with adaptive updating

Consider the expectations-augmented relation

$$
\pi_t=\pi_t^e+\alpha d_t+s_t,\quad d_t=u_t^n-u_t,
$$

where $d_t>0$ represents unemployment below the benchmark. Assume adaptive expectations:

$$
\pi_{t+1}^e=\pi_t^e+\lambda(\pi_t-\pi_t^e),\quad 0<\lambda\le1.
$$

If $d_t=d$ and $s_t=s$ at every date, the surprise relative to the adaptive forecast equals $q=\alpha d+s$. Therefore

$$
\pi_{t+1}^e-\pi_t^e=\lambda q,
\qquad \pi_{t+1}-\pi_t=\lambda q.
$$

For $\lambda=1$ the rule collapses to lagged realized inflation and the relation becomes $\pi_t-\pi_{t-1}=\alpha d_t+s_t$ (when index timing is consistent). With slower adaptation, the acceleration under a sustained constant unemployment gap is scaled by $\lambda$. A more general model would include anchored long-run expectations, state-dependent updating or learning from policy announcements.

**Numerical path.** Let $\pi_0^e=2$, $d=2$, $\alpha=.5$, $s=0$ and $\lambda=.6$. Then $q=1$: realized inflation is $\pi_0=3$; expectations for period 1 become 2.6 and realized inflation is 3.6; for period 2 expectations are 3.2 and inflation is 4.2. Inflation accelerates by 0.6 percentage points per period. Price levels rise ever faster, but none of these numbers is a measured historical episode.

## 3. Why rational expectations change the conclusion

A policy that keeps $d>0$ permanently under a *known* equilibrium rule cannot systematically surprise rational agents by the same amount each period. If households and firms learn the rule, their forecasts incorporate its inflation implications. Under the simplified model, consistency of $\pi=\pi^e$ with $s=0$ requires $d=0$. A repeated inflation surprise therefore indicates either that the adaptive specification is being imposed, that the process is genuinely changing or that some expectations/information assumption has failed.

It is a mistake to infer that rational expectations guarantee inflation stability. RE restricts forecasts conditional on a model and information set, not the monetary authority's behavior or the equilibrium inflation rate. Determinacy, monetary and fiscal rules, shocks and price-setting frictions matter. In an economy with persistent cost shocks, observed acceleration can occur even with weak demand; in an anchored-expectations economy, a temporary tight labor market need not cause a sustained upward trend.

## 4. Learning dynamics and the coefficient on lagged inflation

Write a hybrid empirical representation $\pi_t=\gamma\pi_{t-1}+(1-\gamma)E_t\pi_{t+1}+\kappa x_t+s_t$. Here the coefficient $\gamma$ captures part of inflation persistence, but it should not automatically be interpreted as the literal share of agents who are adaptive forecasters. Wage indexation, price duration, inventory adjustment and omitted shocks can generate lag dependence. The coefficient can vary across historical policy regimes.

An elementary adaptive equation can also be expressed as a distributed lag:

$$
\pi_t^e=\lambda\pi_{t-1}+(1-\lambda)\pi_{t-1}^e.
$$

Iterating backward (and imposing a bounded initial-condition term) yields $\pi_t^e=\lambda\sum_{j=1}^{\infty}(1-\lambda)^{j-1}\pi_{t-j}$. Recent inflation receives the most weight, and weights sum to one. This representation is useful for understanding slow disinflation in a mechanical learning model, but it is not proof that survey expectations use these exact weights.

## 5. A change in the unemployment gap

The formula $\Delta\pi=\lambda(\alpha d+s)$ assumed $d$ and $s$ constant. When they change,

$$
\pi_{t+1}-\pi_t=
\lambda(\alpha d_t+s_t)+\alpha(d_{t+1}-d_t)+(s_{t+1}-s_t).
$$

The first term is the inherited forecast revision; the others reflect new slack and supply conditions. This identity explains why period-by-period acceleration cannot be read directly from the unemployment gap without considering changes in shocks and expectations. For example, a sudden improvement in supply can lower inflation even if unemployment stays below the estimated benchmark.

Policy can also alter the benchmark $u_t^n$ through hysteresis, matching frictions and demographics. A fixed measured unemployment rate may correspond to varying underlying labor-market tightness. The threshold for acceleration is therefore uncertain and subject to historical change.

## 6. Evidence and interpretation

Empirical testing requires a long, consistently defined inflation series, an expectations measure, a credible slack measure and controls for external prices and markup shocks. Regressions of inflation changes on unemployment gaps may be unstable in samples with anchored expectations or atypical shocks. Central-bank credibility, globalization, energy prices and changing wage contracts can all matter. A trend break in observed inflation is not by itself evidence that adaptive updating or a particular natural rate is correct.

The 1970s inflation experience motivated the analysis, but isolating a causal unemployment–inflation mechanism requires stronger identification than chronological coincidence. Comparative disinflation episodes should distinguish anticipated policy, unexpected contractions, exchange-rate movements and fiscal changes. The acceleration hypothesis is a restricted prediction, not a complete theory of stagflation or inflation targeting.

## 7. Solved problems and conceptual checks

**A. Inflation path.** Given $\lambda=.5$, $\alpha=.4$, $d=2$, $s=0$ and $\pi_0^e=2$, find $\pi_0$ and $\pi_1$. **Solution:** $q=.8$, $\pi_0=2.8$, next expected rate $2+.5(.8)=2.4$, hence $\pi_1=3.2$.

**B. Supply shock reversal.** If $d=1$, $\alpha=.5$, and persistent $s=-.7$, what is the steady period-to-period change under $\lambda=.6$? **Solution:** $q=.5-.7=-.2$, so inflation declines by $.6(.2)=.12$ points per period.

**C. Difference identity.** Suppose $\alpha=.4$, $d_t=2$, $d_{t+1}=1$, $s_t=s_{t+1}=0$, and $\lambda=.5$. Calculate $\pi_{t+1}-\pi_t$. **Solution:** $.5(.4)(2)+.4(1-2)=.4-.4=0$.

**D. Theoretical boundary.** Can a fully anticipated permanent unemployment gap continuously create rational forecast errors in a correctly specified stationary model? **Solution:** Not under the stated rational-expectations consistency restriction; the adaptive-forecast interpretation and the RE equilibrium restriction differ.

## 8. Anchoring as an alternative forecasting mechanism

Adaptive extrapolation is not the only possible expectation law. Suppose agents partly anchor on a credible long-run target $\pi^*$, with $\pi_t^e=(1-\omega)\pi^*+\omega\pi_{t-1}$ for $0\le\omega<1$. With constant unemployment pressure $q=\alpha d+s$, the inflation equation becomes

$$
\pi_t=(1-\omega)\pi^*+\omega\pi_{t-1}+q.
$$

Its stationary inflation rate, if it converges, is $\pi^{ss}=\pi^*+q/(1-\omega)$. Inflation reaches a higher *level* rather than accelerating without bound. This is a mechanical forecasting model with target anchoring, not a fully worked rational-expectations equilibrium. With $\omega=.5$, $\pi^*=2$ and $q=.5$, long-run inflation is 3%; starting at 2%, the sequence is 2.5, 2.75 and 2.875, approaching 3.

The comparison shows why 'low unemployment causes acceleration' is too strong without stating the expectation law. Inflation persistence, long-term anchoring, target credibility and shocks can change the dynamic response. Empirical work that treats survey expectations as observed must still account for heterogeneous horizons and reporting error. A historical decline in measured inflation persistence can reflect changing monetary institutions or changing shock composition rather than a permanent technological change.

## 9. Source mapping and connections

- [Phelps (1967)](https://doi.org/10.2307/2552025): early expectations-dependent inflation/unemployment analysis.
- [Friedman (1968)](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf): natural-rate and delayed-adjustment argument.
- [Lucas (1976)](https://doi.org/10.1016/S0167-2231(76)80003-6): empirical curve stability under changed policy is not automatic.

Continue with [expectations-augmented Phillips curve](expectations-augmented-phillips.md), [natural-rate unemployment](natural-rate-unemployment.md), [rational expectations](rational-expectations.md), [inflation bias](inflation-bias.md) and the [2006 prize chapter](../chapters/2006.md). The derived updating paths are teaching constructions, not estimates from a central-bank model. **Status: substantive teaching revision, unreviewed.**
