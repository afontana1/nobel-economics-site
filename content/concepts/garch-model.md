---
slug: garch-model
title: "GARCH: persistence, forecasts and limits of symmetric volatility models"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2013]
---

# GARCH: persistence, forecasts and limits of symmetric volatility models

**Definition.** Generalized autoregressive conditional heteroskedasticity (GARCH) augments the ARCH variance recursion with lagged conditional variances. Bollerslev (1986) showed why this parsimoniously captures persistent periods of elevated forecast uncertainty. GARCH does not make observations jointly Gaussian, does not imply that the return mean is predictable, and is not automatically an adequate tail-loss model.

## 1. Timing, parameters and the fixed point

Let $r_t=\mu_t+\epsilon_t$, $\epsilon_t=\sqrt{h_t}z_t$, with innovations satisfying $E_{t-1}[z_t]=0$, $E_{t-1}[z_t^2]=1$. GARCH(1,1) specifies

$$
h_t=\omega+\alpha\epsilon_{t-1}^2+\beta h_{t-1},\qquad \omega>0,\quad\alpha,\beta\geq0.
$$

Here $\alpha$ measures the immediate effect of news magnitude and $\beta$ transports the previous variance estimate. Under the usual assumptions and $\alpha+\beta<1$, an unconditional second moment exists, satisfying

$$
\bar h=E[h_t]=\frac{\omega}{1-\alpha-\beta}.
$$

This equality follows by expectations, not by asserting that every realized $h_t$ equals $\bar h$. If $\alpha+\beta$ approaches one from below, squared shocks can have long-lived forecast effects. A stationary variance does not guarantee finite unconditional kurtosis: stronger fourth-moment conditions depend on $E[z_t^4]$ and the parameters. The popular label IGARCH for $\alpha+\beta=1$ signals failure of the finite unconditional-variance formula rather than evidence of literal permanent structural risk.

## 2. Multi-step forecasts derived rather than guessed

At forecast origin $t$ the one-step variance is known from data through $t$. For a future horizon, $E_t[\epsilon_{t+1}^2]=E_t[h_{t+1}]=h_{t+1}$, so

$$
E_t[h_{t+2}]=\omega+(\alpha+\beta)h_{t+1}
=\bar h+(\alpha+\beta)(h_{t+1}-\bar h).
$$

Iterating gives the $k$-step forecast for $k\geq1$:

$$
E_t[h_{t+k}]=\bar h+(\alpha+\beta)^{k-1}(h_{t+1}-\bar h).
$$

**Synthetic calculation.** Set $\omega=0.1$, $\alpha=0.15$, $\beta=0.80$, last residual squared equal to 4, and last conditional variance equal to 1.5. The next forecast is $0.1+0.15(4)+0.8(1.5)=1.9$. Persistence is $0.95$ and the unconditional benchmark is $0.1/(1-0.95)=2$. Thus $E_t[h_{t+2}]=0.1+0.95(1.9)=1.905$; the three-step prediction is $0.1+0.95(1.905)=1.90975$. The forecast rises *toward* two because this chosen starting value 1.9 is below the long-run variance. Do not assume every GARCH forecast decays downward: convergence direction depends on the starting value.

## 3. Persistence, half-life and why numbers can mislead

With $\rho=\alpha+\beta\in(0,1)$ the deviation from long-run variance shrinks by $\rho$ each additional horizon. The approximate half-life in observation periods is $\log(1/2)/\log(\rho)$. At $\rho=0.95$ this is about 13.51 observations. It is not 13.51 days unless each observation is one day and the market-calendar assumptions are specified. A high $\rho$ can also be a proxy for structural breaks or omitted regime shifts; a large estimated persistence parameter is not an invariant property of the asset.

The conditional Gaussian log likelihood has the same basic form as for ARCH. Jointly estimating $\mu_t$, $\omega$, $\alpha$, $\beta$ and, if needed, a tail-shape parameter matters because wrongly centered residuals contaminate the variance process. Under heavy tails a Gaussian quasi-likelihood may still help estimate dynamic second moments, but correct robust standard errors and regularity conditions are separate questions. Always report parameter boundaries and initialization choices.

## 4. Second numerical case: cumulative variance for a horizon

