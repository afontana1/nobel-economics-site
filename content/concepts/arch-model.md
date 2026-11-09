---
slug: arch-model
title: "ARCH models: conditional heteroskedasticity, inference and economic risk"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2013]
---

# ARCH models: conditional heteroskedasticity, inference and economic risk

**Definition and question.** An autoregressive conditional heteroskedasticity (ARCH) model describes the conditional dispersion of an innovation given information available before it occurs. It does not assert that a large change today *causes* tomorrow's financial crisis. The distinction between conditional variance and unconditional variance matters: a series can have an unchanging long-run variance but large, predictable fluctuations in its one-step uncertainty. Engle (1982) introduced this framework when studying the changing uncertainty surrounding United Kingdom inflation. Conditional mean and conditional variance are separate components of a forecasting model.

## 1. Information, timing and a model that actually implies volatility clustering

Write a return or an inflation surprise as $y_t=m_t+\epsilon_t$, where $m_t=E[y_t\mid\mathcal F_{t-1}]$ and the information set $\mathcal F_{t-1}$ contains observations through $t-1$. Set $\epsilon_t=\sqrt{h_t}z_t$ with $E[z_t\mid\mathcal F_{t-1}]=0$ and $E[z_t^2\mid\mathcal F_{t-1}]=1$. Under ARCH(1),

$$
h_t=\omega+\alpha\epsilon_{t-1}^2,\qquad \omega>0,\quad 0\leq\alpha<1.
$$

These restrictions ensure positive conditional variance and a finite unconditional second moment under the usual strictly stationary solution and regular innovation assumptions. Taking unconditional expectations gives $E[\epsilon_t^2]=E[h_t]=\omega+\alpha E[\epsilon_{t-1}^2]$. If the moments exist and are time invariant, then

$$
\operatorname{Var}(\epsilon_t)=\frac{\omega}{1-\alpha}.
$$

Yet $E[\epsilon_t\epsilon_{t-k}]=0$ for positive lags when the conditional mean is zero, so a correlogram of returns can look like white noise while squared returns reveal dependence. Squaring the conditional shock equation and rearranging yields $\epsilon_t^2=\omega+\alpha\epsilon_{t-1}^2+u_t$, where $u_t=\epsilon_t^2-h_t$ is a martingale difference. This is an autoregressive structure for squared surprises, not for signed surprises. A shock's *sign* plays no special role in the symmetric ARCH specification; negative financial news can require an asymmetric extension.

## 2. A first fully worked forecast

Take a **synthetic** inflation innovation series with $\omega=0.4$ variance units, $\alpha=0.6$, and yesterday's fitted residual $\epsilon_{t-1}=2$. Then $h_t=0.4+0.6(4)=2.8$ and conditional standard deviation $\sqrt{2.8}=1.6733$. Had yesterday's residual been $0$, the forecast would have been $0.4$ instead. The long-run variance implied by the model is $0.4/(1-0.6)=1$. The conditional forecast can greatly exceed the unconditional benchmark after a large surprise without a permanent increase in risk.

One additional step illustrates forecast uncertainty. The conditional expectation of the next squared innovation equals today's variance forecast. Hence, before seeing today's realization,

$$
E_t[h_{t+1}]=\omega+\alpha h_t=0.4+0.6(2.8)=2.08.
$$

The two-step conditional variance forecast is thus 2.08, not $0.4+0.6\epsilon_t^2$, because $\epsilon_t$ has not happened at forecast origin $t-1$. Repeating produces $E_{t-1}[h_{t+k}]=1+0.6^{k-1}(2.8-1)$ for $k\geq1$. Confusing the available-information date creates look-ahead bias even if the algebra is correct.

## 3. Likelihood and identification

Under a maintained conditionally Gaussian innovation density, the contribution to the log likelihood is $-\tfrac12\{\log(2\pi)+\log h_t+\epsilon_t^2/h_t\}$. The sample estimator maximizes its sum, jointly or conditionally on the chosen mean specification. A Gaussian quasi-maximum-likelihood procedure can be informative even when innovations are not normally distributed, but consistency, covariance estimation and finite-moment requirements need explicit checking. Returns with large tails can make ordinary Gaussian standard errors unreliable; a conditional Student-$t$ law or robust covariance can be considered as modeling alternatives. Parameter constraints should be imposed during optimization and reported, not silently repaired afterward.

