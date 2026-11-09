---
slug: business-cycle-moments
title: "Business-cycle moments: volatility, co-movement and model comparison"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2004, 2011]
---

# Business-cycle moments: volatility, co-movement and model comparison

## 1. Why measure business cycles with moments?

A quantitative macro model predicts time series, not just a single slope. **Business-cycle moments** summarize the fluctuations and co-movements of output, consumption, investment, employment, prices and interest rates at business-cycle horizons. Common statistics include volatility (standard deviation), relative volatility, contemporaneous correlation, serial autocorrelation and lead–lag cross-correlation. A model that matches a mean growth rate may still badly miss how investment and employment move through recessions and recoveries.

Kydland and Prescott's quantitative equilibrium approach and Prescott's 1986 methodological discussion made comparison with selected cyclical moments influential. Sims's structural time-series work offered other ways to describe and identify dynamic responses. Matching moments is a disciplined diagnostic, not a unique causal identification result: unrelated structural models can generate similar variances and correlations.

## 2. Basic statistical definitions

For an observed detrended series $x_1,\ldots,x_T$, the sample mean and unbiased sample variance are

$$
\bar x=T^{-1}\sum_{t=1}^T x_t,\qquad
s_x^2=\frac{1}{T-1}\sum_{t=1}^T(x_t-\bar x)^2.
$$

The sample standard deviation $s_x$ is expressed in the units of the underlying cyclical series. For log deviations multiplied by 100, it has approximate percentage-point units; for untransformed levels of GDP, it has currency units and cannot be compared across countries or scaling conventions without adjustment. A relative volatility statistic is $s_c/s_y$ for consumption relative to output, or $s_i/s_y$ for investment.

Given matched observations $x_t,y_t$, sample correlation is

$$
r_{xy}=\frac{\sum_t(x_t-\bar x)(y_t-\bar y)}{\sqrt{\sum_t(x_t-\bar x)^2\sum_t(y_t-\bar y)^2}}.
$$

Correlation describes linear co-movement; it is invariant to positive rescaling but not to arbitrary filtering, lead–lag shifts or conditioning on regimes. A correlation near 1 does not prove that one variable causes the other.

## 3. Worked volatility and correlation dataset

Take the constructed output gap series $y=(-2,-1,0,1,2,0)$. Its mean is zero; squared deviations sum to $4+1+0+1+4+0=10$. With $T=6$, sample variance is $10/5=2$ and sample standard deviation is $\sqrt2\approx1.414$. Let investment deviations be $i=2y$. Then $s_i=2\sqrt2\approx2.828$, relative investment volatility $s_i/s_y=2$, and correlation $r_{iy}=1$. These are identities induced by the invented data, not stylized empirical facts about a particular economy.

Suppose a model instead generates $i=y/2$ on the same output path. It has investment relative volatility .5, yet still has correlation 1. The model matches perfect positive co-movement but misses the amplitude by a factor of four relative to the original investment series. Conversely, a model can fit volatility while producing the wrong contemporaneous sign of correlation. Fit should therefore be assessed across a declared vector of moments rather than a single impressive statistic.

## 4. Serial persistence and dynamic structure

For a stationary AR(1) process $x_t=\rho x_{t-1}+\varepsilon_t$ with white-noise variance $\sigma_\varepsilon^2$ and $|\rho|<1$, taking unconditional variance gives

$$
\operatorname{Var}(x_t)=\rho^2\operatorname{Var}(x_{t-1})+\sigma_\varepsilon^2
\ \Longrightarrow\ \operatorname{Var}(x)=\frac{\sigma_\varepsilon^2}{1-\rho^2}.
$$

The theoretical lag-$h$ autocorrelation is $\rho^h$. If $\rho=.8$ and innovation standard deviation is .6, stationary variance is $.36/(1-.64)=1$; lag-two correlation is $.8^2=.64$. A different model with the same unconditional variance but $\rho=.2$ is much less persistent. Variance matching alone would fail to distinguish them.

Sampling and filtering matter. The common sample lag-one autocorrelation estimator, $\sum_{t=2}^T(x_t-\bar x)(x_{t-1}-\bar x)/\sum_{t=1}^T(x_t-\bar x)^2$, can be biased in small samples. Overlapping growth rates induce mechanical serial correlation. Seasonal adjustment, trend removal and real-time revisions can produce visible changes in estimated moments even before any economic theory is invoked.

## 5. A moment-matching criterion

Let $m_{data}$ be a vector of target moments, such as $s_y$, $s_i/s_y$, $\operatorname{Corr}(c,y)$ and first-order output autocorrelation; let $m_{model}(\theta)$ denote the corresponding simulated or analytic model moments. A simple diagnostic is

