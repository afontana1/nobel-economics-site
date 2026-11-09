---
slug: conditional-variance-forecasting
title: "Conditional variance forecasting: multi-period risk and genuine forecast evaluation"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2013]
---

# Conditional variance forecasting: multi-period risk and genuine forecast evaluation

**Definition.** A conditional variance forecast is a statement about the expected squared innovation *given the information available at forecast origin*. It differs from realized squared returns, which are noisy observations, and from an unconditional long-run variance. Volatility forecasts help with risk measurement and some asset-pricing exercises, but they cannot be judged solely by how well an estimated model fits data already used to estimate its parameters.

## 1. Forecast targets and the information filtration

Suppose $y_{t+1}=\mu_{t+1|t}+\epsilon_{t+1}$, with $E_t[\epsilon_{t+1}]=0$ and $E_t[\epsilon_{t+1}^2]=h_{t+1|t}$. For a GARCH(1,1) process,

$$
h_{t+1|t}=\omega+\alpha\epsilon_t^2+\beta h_t,\qquad\rho=\alpha+\beta.
$$

If $\rho<1$, the conditional expected variance $k$ periods ahead has the closed form

$$
h_{t+k|t}=\bar h+\rho^{k-1}(h_{t+1|t}-\bar h),\qquad\bar h=\frac{\omega}{1-\rho}.
$$

This formula is for an expectation of a *future conditional variance*, not a realized future conditional variance that would depend on shocks not yet observed. For the cumulative surprise $S_{t,H}=\sum_{j=1}^H\epsilon_{t+j}$, a martingale-difference condition gives zero conditional cross-products across distinct dates, so its conditional variance is the sum of the projected future variances. With an autocorrelated return mean, aggregation must also account for dynamic covariance terms.

## 2. Worked forecasting path and aggregating horizons

Take synthetic numbers $\omega=0.1$, $\alpha=0.1$, $\beta=0.8$, $h_t=1.5$, and $\epsilon_t=2$. Then $h_{t+1|t}=0.1+0.1(4)+0.8(1.5)=1.7$. Because $\rho=0.9$ and $\bar h=1$, the following forecast variances are 1.63 and 1.567. The expected variance of the sum of the next three innovations is

$$
\operatorname{Var}_t(S_{t,3})=1.7+1.63+1.567=4.897.
$$

Its standard deviation is about 2.213. A shortcut $3\times1.7=5.1$ would assume tomorrow's high variance persists identically for all three periods. The shortcut happens to be close in this example but is not the model-implied forecast. If $\rho$ were near one, convergence would be slower. Different forecast horizons can therefore change model rankings.

**Second numerical calculation: how noisy is the proxy?** Suppose the model predicts variance $h=2$ and the realized centered surprise is $\epsilon=3$. The observed square is $9$, producing a squared-variance forecast error $(9-2)^2=49$. That large number does not prove the model was wrong: even if the *true* conditional variance is 2, a single square can be unusually high. For a conditionally Gaussian innovation with variance $h$, $\operatorname{Var}(\epsilon^2\mid\mathcal F)=2h^2$. At $h=2$, the proxy's conditional variance is 8. This is why evaluation needs many forecast dates and a properly defined loss.

## 3. QLIKE and predictive distributions

For strictly positive variance forecast $f$ and positive proxy $x$, a common quasi-likelihood-type variance score is $L(f,x)=x/f+\log f$ up to terms independent of $f$. Under suitable conditions, the expected loss is minimized by the conditional expectation of the proxy. Differentiating with respect to $f$:

$$
\frac{\partial}{\partial f}E_t[L(f,x)]= -\frac{E_t[x]}{f^2}+\frac1f,
$$

which equals zero at $f=E_t[x]$, with appropriate domain conditions. This elicits the conditional mean of the squared error. The result does *not* say that a single realized square is the true unobserved variance, nor that every model comparison enjoys invariance to measurement error. Absolute-error losses target a conditional median, a different object.

A parametric tail forecast additionally assumes a distribution for standardized innovations. For conditionally normal returns, a one-sided lower quantile is $\mu+z_p\sqrt h$. Heavy-tailed or skewed innovations change that quantile without necessarily changing $h$. Thus good squared-error forecasts need not imply calibrated risk limits; see [value at risk](value-at-risk.md).

## 4. Design a credible comparison

