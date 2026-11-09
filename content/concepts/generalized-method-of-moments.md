---
slug: generalized-method-of-moments
title: "Generalized method of moments: estimation from economic orthogonality conditions"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2013]
---

# Generalized method of moments: estimation from economic orthogonality conditions

## 1. The economic starting point

The **generalized method of moments (GMM)** estimates a parameter vector $\theta$ from restrictions stating that certain population moments vanish. It is particularly valuable when a full probability distribution is unavailable or unappealing, but economic theory supplies conditional Euler equations, instrumental-variable restrictions, or asset-pricing moment conditions. Lars Peter Hansen's 1982 paper established influential consistency and asymptotic-normality results under appropriate stationarity, ergodicity, identification and regularity assumptions. GMM is broader than a particular algorithm or a one-equation instrumental-variable regression.

Let $w_t$ denote observed data and $g(w_t,\theta)$ a $q$-vector of moments. The model asserts

$$
E[g(w_t,\theta_0)]=0,\qquad \bar g_T(\theta)=\frac1T\sum_{t=1}^Tg(w_t,\theta).
$$

An estimator minimizes

$$
\widehat\theta=\arg\min_{\theta\in\Theta}\bar g_T(\theta)'W_T\bar g_T(\theta),
$$

with a positive-definite weighting matrix $W_T$. If $q=k=\dim\theta$ and sample moments can be solved exactly, GMM is **just identified** and the choice of nonsingular $W_T$ typically does not change the root. If $q>k$, the estimator balances incompatible sample restrictions, and the weighting matrix matters. If $q<k$, point identification is generally impossible without extra structure.

## 2. Derivation of precision and the weighting rule