**Second worked case: detecting remaining dependence.** Suppose a fitted model has standardized residuals $\widehat z_t=\widehat\epsilon_t/\sqrt{\widehat h_t}$. If signed residual autocorrelation has vanished but $\widehat z_t^2$ still has substantial lag-one correlation, the conditional mean may be adequate while the variance dynamics remain misspecified. The right response is to inspect variance diagnostics and competing specifications, not to declare that the series has been made independent. A low training error alone does not establish a useful variance forecast.

## 4. Failure cases and applied interpretation

A constant conditional variance is nested by $\alpha=0$; tests at that boundary may require care. An outlier produced by a data-entry mistake is not an economic volatility cluster; neither does an ARCH coefficient demonstrate a causal news channel. Changing market hours, corporate actions, stale prices, structural breaks, irregularly spaced observations and microstructure noise can create deceptively persistent squared residuals. At high frequency, the measurement equation itself may matter as much as the ARCH recursion. The model should not be extrapolated to severe crises without out-of-sample tail validation.

An informative research design specifies the sampling interval, whether returns are adjusted, the mean-model residuals, the treatment of missing observations, estimation window, distributional assumption, and objective loss. Compare rolling one-step variance forecasts against realized squared innovations or a less noisy volatility proxy, and evaluate with a loss such as QLIKE when appropriate. Document the forecast timestamp: contemporaneous re-estimation with future returns invalidates the exercise.

## 5. Assessment problems with solutions

**Problem A.** For $\omega=0.2$, $\alpha=0.5$, and last residual $-3$, calculate next variance, unconditional variance and next forecast standard deviation. **Solution:** $h=0.2+0.5(9)=4.7$; unconditional variance $0.2/(1-0.5)=0.4$; standard deviation $\sqrt{4.7}\approx2.168$. The negative sign does not alter the ARCH(1) response.

**Problem B.** Two equal-magnitude past shocks have opposite signs. Can ARCH(1) predict different variances? **Solution:** No, both enter as squares. An asymmetric news-impact specification can allow different forecasts, but its coefficient restrictions and empirical fit must be examined separately.

**Problem C.** After fitting a correct conditional-mean equation, the squared standardized residuals still have strong autocorrelation. Does this refute the mean estimate? **Solution:** Not necessarily. It is direct evidence against the proposed variance process or innovation distribution, rather than automatic evidence of a biased conditional mean.

## Further derivation: conditional likelihood, tails and the persistence diagnostic

An ARCH likelihood is conditional on the initial shock or on an explicit model for its initial distribution. This apparently small choice matters most when samples are short or estimated persistence is extreme. For a Gaussian candidate with innovation $\epsilon_t$ and conditional variance $h_t$, maximizing the log likelihood gives a different weighting of observations from ordinary least squares of squared residuals: the term $\epsilon_t^2/h_t$ penalizes surprises relative to the fitted conditional scale, while $\log h_t$ penalizes forecasts that are uniformly too large. Neither term can be omitted from a legitimate likelihood criterion.

For a still simpler **synthetic** ARCH(1) with $\omega=0.5$, $\alpha=0.25$, a squared previous innovation of 16 produces $h_t=4.5$, whereas a squared previous innovation of 1 produces $h_t=0.75$. The ratio of conditional standard deviations is $\sqrt{4.5/0.75}=\sqrt6\approx2.449$, not the ratio of conditional variances 6. This distinction matters when converting the model to quantiles, margin requirements or option-pricing inputs.

A model can also match the serial pattern in squared residuals but miss their marginal tails. Conditional variance $h_t$ controls only the second moment if it exists. For standardized Gaussian innovations, $E[z_t^4]=3$; under a Student-$t$ candidate with suitable degrees of freedom, the fourth moment differs or may fail to exist. A volatility-risk report must document whether the standardized innovation distribution is estimated, imposed, or validated, and whether interval coverage remains calibrated after extreme days. A useful second-stage exercise is to fit separate symmetric and asymmetric models using the same training data and compare rolling losses, not just their in-sample information criteria.

## Original research, links and open checks

Engle's original [1982 Econometrica article](https://doi.org/10.2307/1912773) introduced conditional heteroskedasticity and the associated LM testing idea; Bollerslev's [1986 generalization](https://doi.org/10.1016/0304-4076(86)90063-1) adds lagged conditional variance. See [ARCH-LM testing](arch-lm-test.md), [GARCH dynamics](garch-model.md), [volatility clustering](volatility-clustering.md), and the [2003 prize chapter](../chapters/2003.md). The calculations above are invented teaching numbers, not replications of the U.K. inflation study. A researcher would still need to verify likelihood regularity, reproduce the original sample, distinguish volatility forecasts from policy-causal claims, and seek an independent technical review.
