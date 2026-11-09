---
slug: value-at-risk
title: "Value at Risk: loss quantiles, conditional forecasts and backtesting"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011, 2013]
---

# Value at Risk: loss quantiles, conditional forecasts and backtesting

**Definition.** Value at Risk (VaR) at confidence level $c$ is a loss quantile: a threshold expected to be exceeded with probability $1-c$ under a specified loss distribution, forecast horizon and information set. It is not the maximum possible loss, a probability of insolvency, or an average loss beyond the threshold. Models linking conditional volatility to VaR are useful only when the assumed tail law and actual exceedance behavior are examined.

## 1. Define the sign and forecast horizon first

Let $L_{t+1}$ denote a loss, so positive values are adverse outcomes. The one-period conditional VaR at level $c$ is

$$
VaR_{c,t}=\inf\{\ell:P(L_{t+1}\leq\ell\mid\mathcal F_t)\geq c\}.
$$

For a continuous conditional loss distribution, $P(L_{t+1}>VaR_{c,t}\mid\mathcal F_t)=1-c$. If a return $r$ has conditional mean $\mu$ and standard deviation $\sigma$ and losses are $L=-r$, a normal-law approximation is $VaR_c=-\mu+z_c\sigma$, with $z_c$ the standard normal $c$ quantile. This formula combines a variance forecast with a *distributional* assumption. A GARCH variance forecast alone does not determine a 99% quantile if standardized innovations are skewed or heavy tailed.

## 2. A two-step synthetic calculation

Suppose a portfolio is worth $\$10$ million, has forecast daily mean return zero, conditional daily return standard deviation 1.5%, and a normal standardized return. For a 99% one-day loss threshold $z_{0.99}\approx2.3263$:

$$
VaR_{0.99}=10{,}000{,}000(2.3263)(0.015)\approx\$348{,}945.
$$

This says the model assigns 1% probability to a one-day loss exceeding about $\$349$ thousand; it does **not** cap what the loss can be. If the standardized residual follows a heavy-tailed law, the same variance can imply a much larger quantile. If returns and liquidity conditions change during a crisis, the historical variance estimate can itself be unreliable.

A second **synthetic** loss distribution illustrates why VaR ignores tail severity. Model A has loss 0 with probability 99% and loss 100 with probability 1%; Model B has loss 0 with probability 99% and loss 10,000 with probability 1%. Under the quantile definition above, the 99% VaR of both distributions is zero, although their loss severity in the worst 1% differs by a factor of one hundred. Expected shortfall focuses on average losses in the tail (with careful handling of mass points). VaR by itself is insensitive to changes beyond the quantile.

## 3. Exceedance indicators and the backtest null

Once daily forecasts are frozen before the observation, define $I_{t+1}=\mathbf1\{L_{t+1}>VaR_{c,t}\}$. Under correct continuous conditional quantiles, $E_t[I_{t+1}]=p=1-c$. A basic *unconditional coverage* check asks whether the observed exceedance frequency is close to $p$. For a Bernoulli benchmark with $N$ independent observations, the expected count is $Np$ and count variance is $Np(1-p)$. At 99% confidence and $N=250$ days, the expected number of breaches is 2.5, with standard deviation $\sqrt{250(0.01)(0.99)}\approx1.573$. Observing three exceptions is not, by itself, strong evidence of failure.

Conditional coverage additionally asks whether exceptions cluster in a way inconsistent with the forecast information. A model with exactly 1% overall exceptions but all concentrated in crises can be poorly calibrated conditional on risk state. Christoffersen's interval-forecast evaluation framework considers independence and coverage jointly. In small samples or when rolling VaR estimates share fitted parameters, simple asymptotic critical values can be inaccurate; use appropriately calibrated tests and acknowledge model-selection effects.

## 4. Quantile loss and model comparison

A VaR forecast can be evaluated by a quantile or pinball loss. For probability level $c$ and forecast $q$, the loss function for realized loss $L$ can be defined as

$$
\rho_c(L-q)=(L-q)\{c-\mathbf1(L<q)\}.
$$

