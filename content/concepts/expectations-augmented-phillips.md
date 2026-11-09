---
slug: expectations-augmented-phillips
title: "Expectations-augmented Phillips curve: wage setting and inflation"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2006, 1995]
---

# Expectations-augmented Phillips curve: wage setting and inflation

## 1. Meaning and historical development

An **expectations-augmented Phillips curve** relates current inflation to inflation expected during wage and price setting, the degree of demand or labor-market pressure, and supply disturbances. Edmund Phelps (1967) and Milton Friedman (1968) argued against interpreting a historically negative inflation–unemployment correlation as an exploitable permanent trade-off. Their reasoning is not the claim that unemployment never affects inflation; it is that workers and firms adjust nominal bargains when the inflation regime changes. Later New Keynesian Phillips curves derive forward-looking pricing from staggered nominal adjustment, a distinct set of microeconomic assumptions.

A convenient teaching form is

$$
\pi_t=\pi_t^e-\alpha(u_t-u_t^n)+s_t,\qquad \alpha>0.
$$

Here $\pi_t$ and $\pi_t^e$ are actual and contract-relevant expected inflation (percentage points over the same horizon); $u_t$ and $u_t^n$ are unemployment and a model-dependent benchmark (percentage points); $s_t$ is a cost-push disturbance. The equation is not a policy rule or a stable causal estimate. Its empirical interpretation requires controlling for expected inflation, shifts in $u_t^n$, labor-market composition, and supply shocks.

## 2. Deriving a price–wage representation

To understand the signs, let nominal wage growth satisfy $\Delta w_t=\pi_t^e+g-\alpha(u_t-u_t^n)$, where $g$ is productivity growth embedded in bargaining. Suppose firms set price inflation approximately equal to nominal unit labor-cost growth plus a markup shock: $\pi_t=\Delta w_t-g+s_t$. Substituting gives

$$
\pi_t=\pi_t^e-\alpha(u_t-u_t^n)+s_t.
$$

The cancellation of $g$ reflects the simplified assumption that productivity growth is accurately anticipated and passed through. In reality, wage-setting institutions, markups, labor shares and productivity shocks vary, and prices are not universally proportional to current unit costs. This derivation is a pedagogical accounting bridge, not a literal reproduction of Phelps's original paper or a structural estimate.

At $u_t=u_t^n$ and $s_t=0$, inflation equals expected inflation. If unemployment is 1.5 points below the benchmark and $\alpha=.4$, inflation exceeds expectations by $0.6$ points. With $\pi^e=2.0$, observed inflation is $2.6$. If a simultaneous adverse supply shock adds $s=1.2$, inflation instead becomes $3.8$ without a change in the labor-market gap. This distinction is crucial: high inflation need not reveal excess demand.

## 3. The long-run restriction and expectations adjustment

If the policy regime generates accurate long-run expectations so that $\pi=\pi^e$ on average and $s=0$ on average, the teaching curve implies $u=u^n$. Thus a permanently higher *anticipated* inflation rate does not lower long-run unemployment in this model. Nothing here says the natural rate is unchanging, known to policymakers, independent of monetary institutions, or socially optimal. It is a benchmark produced by the assumed model and potentially influenced by search frictions, wage bargaining, institutions and demographics.

An adaptive updating law can make inflation accelerate when unemployment is persistently below the benchmark:

$$
\pi_{t+1}^e=\pi_t^e+\lambda(\pi_t-\pi_t^e),\quad 0<\lambda\le1.
$$

If the unemployment gap and $s_t$ remain constant, the error $\pi_t-\pi_t^e$ is constant and expected inflation rises by $\lambda[\alpha(u^n-u)+s]$ each period. Such a mechanically predictable repeated error is not an exact rational-expectations equilibrium if agents already know the permanent regime and correct forecasting law. The acceleration result is conditional on an adaptive-learning specification and persistent pressure.

## 4. Forward-looking alternative and identification

A modern New Keynesian pricing equation often reads

$$
\pi_t=\beta E_t\pi_{t+1}+\kappa x_t+u_t^{cost},
$$

where $x_t$ is a model-specific output or real-marginal-cost gap. It is not algebraically equivalent to the older unemployment representation without additional relationships and timing assumptions. Forward-looking inflation can depend strongly on expectations of future policy, and observed disinflation can be costly when prices and wages adjust slowly. Markup shocks create trade-offs between inflation and activity stabilization even in a rational-expectations equilibrium.

