---
slug: long-horizon-return-predictability
title: "Long-horizon return predictability: present-value identities and statistical inference"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [2013]
---

# Long-horizon return predictability: present-value identities and statistical inference

**Question.** Can a valuation ratio observed today help forecast the cumulative return earned over several years? Return predictability concerns conditional expected returns, not a guarantee that prices will fall, the ability to time a particular crash, or a trading strategy net of costs. The horizon matters: a statistically detectable relationship over ten years can provide little information about next month's price direction. The seminal Campbell–Shiller research connects forecastable returns to a present-value accounting restriction. The Nobel 2013 contribution of Fama, Hansen and Shiller reflects different but complementary approaches to testing prices and expected returns.

## 1. Set up a correctly timed forecast

Let $P_t$ be the ex-dividend price and $D_{t+1}$ the dividend paid between dates $t$ and $t+1$. The gross realized return is

$$
R_{t+1}=\frac{P_{t+1}+D_{t+1}}{P_t},\qquad r_{t+1}=\log R_{t+1}.
$$

A one-year predictive regression might be $r_{t+1}=a+b x_t+\varepsilon_{t+1}$, where $x_t=\log(P_t/D_t)$ is observable at date $t$ and the estimated error is a future innovation. Forecasting *cumulative* log returns requires defining the target explicitly:

$$
r_{t,t+h}=\sum_{j=1}^{h} r_{t+j}=a_h+b_h x_t+u_{t,t+h}.
$$

An $h$-year sum is not an annualized arithmetic return. The annualized geometric gross return is $\exp(r_{t,t+h}/h)$. If forecasts are formed monthly for five-year outcomes, adjacent dependent variables share 59 months of returns, producing strongly autocorrelated regression errors even if monthly unexpected returns themselves are independent. An ordinary IID t-test is not valid. Horizon-specific HAC methods, a carefully justified block bootstrap, or simulation under a fitted persistent-regressor model address parts of the problem, but do not automatically resolve small-sample bias.

## 2. Derive the economic present-value restriction

Write $p_t=\log P_t$, $d_t=\log D_t$ and $x_t=p_t-d_t$. A first-order log-linearization of the exact gross-return identity around a representative price-dividend ratio gives

$$
r_{t+1}\simeq\kappa+\rho x_{t+1}+\Delta d_{t+1}-x_t,
$$

where $0<\rho<1$ is determined by the chosen linearization point. Rearranging, taking expectations conditional on time-$t$ information, and recursively substituting yields

$$
x_t\simeq\frac{\kappa}{1-\rho}
+E_t\sum_{j=1}^{\infty}\rho^{j-1}
\left(\Delta d_{t+j}-r_{t+j}\right)
+\lim_{J\to\infty}\rho^J E_t x_{t+J}.
$$

The final term disappears only under an appropriate transversality/no-explosive-bubble restriction. This is not an unrestricted identity that proves price efficiency or that all valuation variation must forecast returns. It says that a high price relative to dividends must be reconciled with expected dividend growth, expected future returns, or a non-negligible terminal component. A *negative* coefficient of the log price-dividend ratio in a return forecast is compatible with variation in expected discount rates. By contrast, it does not alone establish mispricing.

## 3. Two worked calculations, and the distinction between them

**Worked case A — returns are compounded, not added.** A synthetic investment grows 10% in year one and falls 5% in year two. Its two-year gross return is $1.10\times0.95=1.045$, so its total return is 4.5% and its annualized geometric return is $\sqrt{1.045}-1\simeq2.225\%$. Adding 10 and -5 to announce a 5% investment return would be wrong. In log form, $\log(1.10)+\log(0.95)=\log(1.045)$ exactly.

**Worked case B — a *conditional forecast*, not a realized outcome.** Suppose an invented one-year regression estimates $\widehat E_t[r_{t+1}]=0.08-0.03x_t$. At $x_t=1.5$, predicted log return is $0.035$ or a predicted gross return of $e^{0.035}\simeq1.03562$. At $x_t=2$, predicted log return is 0.02. The *difference* in forecasts is 1.5 log percentage points, not a deterministic trading gain. Neither standard errors nor transaction costs have been specified, and the regression can change across samples.

**Counterexample — dividend growth rather than returns.** Assume an economy in which $r_{t+j}$ is conditionally constant but expected future dividends vary. The present-value relation permits variation in $x_t$ even though return predictability is absent. Therefore observing a fluctuating price-dividend ratio does not logically imply profitable return timing. Cochrane's analysis emphasizes that testing the joint system of return and dividend forecasts can be more informative than an isolated single regression, conditional on the maintained linearization and sampling assumptions.