$$
Q(\theta)=[m_{model}(\theta)-m_{data}]'W[m_{model}(\theta)-m_{data}],
$$

with positive-definite weighting matrix $W$. Choosing $W=I$ treats the moments' numerical units as directly comparable, which may be inappropriate. A statistically motivated weight uses inverse estimated sampling covariance, but estimation error, weak identification and simulation noise still need attention. A low $Q$ is not proof that the structural parameter vector is unique or the causal mechanism is correct.

**Toy fit.** Target moments are $(1,2)$, model moments $(1.2,1.5)$ and $W=I$. Then $Q=(.2)^2+(-.5)^2=.29$. If the second moment is judged four times as important using $W=\operatorname{diag}(1,4)$, $Q=.04+4(.25)=1.04$. A comparison must report the weighting choice and whether the model was calibrated to the same moments being used to judge it.

## 6. Identification and uncertainty

Sample moments have sampling uncertainty, especially with persistent macro series and short histories of policy regimes. Simulation-based standard errors are distinct from data sampling errors. Analysts should use consistent filters, simulate a large enough sample or report Monte Carlo uncertainty, and reserve some moments for out-of-sample evaluation. When an RBC calibration matches investment volatility but not hours, the miss is evidence about restrictions imposed jointly by preferences, shock variance and measurement—not a verdict on the truth of one primitive in isolation.

Data transformations should be stated precisely: quarterly real output per person versus levels, log-difference growth versus HP-filtered log levels, employment rates versus hours per worker, and annualized versus nonannualized inflation. These choices affect interpretation and reproducibility. Policy-regime changes can invalidate estimates of moments assumed stationary over the full sample. Structural breaks and cross-country comparability deserve explicit checks.

## 7. Exercises with solutions

**A. Sample variance.** For $x=(-1,0,1)$, find the unbiased variance. **Solution:** mean 0, squared deviations sum 2; divide by $3-1$ to get 1.

**B. Scaling.** If all simulated output deviations are doubled, how do variance and standard deviation change? **Solution:** variance multiplies by four; standard deviation doubles.

**C. AR persistence.** With $\rho=.6$ and shock variance $.64$, find stationary variance and lag-two autocorrelation. **Solution:** variance $.64/(1-.36)=1$, lag-two autocorrelation $.36$.

**D. Weighting.** Target $(1,2)$ and model $(1.2,1.5)$: with $W=I$, find $Q$. **Solution:** $.04+.25=.29$.

## 8. Lead–lag correlations and uncertainty

A lagged cross-correlation between output $y_t$ and investment $i_{t+h}$ can help characterize timing. By convention, define $\rho_{yi}(h)=\operatorname{Corr}(y_t,i_{t+h})$: positive $h$ asks whether current output co-moves with *future* investment. Studies must state this sign convention explicitly, because some software packages label the same correlation with the opposite lag. A positive correlation at $h=1$ is still not evidence that output causes investment; both series may respond to a persistent third shock.

For a stationary process, moment estimates become more precise only as the effective sample of sufficiently independent cyclical events grows. Quarterly data from one decade can include many observations but few independent recessions. Naively applying independent-observation standard errors can dramatically exaggerate precision in persistent series. Block bootstrap procedures or properly specified asymptotic long-run covariance estimates may improve inference, provided stationarity and sample length are adequate.

A clear model comparison should publish the original transformation code, the sample dates, any revision vintage, simulation seed, simulation length and confidence intervals. When a moment target was used to choose parameters, it should not be counted as a completely independent out-of-sample validation of the model.

## 9. Sources, reproducibility and cross-links

- [Kydland and Prescott (1982)](https://doi.org/10.2307/1913386): influential simulated-model comparisons with cycle variances and covariances.
- [Prescott (1986)](https://www.minneapolisfed.org/research/staff-reports/theory-ahead-of-business-cycle-measurement): model-data matching methodology and its claims.
- [Sims (1980), *Macroeconomics and Reality*](https://doi.org/10.2307/1912017): dynamic macro data analysis and structural interpretation.

Continue to [real business cycles](real-business-cycles.md), [calibrated DSGE](calibrated-dsge.md), [forecast error variance decomposition](forecast-error-variance-decomposition.md), [structural VARs](structural-vars.md) and the [2004 Nobel chapter](../chapters/2004.md). All sample data here are fabricated. Detrending sensitivity, sample uncertainty and original replication have not been independently established. **Status: substantive teaching revision, unreviewed.**
