---
slug: cointegration
title: "Cointegration: a stationary long-run relation among nonstationary series"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011]
---

# Cointegration: a stationary long-run relation among nonstationary series

**Definition.** Two or more time series can each have a unit root yet possess a linear combination that is stationary. This is *cointegration*. It permits common stochastic trends and a long-run equilibrium relation without requiring each level to return individually to a fixed average. Cointegration is a statistical property under explicit integration assumptions; it is not proof of an economic law or causal interaction.

## 1. A constructive derivation

Let $x_t=x_{t-1}+u_t$, where $u_t$ is a stationary innovation with nonzero long-run variance. Thus $x_t$ is integrated of order one, denoted $I(1)$, under the maintained assumptions. Now suppose $y_t=2x_t+v_t$, where $v_t$ is stationary and $I(0)$. Both $x_t$ and $y_t$ are generally $I(1)$, but

$$
y_t-2x_t=v_t\sim I(0).
$$

With the vector $z_t=(y_t,x_t)'$, the cointegrating vector can be written $\beta=(1,-2)'$, satisfying $\beta'z_t=v_t$. Scaling the vector by any nonzero constant does not change the stationary span. Consequently a normalizing restriction such as fixing the coefficient on $y_t$ to one is a convention, not a separately identified economic effect.

The same two nonstationary variables need not be cointegrated. If $y_t=\sum_{s\le t}v_s$ is an independent random walk unrelated to $x_t$, then for any nonzero linear combination $ay_t+bx_t$, the innovation variance remains positive under independent trends. Neither trend cancels: the proposed combination is also $I(1)$. Two graphs moving upward over the same decades therefore give no mathematical assurance of cointegration.

## 2. Cointegration and correction of disequilibrium

The Engle–Granger representation theorem connects cointegration under suitable regularity conditions to an error-correction representation. A simple bivariate form is

$$
\Delta y_t=\lambda(y_{t-1}-2x_{t-1})+\delta\Delta x_t+e_t,\qquad\lambda<0.
$$

If $y$ is above $2x$, the residual $y_{t-1}-2x_{t-1}$ is positive; negative $\lambda$ then reduces subsequent growth in $y$, holding the other terms constant. This corrects deviations *conditional on the specification*; adjustment can occur in $x$, in $y$, or in both. A long-run relation does not force a particular series to bear the burden of adjustment.

**Constructed calculation.** Set $x_{t-1}=10$ and $y_{t-1}=23$, so disequilibrium is $23-2(10)=3$. With $\lambda=-0.25$ and $\Delta x_t=0$, predicted $\Delta y_t=-0.75$. The next disequilibrium becomes $22.25-20=2.25$. In the deterministic simplification, the gap retains 75% of its previous magnitude each period. If the coefficient were positive, the gap would diverge rather than correct; that would undermine the stable interpretation.

## 3. Estimating and testing a long-run relation

An Engle–Granger two-step procedure begins by checking the integration properties of the candidate series. Regress one level on the other with appropriate deterministic terms, construct residuals, and use cointegration-specific residual unit-root critical values. **Ordinary Dickey–Fuller critical values are generally inappropriate for residuals obtained from an estimated cointegrating regression.** The distribution changes because the hypothesized relation was estimated first. The method is most straightforward for a single hypothesized relation and can be sensitive to normalization, deterministic trends and finite samples. A system approach using Johansen's procedure handles multiple cointegrating vectors; see [cointegration rank](cointegration-rank.md).

A large level-regression $R^2$ alone is not validation, because independent stochastic trends can exhibit spuriously impressive fits. The [spurious-regression article](spurious-regression.md) explains the problem. Cointegration should be combined with economic reasoning for the variables and the stochastic-trend structure. Wage–productivity, consumption–income, or related asset prices are candidate contexts, not automatic demonstrations.

## 4. Disturbances, breaks and noncausal interpretation