Its expected value is minimized by a conditional $c$ quantile under standard regularity conditions. This aligns the evaluation with the forecast object rather than treating squared variance error as sufficient. Two VaR models can have similar unconditional exception rates yet very different quantile scores or stress performance. Evaluation must define whether the loss uses mark-to-market prices, realized liquidation costs, or a hypothetical static portfolio held through the horizon.

VaR is sensitive to the horizon. Under serially independent, normally distributed returns with constant variance, $H$-period volatility scales as $\sqrt H$. But changing GARCH variance, autocorrelated returns, jumps and portfolio nonlinearities invalidate that simple scaling. A 10-day option portfolio VaR cannot generally be obtained by multiplying a one-day price-change quantile by $\sqrt{10}$, because exposure itself changes with underlying prices, time to expiration and volatility.

## 5. Failure cases, regulation and research validity

VaR forecasts can break when markets close, positions change intraday, marginal prices diverge from liquidation prices, and dependence across assets strengthens in crises. Historical simulation needs a defensible lookback window and treatment of changing portfolio composition. Parametric Gaussian quantiles can underestimate fat tails; flexible tails may have high estimation uncertainty. Backtesting only the realized final portfolio can suffer survivorship or hindsight if intraday exposures were unrecorded.

Regulatory applications need to distinguish a forecast metric from a comprehensive capital rule. Model output cannot measure operational, legal and liquidity risks without separate specification. Exceedance counts should be reported with uncertainty and transparency about any re-estimation or threshold changes. A favorable in-sample fit is not an audit of actual risk management.

## 6. Problems with solutions

**A.** A loss model has daily mean zero and volatility 2%; at $c=0.95$ with normal quantile 1.6449, what is percentage VaR? **Solution:** $1.6449(0.02)=0.032898$, or approximately 3.29% of portfolio value.

**B.** At 99% daily VaR for 500 independent days, what is expected breach count? **Solution:** $500(0.01)=5$. This is an expectation, not a hard compliance cutoff.

**C.** Does observing zero breaches in a short sample establish a good model? **Solution:** No. The sample may be too small, thresholds may be too conservative, or the relevant tail may not have been exercised. Evaluate calibration with uncertainty, tail losses, and economic forecast use.

## Risk-model extension: dependence, expected shortfall and interpretive limits

Even a perfectly calibrated 99% VaR says little about how severe losses become in the worst 1% of cases. Expected shortfall addresses average tail severity under an appropriate definition, but it too requires sufficient data, model assumptions and proper backtesting. Quantile scores can be robust to certain tail-shape choices while still failing to characterize catastrophic losses. A model-approval process should therefore combine quantile calibration, stress scenarios, concentration risk, liquidity demands and independent controls over model changes.

**Additional synthetic breach calculation.** In 1,000 comparable one-day forecasts at 99% confidence, the benchmark expected exception count is 10 and the Bernoulli standard deviation is $\sqrt{1000(0.01)(0.99)}\approx3.146$. Twenty exceptions are far above expectation under the simplistic independent model, but formal inference should account for dependence, estimated VaR parameters and any selection of evaluation periods. A practitioner cannot infer a precise p-value from these moments alone.

Do not transfer a daily VaR threshold mechanically to an illiquid instrument. For an asset traded once a week, daily marks may be stale; a sequence of zero marked losses followed by one large price update can yield misleading volatility and exception counts. Use realistic liquidation horizons, exposure definitions and documented mark-to-market procedures. Independent model governance should record each vintage of the risk model and never retroactively replace missed forecasts with refitted numbers before evaluating coverage.

## Research sources and encyclopedia links

[Christoffersen (1998)](https://www.jstor.org/stable/2527341) develops conditional coverage ideas for interval forecasts; [Bollerslev (1986)](https://doi.org/10.1016/0304-4076(86)90063-1) provides a conditional-variance forecasting tool. See [GARCH](garch-model.md), [conditional variance forecasting](conditional-variance-forecasting.md), [volatility clustering](volatility-clustering.md), and the [2003 chapter](../chapters/2003.md). The portfolio values and exception counts here are synthetic. No regulatory capital model, original study or observed breach sequence has been replicated; tail modeling and operational implementation remain open for expert review.
