---
slug: error-correction-model
title: "Error-correction models: short-run changes and long-run equilibrium"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011]
---

# Error-correction models: short-run changes and long-run equilibrium

**Definition.** An error-correction model (ECM) specifies how changes in economic variables respond to deviations from a maintained long-run relationship. A vector ECM (VECM) can be the natural representation of a cointegrated VAR. The phrase “correction” describes adjustment of a modeled stationary error, not proof that agents optimize toward a socially desirable equilibrium.

## 1. Derive the error-correction term rather than asserting it

For two $I(1)$ series with stationary equilibrium error $e_t=y_t-\theta x_t$, a simple equation for the change in $y$ is

$$
\Delta y_t=\lambda e_{t-1}+\delta\Delta x_t+u_t,\qquad e_{t-1}=y_{t-1}-\theta x_{t-1}.
$$

The coefficient $\lambda$ governs how $y$ responds to its inherited gap when other terms are fixed. If $\lambda<0$, $y$ falls when above the equilibrium relative to $x$ and rises when below. But stable correction requires a condition on the *full system*, because $x$ may move as well. If $\Delta x_t=0$ and $u_t=0$, then $e_t=(1+\lambda)e_{t-1}$; stability of this scalar adjustment requires $|1+\lambda|<1$, equivalently $-2<\lambda<0$. A negative value alone is not enough: $\lambda=-3$ causes explosive sign-flipping dynamics.

More generally, if $z_t$ contains several variables, a VECM takes the form

$$
\Delta z_t=\alpha\beta'z_{t-1}+\sum_{i=1}^{p-1}\Gamma_i\Delta z_{t-i}+c+u_t.
$$

The $n\times r$ matrix $\alpha$ contains adjustment coefficients and $\beta$ defines $r$ cointegrating combinations. Dynamics also depend on short-run lag terms, deterministic components and shocks. A single “speed of adjustment” percentage cannot describe an entire multivariate process without specifying the horizon and whose equation is being evaluated.

## 2. Worked correction with a demand relation

Suppose a synthetic long-run relation is $y_t=2x_t$ and the previous levels are $x_{t-1}=10$, $y_{t-1}=24$. The gap is 4. Take $\lambda=-0.25$, $\delta=0.5$, new $\Delta x_t=2$ and no residual shock. Then

$$
\Delta y_t=-0.25(4)+0.5(2)=0.
$$

The level $y$ stays 24 while $x$ rises to 12; hence $e_t=24-2(12)=0$. It would be wrong to say the correction is incomplete because $y$ did not fall. The changing long-run target moved upward and eliminated the discrepancy. This illustrates why dynamic models must evaluate the whole vector, not only the coefficient multiplying the lagged error.

**Second constructed case.** Keep $\Delta x_t=0$, gap 4 and set $\lambda=-0.5$. Then $\Delta y_t=-2$, leaving a gap of 2. Next period with no shock, $\Delta y=-1$, leaving 1. The gap decays geometrically by $0.5$ per period. The often-quoted “50% speed” describes the deterministic scalar gap in this simplified setting; with other short-run lags, adjustment need not be monotone.

## 3. Long-run equilibrium versus direction of causality

A common error is to interpret the error-correction coefficient as a treatment effect. If consumption responds to income disequilibrium, this need not imply an exogenous income increase will cause consumption to adjust at the same coefficient under a new tax or monetary regime. Simultaneity, expectations, adjustment in several equations and structural invariance matter. The representation theorem tells us that certain stochastic processes *admit* an ECM, not that one equation has been structurally identified for interventions.

One may test whether a row of $\alpha$ is zero. Under proper regularity conditions and an identified cointegrating space, a zero adjustment row can support **weak exogeneity for the long-run parameters**. This is narrower than saying the variable is exogenous for every causal or forecasting question. Consult [weak-exogeneity cointegration](weak-exogeneity-cointegration.md).

## 4. How an ECM should be estimated

Begin with theory and a credible integration-order diagnosis. If the series are all stationary, a dynamic model in levels may be more direct. If they are integrated but not cointegrated, imposing a stationary lagged level error can be spurious. With a proposed single relation, a residual-based two-step method offers one path; a system estimate can address multiple relations. Both require attention to deterministic terms, structural breaks and testing critical values. Check whether lagged differenced variables are required to remove residual serial dependence, and whether parameters are stable across financial crises or policy changes.