Empirically, one must select measures of expectations: household surveys, professional forecasts, financial breakevens and econometric proxies contain different risk premia, measurement noise and information sets. Regressing inflation on unemployment alone confounds expectations and supply shocks. Instrumental variables may address some simultaneity but require credible instruments. Estimates of slope $\alpha$ or $\kappa$ are sensitive to sample, slack measures and policy regime; inflation may change composition across imported goods, rents and services.

## 5. Policy interpretation and a disinflation example

Suppose actual inflation initially equals expectations at 6%, with zero shock and $u=u^n$. A surprise policy contraction raises unemployment by 2 points and $\alpha=.5$; inflation becomes 5% while expectations remain 6%. That one-period calculation does not predict a permanent 1-point reduction. To lower expected inflation durably, the policy needs a credible trajectory of demand, contracts and beliefs. If an adverse oil-price shock adds 1 percentage point, the same unemployment gap yields observed inflation of 6%, despite the contraction.

The policy problem is therefore not as simple as choosing an unemployment rate from a fixed menu. Central bankers cannot generally observe the true natural rate, cannot identify the curve from one episode, and must weigh distributional damage from lost work against inflation costs. Shifts in wage indexation, bargaining power and import prices change the curve itself. Policy credibility can affect expectations but does not erase every nominal and real rigidity.

## 6. Exercises with full solutions

**A. Unemployment gap.** With $\pi^e=3$, $u^n=5$, $u=7$, $\alpha=.35$ and $s=.2$, compute inflation. **Solution:** $\pi=3-.35(2)+.2=2.5$ percentage points.

**B. Supply shock.** Keep $u=u^n$ and $\pi^e=2.5$. What does a shock $s=1.1$ imply? **Solution:** $\pi=3.6$, so observed high inflation alone cannot establish excess demand.

**C. Updating.** If the inflation surprise is .8 and $\lambda=.5$, what is next period's forecast revision? **Solution:** $.5(.8)=.4$ percentage points, assuming the adaptive rule.

**D. Long run.** In the absence of average cost shocks, why can the model not deliver unemployment 1 point below $u^n$ forever with rational correct forecasts? **Solution:** It would require persistent positive forecast errors $\alpha$, contradicting the forecast restriction, unless another element of the model changes.

## 8. From inflation errors to unemployment inference

Rearranging the basic Phillips relation yields an inferred unemployment gap

$$
u_t-u_t^n=\frac{\pi_t^e+s_t-\pi_t}{\alpha}.
$$

With expected inflation 2.0%, actual inflation 2.6%, no shock and $\alpha=.4$, the inferred gap is $-1.5$ percentage points. But if there was an omitted cost shock $s=.4$, the gap instead equals $-.5$, a large difference. Estimated NAIRU series are therefore sensitive to the cost-shock specification and the observed-vs-expected inflation gap. A small estimated $\alpha$ can amplify measurement errors in both inflation and expectations.

There are also competing theories of labor-market pressure. The vacancy-to-unemployment ratio measures recruitment intensity, while unemployment itself depends on employment–unemployment transitions and labor-force participation. A seemingly flatter Phillips relation can reflect a worse slack measure rather than the disappearance of price pressure. A rigorous empirical design should compare alternative slack indicators, expectations horizons, break dates and inflation components.

Finally, welfare cannot be read from the regression slope alone. Short-run wage gains, price stability, unemployment spells and unequal inflation exposure enter household welfare differently. The theoretical curve is an equilibrium restriction under stated assumptions, not a comprehensive social objective function.

## 7. Sources, boundaries and cross-references

- [Phelps (1967), *Phillips Curves, Expectations of Inflation and Optimal Unemployment over Time*](https://doi.org/10.2307/2552025): seminal expectation and unemployment analysis; original bibliographic record and scholarly copy checked.
- [Friedman (1968), *The Role of Monetary Policy*](https://www.aeaweb.org/aer/top20/58.1.1-17.pdf): independently influential natural-rate argument; original publication attribution, not an identical formal model.
- [Blanchard and Galí (2007), real wage rigidities](https://www.nber.org/papers/w11806): later New Keynesian stabilization trade-offs.

See [natural unemployment](natural-rate-unemployment.md), [Phillips acceleration](phillips-curve-acceleration.md), [disinflation sacrifice ratio](disinflation-sacrifice-ratio.md), [New Keynesian Phillips curve](new-keynesian-phillips.md) and [2006 Phelps chapter](../chapters/2006.md). Examples are synthetic; no curve has been estimated or independently peer-reviewed for this article. **Status: substantive teaching revision, unreviewed.**