Let $G=E[\partial g(w_t,\theta_0)/\partial\theta']$ be a $q\times k$ Jacobian and let $S$ be the **long-run covariance** of $\sqrt T\bar g_T(\theta_0)$, allowing time-series autocorrelation when appropriate. Expand the sample first-order condition around $\theta_0$:

$$
0\simeq G'WG\,(\widehat\theta-\theta_0)+G'W\bar g_T(\theta_0).
$$

Therefore

$$
\sqrt T(\widehat\theta-\theta_0)\ \dot\sim\ N\left(0,(G'WG)^{-1}G'WSWG(G'WG)^{-1}\right).
$$

Subject to regularity and full-column-rank $G$, the asymptotically efficient choice in the specified moment class is $W=S^{-1}$, giving covariance $(G'S^{-1}G)^{-1}/T$ for $\widehat\theta$. Because $S$ is unknown, two-step GMM first obtains a consistent preliminary estimate, estimates $S$ (often with HAC treatment for time series), then re-estimates. Finite-sample precision and the behavior of estimated weighting matrices can be poor when the number of moments is large relative to sample size.

## 3. One-parameter example with conflicting sample moments

Suppose theory states $E[X]=\theta$ and $E[Y]=2\theta$, and data yield sample means $\bar X=2$ and $\bar Y=6$. The sample moment vector is

$$
\bar g(\theta)=\begin{bmatrix}2-\theta\\6-2\theta\end{bmatrix}.
$$

With $W=I$, minimize $(2-\theta)^2+(6-2\theta)^2$. Differentiating gives $2(\theta-2)+4(2\theta-6)=0$, so $10\theta-28=0$ and $\widehat\theta=2.8$. The first moment misses by $-0.8$ and the second by $0.4$. There is no $\theta$ that makes both sample moments zero. The weighted estimator compromises according to their precision and slope. If $W=\operatorname{diag}(4,1)$, the first-moment restriction receives more weight; solving $8(\theta-2)+4(2\theta-6)=0$ gives $\widehat\theta=2.5$. A difference between these estimators need not signal a computational error: they use different loss functions and their large-sample efficiencies differ under their respective covariance assumptions.

## 4. IV and intertemporal asset-pricing applications

For an IV linear model $y_t=x_t'\beta+e_t$ and valid instruments $z_t$, use $g_t(\beta)=z_t(y_t-x_t'\beta)$. Validity requires $E[z_te_t]=0$ and sufficient rank of $E[z_tx_t']$. An instrument predicting $x$ but sharing omitted causes of $y$ does not deliver consistency. Overidentifying instruments give more testable restrictions but not a guarantee of validity.

In an asset-pricing model, the Euler equation $E[m_{t+1}(\theta)R_{t+1}-1\mid\mathcal I_t]=0$ yields unconditional moments after multiplication by information instruments $z_t$:

$$
E\{z_t[m_{t+1}(\theta)R_{t+1}-1]\}=0.
$$

The instruments and asset returns may create a large moment vector. Risk, conditioning information, serial dependence and weak identification matter. A high overidentification p-value may arise from low power, not correct preferences or a well-specified discount factor.

## 5. The J test, weak identification, and failures

With appropriate assumptions, under an overidentified correct model and an efficient weighting matrix, $J=T\bar g_T(\widehat\theta)'\widehat S^{-1}\bar g_T(\widehat\theta)$ has asymptotic $\chi^2_{q-k}$ distribution. **This is not a test that all instruments are valid in isolation**; it tests joint restrictions under maintained identification and asymptotics. When moment derivatives $G$ are nearly rank deficient, parameters can be weakly identified: estimates may vary wildly with the sample, and conventional Wald intervals can be misleading. Misspecified model moments, heavy tails, stochastic trends and too many instruments require specialized methods rather than casual application of the formula.

Two-step GMM standard errors should account for weighting-matrix estimation and relevant finite-sample corrections when justified. Omitted intercepts, mismatched observation timing and financial data with overlapping returns can invalidate a naive independent-sample $S$ estimate. Cross-fitting or regularization may help in high-dimensional settings but introduces new assumptions and is not a substitute for designing meaningful economic moments.

### An exactly identified estimating equation and the rank problem

Consider a scalar IV restriction $E[z_t(y_t-\beta x_t)]=0$. Its sample analogue gives

$$
\widehat\beta_{IV}=\frac{\sum_t z_ty_t}{\sum_t z_tx_t},
$$

provided the denominator is nonzero. If the denominator is close to zero, the estimate is highly sensitive to sampling variation even if the numerator is estimated precisely: this is the weak-instrument phenomenon in a simple form. For instance, sample cross-products $\sum zy=6$ and $\sum zx=3$ yield $\widehat\beta=2$, while reducing the second cross-product to $0.3$ produces $\widehat\beta=20$. This is **not** evidence of a tenfold causal effect; it demonstrates sensitivity to a near-zero first-stage covariance.

In time-series applications $S$ must include long-run covariance. Under suitable mixing conditions, one common form is $S=\Gamma_0+\sum_{\ell\ge1}(\Gamma_\ell+\Gamma_\ell')$, where $\Gamma_\ell=\operatorname{Cov}(g_t,g_{t-\ell})$. A naive covariance using only $\Gamma_0$ can understate uncertainty if moment violations are persistent. HAC estimators involve bandwidth and kernel choices; too few lags miss serial dependence, while too many can generate noisy estimates. Neither automatic bandwidth selection nor an overidentification statistic can repair invalid theory-implied moments.

## 6. Exercises and answers

**Exercise A.** With $\bar X=1$, $\bar Y=4$ and moments $(\bar X-\theta,\bar Y-2\theta)$, find the $W=I$ estimator. **Solution:** $\theta=(\bar X+2\bar Y)/5=(1+8)/5=1.8$.

**Exercise B.** A model has $q=5$ valid moment restrictions and $k=2$ identified parameters. What is the conventional J reference degrees of freedom? **Solution:** $5-2=3$, under the requisite asymptotic conditions.

**Exercise C.** Why does a first-stage fit not prove an IV moment is valid? **Solution:** relevance alone does not imply the exclusion $E[ze]=0$; correlation with omitted shocks can bias the estimator.

### Interpretation of overidentifying restrictions

The difference between the number of moment restrictions and the number of parameters controls the conventional degrees of freedom of an overidentification test, but not its power. If a subset of instruments is invalid, the GMM estimator can converge to a compromise that fits some conditions and violates others. A significant J statistic may diagnose the incompatibility without revealing which instrument is defective. A nonsignificant statistic is also compatible with multiple weak or mutually offsetting errors. In practice, researchers report estimates from economically motivated subsets of instruments and check how the parameter changes; this sensitivity exercise is not a formal proof of exogeneity. Moment definitions should include timing: information instruments dated after the realized payoff violate the intended Euler orthogonality condition.

## 7. Sources and links

[Hansen (1982), *Large Sample Properties of Generalized Method of Moments Estimators*](https://larspeterhansen.org/lph_research/large-sample-properties-of-generalized-method-of-moments-estimators/) is the foundational source (author-hosted publication record). [2013 Nobel official scientific announcement](https://www.nobelprize.org/prizes/economic-sciences/2013/press-release/) provides award-level context, not independent verification of the GMM proof. For applied context see [2013 chapter](../chapters/2013.md), [instrumental variables](instrumental-variables.md), [forecast orthogonality](rational-expectations-orthogonality.md), [Euler equation](euler-equation.md) and [maximum likelihood](maximum-likelihood.md).

**Editorial note:** the sample moments are synthetic and numerically checked. Asymptotic statements describe standard regular cases, not a verified theorem under arbitrary data dependence; no empirical GMM estimates were replicated for this page.