## 4. Why long horizons invite misleading significance

Valuation ratios are highly persistent: a stylized $x_{t+1}=\mu+\phi(x_t-\mu)+v_{t+1}$ can have $\phi$ close to one. When $v_{t+1}$ covaries with the return innovation $\varepsilon_{t+1}$, OLS coefficient estimates may be biased in finite samples. This problem can persist even when HAC standard errors address overlap. A five-year forecasting regression estimated on forty years of annual data has at most eight nonoverlapping five-year blocks, so a hundred overlapping observations should never be described as a hundred independent five-year experiments. The exact effective sample size depends on the error process and conditioning information.

Horizon comparisons also create data-mining opportunities: selecting the highest $R^2$ among many sample starts, valuation ratios, and horizons overstates evidence unless this search is incorporated in inference. Out-of-sample evaluation must define an expanding or rolling training window, prevent publication-date leakage and survivorship bias, and compare forecast losses with an appropriate benchmark. A small positive in-sample coefficient is not an investable arbitrage. Investor turnover, taxes, short-sale limits and estimation uncertainty can dominate a modest signal.

## 5. Interpretation, identification and empirical research

The Campbell–Shiller 1988 papers examine restrictions from present-value models; they are not experiments that randomly manipulate valuations. A predictive relation is therefore compatible with risk-premium variation, behavioral expectations, changing dividends, and model approximation errors. Cochrane's 2008 discussion clarifies the econometric tension between weak direct return forecasts and the absence of corresponding dividend-growth predictability. There is no universal test that identifies one economic channel from a single predictive coefficient.

More recent replication should report the return definition (real versus nominal, excess versus total), valuation denominator, vintage availability, sample endpoints, corporate-action adjustments, sensitivity to crises and endpoint changes, and uncertainty that accounts for overlapping observations. Forecastability under a chosen information set is not equivalent to a violation of the [efficient-markets hypothesis](efficient-markets-hypothesis.md). The null always depends on a conditional model of expected returns; this is the [joint-hypothesis problem](joint-hypothesis-problem.md).

## 6. Solved exercises and research checks

**Exercise 1.** A synthetic 3-year investment earns +8%, -3% and +6%. Calculate its total and geometric average returns. **Solution:** $1.08\times0.97\times1.06=1.110456$, a total return of 11.0456%. The annualized return is $1.110456^{1/3}-1$, approximately 3.56%, not the arithmetic average 3.67%.

**Exercise 2.** A model forecasts annual log returns $0.05$ and $0.07$ for the next two periods. Is the two-year expected simple return exactly 12%? **Solution:** The sum 0.12 is a forecast of two-year log return only if the stated conditional expectations are correctly aggregated; $e^{0.12}-1\simeq12.75\%$ is the simple return corresponding to 0.12 realized log return. Moreover, $E[e^{r_1+r_2}]\ne e^{E[r_1+r_2]}$ generally, so 12.75% is not automatically the expected two-year simple return.

**Exercise 3.** A study uses monthly start dates and 60-month cumulative outcomes. Why are conventional IID standard errors suspect? **Solution:** Consecutive outcomes share 59 underlying monthly returns. Under independent one-month surprises, the overlapping return component alone induces a moving-average dependence structure; realistic persistent expected returns complicate it further. Robust inference must acknowledge this dependence and the persistence of the forecasting regressor.

## Sources, boundaries, and connections

- Campbell and Shiller (1988), [*Stock Prices, Earnings, and Expected Dividends*](https://www.nber.org/papers/w2511): empirical present-value testing and return predictability.
- Campbell and Shiller (1988), [*The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors*](https://doi.org/10.1093/rfs/1.3.195): log-linear present-value decomposition.
- Cochrane (2008), [*The Dog That Did Not Bark*](https://www.nber.org/papers/w12026): the importance of forecasting dividend growth jointly with returns.

See [present-value asset pricing](present-value-asset-pricing.md), [excess volatility](excess-volatility.md), [stochastic discount factors](stochastic-discount-factor.md), [factor pricing](factor-pricing.md) and the [2013 Nobel chapter](../chapters/2013.md). All numerical returns above are **synthetic teaching examples**, not a re-estimation of the cited empirical results. Primary-paper model assumptions, modern replication data and small-sample coverage still require independent specialist verification.