Suppose the preceding numerical setup applies, and returns are conditional-mean-zero innovations with negligible serial covariance. The model-implied variance of the cumulative return over the next three periods is the sum of the expected period variances: $1.9+1.905+1.90975=5.71475$. Its standard deviation is $\sqrt{5.71475}\approx2.3906$ in the return units used. Multiplying the one-step standard deviation by $\sqrt 3$ would instead use a constant-variance shortcut and miss the forecast variance path. The zero conditional covariance restriction is important: predictable mean dynamics or correlated innovations require additional terms. Nor is the square root of summed variances a full distributional tail forecast.

## 5. Model criticism and evidence workflow

Standard GARCH squares shocks and therefore responds identically to positive and negative residuals of the same magnitude. Equity losses and gains can have asymmetric volatility effects, motivating GJR-GARCH or EGARCH. These models require their own parameter restrictions and diagnostics; asymmetry is not a free upgrade. Changing regimes, jumps, seasonality, market closure, and intraday data aggregation can defeat a parsimonious GARCH law. Rejecting residual squared autocorrelation is one necessary check but insufficient for conditional-distribution calibration.

A clean evaluation freezes an estimation sample, makes genuine out-of-sample forecasts, then checks variance loss, standardized-residual serial dependence, forecast intervals, and exceedance clustering under a predeclared scoring rule. Variance forecasts should be judged against a measurement proxy whose noise is acknowledged, not confused with directly observable conditional variance. Always separate an in-sample likelihood advantage from an economically useful hedge or risk-management improvement.

## 6. Solved questions

**Problem A.** If $\omega=0.2$, $\alpha=0.1$, $\beta=0.7$, find $\bar h$ and the half-life. **Solution:** $\bar h=0.2/(1-0.8)=1$ and half-life $\log(0.5)/\log(0.8)\approx3.106$ periods.

**Problem B.** If persistence is $0.95$ and the current forward variance is $5$ while $\bar h=2$, predict the third forward variance. **Solution:** $2+0.95^2(5-2)=4.7075$. The difference persists but gradually shrinks.

**Problem C.** If the sample includes a permanent regulatory regime shift, does $\alpha+\beta\approx1$ prove an integrated GARCH process? **Solution:** No. Unmodeled parameter changes can mimic extremely persistent volatility. Use stability tests, subsample analysis and competing specifications before interpreting persistence.

## Research clinic: why persistence and unconditional variance need separate checks

The fixed-point formula $\bar h=\omega/(1-\rho)$ becomes numerically unstable as $\rho$ approaches one. With $\omega=0.1$, moving $\rho$ from 0.95 to 0.99 changes implied unconditional variance from 2 to 10 although the intercept is unchanged. A small estimation error in persistence can therefore create a large difference in the reported long-run risk level. A credible report supplies uncertainty intervals and stability diagnostics rather than only a point estimate of $\bar h$.

A second source of apparent persistence is aggregation. If the data move from daily to weekly returns, the fitted GARCH parameters need not transform by simply multiplying coefficients by five. Weekly observations combine several daily shocks, shifts in trading exposure and calendar effects. Predictions for cumulative returns must integrate their conditional covariance and changing variance path under an explicit observation model. This is particularly important for thinly traded assets, where zero returns may reflect no trade rather than no underlying economic uncertainty.

**Additional solved exercise.** Suppose $\bar h=4$, $\rho=0.9$ and $h_{t+1|t}=8$. The four-step conditional variance forecast is $4+0.9^3(8-4)=6.916$. The deviation from long-run variance has shrunk from 4 to $2.916$ over three forecast updates. This calculation is insensitive to the individual values of $\alpha$ and $\beta$ *conditional on* the same initial forecast and their sum, but one-step responses to a newly observed shock are not: $\alpha$ controls news sensitivity. Two models with the same persistence can therefore have different reactions when new information arrives.

## Sources and connections

[Bollerslev (1986)](https://doi.org/10.1016/0304-4076(86)90063-1) gives the foundational GARCH generalization; [Engle and Ng (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb05127.x) develops news-impact diagnostics for asymmetry. Compare [ARCH](arch-model.md), [conditional variance forecasts](conditional-variance-forecasting.md), [risk quantiles](value-at-risk.md) and the [2003 chapter](../chapters/2003.md). These are synthetic classroom forecasts. The original papers' empirical claims, a chosen conditional distribution, and the operational trading implications have not been independently replicated here.