Choose one forecasting target, horizon, units and loss function before estimating models. Reserve an out-of-sample interval, roll or expand the estimation window without peeking ahead, refit only at prespecified dates, and produce timestamped $h_{t+j|t}$. Compare a GARCH benchmark, a historical-variance benchmark, and perhaps a richer asymmetric model. For non-overlapping daily forecasts, loss differences can be examined with familiar standard errors; for overlapping multi-step forecasts, serial covariance of the loss difference needs explicit treatment. The [Diebold–Mariano comparison](https://doi.org/10.1080/07350015.1995.10524599) formalizes forecast-loss differences under a broad class of conditions.

Assessment must address market closures, nontrading prices, forecast revision timing, realized-volatility measurement error, and selection of the evaluation period. A model optimized for normal trading days can fail during stress. Stress testing is not simply adding a high quantile to a Gaussian law. Report calibration by volatility state and potential distribution changes, not only a single mean loss.

## 5. Solved exercises

**A.** With $\bar h=1$, $\rho=0.8$, and $h_{t+1|t}=3$, find $h_{t+3|t}$. **Solution:** $1+0.8^2(3-1)=2.28$.

**B.** Two models forecast variances 1 and 4; the realized squared error is 2. Compute their QLIKE scores (ignoring proxy-only constants). **Solution:** $L(1,2)=2$, $L(4,2)=0.5+\log4\approx1.8863$. The higher variance prediction has the lower loss on this one observation, but that alone cannot establish superior long-run performance.

**C.** When can future covariances be omitted from a cumulative-return forecast? **Solution:** With martingale-difference innovations and the corresponding conditional orthogonality. Autocorrelated forecast errors or predictable components require a different aggregation formula.

## Further worked evaluation: loss rankings depend on target and horizon

Suppose a forecaster announces two candidate one-step variance predictions, $f_A=1$ and $f_B=3$, before an outcome with squared innovation $x=2$. Under squared-error variance loss, the scores are $(2-1)^2=1$ and $(2-3)^2=1$, so this particular observation yields a tie. Under QLIKE $L=x/f+\log f$, they are $2$ and $2/3+\log3\approx1.7653$. This example demonstrates that a comparison's answer depends on the economic and statistical objective; it does not establish that QLIKE always favors larger forecasts. Repeating the evaluation over many dates is necessary before ranking models.

For a log-return forecast, arithmetic aggregation can be delicate. Summed log returns have a direct log-price interpretation, while simple returns compound multiplicatively; treating both as linear sums introduces an approximation. If conditional means are time varying, the variance of a cumulative *forecast error* depends on whether future innovations are martingale differences under the full information filtration. Serially dependent structural shocks or forecast updates may break the simplifying covariance cancellation used in the teaching path.

A good study reports uncertainty around average out-of-sample loss differences. When forecasts at horizon $H>1$ overlap, the loss difference may exhibit serial correlation even if underlying one-step innovations are independent. A heteroskedasticity-and-autocorrelation-consistent variance estimator, correctly chosen bandwidth, or suitable resampling scheme may be needed. Finally, compare computational cost and forecast latency: a slight loss improvement can be irrelevant for real-time risk decisions if parameters require revised data unavailable at the decision deadline.

## Reproducibility checkpoint for a real forecasting study

Before comparing two variance models, publish a frozen table with forecast origin, available-data cutoff, target interval, point prediction, the realized proxy, and the loss value. Record whether forecasts were produced from expanding or moving windows, and whether parameter estimates were reinitialized after gaps. These details prevent leakage from revised closing prices or later macroeconomic data releases. A documented null benchmark such as a trailing moving variance is essential: a complex conditional model may fail to improve on a simple real-time forecast despite a better fit in the estimation window. The results should include performance in calm and stressed periods, with uncertainty attached to differences in average loss. Such a table permits another researcher to independently recompute each score rather than trusting a plot or one summary statistic.

## Sources and cross-links

The recursion follows [Bollerslev (1986)](https://doi.org/10.1016/0304-4076(86)90063-1); loss-difference inference draws on [Diebold and Mariano (1995)](https://doi.org/10.1080/07350015.1995.10524599). Related reference articles are [GARCH](garch-model.md), [ARCH-LM](arch-lm-test.md), [value at risk](value-at-risk.md), and the [2003 chapter](../chapters/2003.md). Every numerical value here is a classroom construction. A complete empirical verification would require a documented data feed and independently replicated rolling forecasts.