A maintained cointegrating relation may change under technological shifts, taxation, policy regimes or measurement redesign. Structural breaks can cause conventional tests to miss a relation or to spuriously identify one, depending on the circumstances. Mixing nominal levels with deflated real series without accounting for common price trends can generate interpretive errors. Measurement error affects the estimated equilibrium and speed of adjustment. Some variables are near-integrated or trend-stationary rather than exact $I(1)$ processes; distinguish the conceptual model from uncertain empirical integration classifications.

Cointegration also does not prove that one variable causes another. The long-run restriction $y_t-2x_t$ may arise from an omitted common stochastic trend or accounting identity, and a simultaneous economic system may have feedback in both directions. Short-run [Granger causality](granger-causality.md) concerns predictive content, which is different again from structural causal identification. An econometric article should state whether its intended claim is about predictive restrictions, equilibrium accounting, or policy causation, and provide evidence suited to that claim.

## 5. A second worked counterexample

Suppose observations from two independent random walks happen to produce a sample regression $\widehat y=1.8x$ with $R^2=0.92$. If the residual series drifts rather than fluctuating around a stable distribution, the numerical fit does not give a stationary equilibrium error. If both series are differenced, their growth rates may be uncorrelated. This hypothetical example demonstrates why the combination's integration order matters more than visual similarity of level plots.

In contrast, let $y_t=5+2x_t+v_t$ with $v_t=0.6v_{t-1}+\eta_t$. The residual $y_t-5-2x_t$ is stationary, because $|0.6|<1$. If a residual starts at 5 and no new shock occurs, its next value is 3, then 1.8. The constant 5 belongs in the cointegration relation: omitting an intercept changes the tested proposition.

## 6. Solved problems

**A.** Given $y_t=3x_t+w_t$, where $x_t$ is $I(1)$ and $w_t$ is stationary, find a normalized cointegration vector. **Solution:** $(1,-3)'$, since $y_t-3x_t=w_t$.

**B.** If $e_{t-1}=4$, $\lambda=-0.2$ and other terms are zero, predict the correction. **Solution:** $\Delta y_t=-0.8$. The remaining gap is 3.2 if $x$ does not move and the only equation updates $y$.

**C.** Does rejecting a unit root in the cointegration residual establish that the two levels have a causal relation? **Solution:** No. The result concerns stochastic comovement conditional on model choice and testing assumptions, not an intervention on either variable.

## Additional interpretation: common trend is not common economic cause

It is tempting to call a stationary long-run residual proof that two sectors or countries obey a stable behavioral equilibrium. But a cointegrating relationship can emerge from shared accounting definitions, common prices used as deflators, or other transformations without a causal demand response. In the constructed $y_t=2x_t+v_t$ system, $y$ inherits $x$'s stochastic trend by definition. If an intervention changes the measurement rule or the relation between the two variables, the historical coefficient 2 need not remain valid. This is a time-series version of the policy-invariance problem.

**Further synthetic exercise.** Let $v_t=0.8v_{t-1}+\eta_t$ with innovations of variance 1 and let $x_t$ be a unit-variance random walk. The stationary residual $y_t-2x_t=v_t$ has unconditional variance $1/(1-0.8^2)=25/9\approx2.7778$, provided the standard stationary conditions apply. The levels $x$ and $y$ still have variances that grow with the sample horizon because they share a stochastic trend. Thus stationarity of a particular difference must not be confused with stationarity of the component levels.

To challenge the relation, investigate a break in $\theta$, changing trend behavior, deterministic components and alternate sample windows. Rank stability is a first diagnostic, not the last one. A researcher should state whether the interest lies in forecasting, structural equilibrium or balance-sheet consistency, then select testing and identification evidence appropriate to that scientific claim.

## Sources and cross-references

[Engle and Granger (1987)](https://doi.org/10.2307/1913236) provide the canonical representation and testing framework; [Johansen (1988)](https://doi.org/10.1016/0165-1889(88)90041-3) develops the multivariate likelihood rank framework. Read [unit roots](unit-root.md), [error-correction models](error-correction-model.md), [spurious regression](spurious-regression.md), and the [2003 Nobel chapter](../chapters/2003.md). The examples are synthetic and exclude any claim to have replicated original empirical time-series findings.