A cointegration vector estimated by a separate first-stage regression introduces parameter-estimation uncertainty and often a nonstandard asymptotic analysis; naively applying ordinary OLS standard errors to all stages may be misleading. Rank selection and identifying restrictions in a system have their own uncertainty. Out-of-sample comparisons must make genuine one-step or multi-step forecasts with data available at the origin, rather than reuse future estimates of the long-run relation.

## 5. Interpreting coefficients responsibly

A meaningful applied ECM reports the normalization of $\beta$, the adjustment signs, estimated confidence intervals, short-run lag coefficients, deterministic terms, integration tests, rank evidence, residual diagnostics and stability checks. It should state whether errors are measured in logs, levels or percentage points. The coefficient $\lambda=-0.25$ applied to log deviations gives an approximate proportional correction under the model; the same number on raw dollar levels is a different object. Care is especially necessary when data have changing base years or policy-defined breaks.

An equilibrium error need not be zero each period. The model allows transient shocks and a stationary distribution of deviations. A positive or negative gap is not automatically evidence of market inefficiency. Price and quantity variables may adjust at different speeds, and a policy change can move the target itself. A credible interpretation provides an institutional story for who changes which decision and why.

## 6. Problem set and solutions

**A.** If $e_{t-1}=5$, $\lambda=-0.3$, $\Delta x_t=1$, $\delta=0.4$, find $\Delta y_t$ ignoring shocks. **Solution:** $-0.3(5)+0.4(1)=-1.1$.

**B.** For the scalar recursion $e_t=(1+\lambda)e_{t-1}$, assess $\lambda=-3$. **Solution:** Multiplier $-2$ has absolute value 2, so the disequilibrium alternates sign and grows; it is not stable correction despite the negative coefficient.

**C.** Does a significant estimated adjustment coefficient prove that interventions on $x$ have a known effect on $y$? **Solution:** No. It expresses conditional dynamic association under the system's maintained assumptions; causal policy effects require independent structural identification and stability arguments.

## Dynamic extension: a negative adjustment coefficient is not the whole story

Consider the scalar recursion $e_t=(1+\lambda)e_{t-1}$ arising when $x$ is fixed and other short-run terms vanish. With $\lambda=-1.5$, the multiplier is $-0.5$. An initial gap of 4 evolves to $-2$, then 1, then $-0.5$. This is stable but oscillatory adjustment; describing it as “150% of the disequilibrium corrected each period” is potentially confusing unless the overshoot is explained. In contrast, $\lambda=-0.25$ implies monotone convergence with factor $0.75$. The mathematical stability condition $-2<\lambda<0$ is more informative than the sign alone.

If a second equation adjusts as well, the relevant scalar gap dynamics depend on $\beta'\alpha$, not merely one component of $\alpha$. With $\beta=(1,-2)'$ and $\alpha=(-0.25,0.1)'$, the gap's simplified multiplier becomes $1+\beta'\alpha=1-0.25-0.2=0.55$. Therefore a gap of four shrinks to 2.2 under the specified zero-short-run-shock scenario. A researcher who interprets $-0.25$ alone would miss the contribution of $x$'s response.

In empirical applications, uncertainty in the estimated equilibrium vector is transmitted to the gap. Plot the fitted gap, inspect autocorrelation and break behavior, and repeat the estimation on independent sample windows. An ECM that fits historically can become unreliable after a tariff, financial reform or measurement-method change. Policy interpretation should identify which structural parameters could plausibly remain invariant across such interventions.

## Original sources and connected concepts

[Engle and Granger (1987)](https://doi.org/10.2307/1913236) introduced the canonical representation/estimation framework; [Johansen (1988)](https://doi.org/10.1016/0165-1889(88)90041-3) provides a multivariate likelihood approach. Follow [cointegration](cointegration.md), [cointegration rank](cointegration-rank.md), [unit roots](unit-root.md), and the [2003 prize chapter](../chapters/2003.md). All numerical dynamics here are hypothetical. Model regularity, original-paper theorem conditions and genuine empirical parameter estimates remain to be verified by specialists.
