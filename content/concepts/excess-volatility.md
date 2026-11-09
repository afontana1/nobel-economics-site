---
slug: excess-volatility
title: "Excess volatility: present-value restrictions, dividend tests and competing explanations"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [2013]
---

# Excess volatility: present-value restrictions, dividend tests and competing explanations

**Definition.** The excess-volatility question asks whether observed security-price fluctuations are too large relative to the variation justified by subsequently observed fundamentals under a *specified* present-value model. Robert Shiller's early work emphasized variance restrictions arising under simple discounting assumptions. It does not follow that every price movement unexplained by current dividends is irrational: changing expected discount rates, payout definitions, news and financial frictions can alter the benchmark.

## 1. Derive a variance inequality under fixed discounting

Let $V_t$ denote the realized present value of a future dividend stream under a constant discount rate and a suitable terminal condition. Suppose a rationally informed price in this stylized setting is the conditional expectation

$$
P_t=E[V_t\mid\mathcal I_t].
$$

Apply the law of total variance:

$$
\operatorname{Var}(V_t)=\operatorname{Var}(E[V_t\mid\mathcal I_t])+E[\operatorname{Var}(V_t\mid\mathcal I_t)].
$$

Since the second term is nonnegative, $\operatorname{Var}(P_t)\leq\operatorname{Var}(V_t)$ when the random variables, normalization and information timing satisfy the setup. More information may make $P_t$ move *more* as forecasts update, but cannot make the variance of a conditional expectation exceed that of its target random variable. The proof is an application of conditional expectations and does not assume that investors know future dividends at the time of trade.

The difficulty is that $V_t$ is constructed from future *realized* payouts, not directly observed as a clean stationary random variable. Price and fundamental series may grow over time; scaling and detrending choices affect the variance comparison. The restriction also changes if discount rates are stochastic, equity's risk premia change or repurchases and terminal claims are omitted.

## 2. A transparent synthetic illustration

Suppose the realized discounted fundamental is $V=90$ or $110$, each with probability $1/2$, so $E[V]=100$ and $\operatorname{Var}(V)=100$. If today's information reveals nothing, the conditional-expectation price must be 100 in both informational states; its variance is zero. If information perfectly reveals the fundamental, price is 90 or 110 and its variance is 100. In either case the inequality holds.

Now suppose a proposed “price” equals $P=V+\eta$, with independent noise $\eta$ equal to $+30$ or $-30$ with equal probability. Then $\operatorname{Var}(P)=\operatorname{Var}(V)+\operatorname{Var}(\eta)=100+900=1000$, violating the conditional-expectation variance bound for this *constructed* setup. This is an example of how a noisy-price mechanism could generate excess volatility; it is not evidence that real stock prices are simply fundamentals plus independent noise. In particular, noise terms may affect future earnings or discount rates, and many alternative mechanisms can give similar observed patterns.

## 3. Why long-horizon return predictability is related

A high price relative to expected dividends can arise either from optimistic cash-flow forecasts or low required returns. A time-varying expected-return component implies price–dividend ratios can forecast future returns even when prices efficiently incorporate information given the pricing model. Campbell and Shiller (1988) connected dividend-price fluctuations, future dividend growth and long-horizon return predictability using a present-value approach. Under some simplifying assumptions, if future payout growth is relatively stable, large valuation-ratio movements must be reconciled with revisions in expected future returns or other model features.

A log-linear present-value approximation schematically relates the log dividend-price ratio to discounted expected future returns minus discounted expected dividend growth. Writing $dp_t=d_t-p_t$, one common approximation is

$$
dp_t\approx c+E_t\sum_{j\geq1}\rho^{j-1}\bigl(r_{t+j}-\Delta d_{t+j}\bigr),
$$

with log-linearization constant $c$ and $0<\rho<1$. This formula is conditional on stationarity and the no-bubble/transversality treatment; it is not an exact identity for every asset. A high $dp_t$ may signal high expected returns, slow dividend growth, or both. A successful prediction of returns therefore does not settle the efficiency debate without a pricing benchmark.

## 4. Second quantitative example: changing discount rates

Consider a perpetuity with next dividend $D_1=4$, permanent growth $g=0.02$ and constant required return $r=0.06$. Its value is $P=4/(0.06-0.02)=100$. If required return rises to 0.07 while the dividend path stays unchanged, price falls to 80. A $20$ movement appears despite *zero revision to dividends*. This is perfectly consistent with a valuation model that permits changing required returns. It violates the assumptions of a constant-discount test if one holds the old rate fixed. Conversely, assuming an arbitrary discount-rate process flexible enough to fit any price series is not a falsifiable explanation; the rates must be restricted by independent evidence or economic modeling.

The toy fundamental variance in the previous section and this interest-rate scenario answer different questions. The former is a strict inequality under a constant benchmark and an information set; the latter demonstrates how changing the benchmark itself alters what should count as a fundamental movement.

## 5. Empirical identification and criticism

A variance test requires a sample of prices and future payout realizations, plus inflation adjustment, index composition, delisting treatment and choices about the terminal component. Future dividends are observed only with a delay, while terminal stock values introduce their own price dependence. Shiller's original work made particular simplifying assumptions; later analyses challenged or generalized those assumptions with changing discount rates, small-sample issues, overlapping observations and alternative payout measures. Identifying noise trading uniquely would require more than rejecting a simple present-value specification.

If price changes are caused by expected future *returns*, their economic origin may still involve rational risk variation, shifting intermediary constraints, speculative beliefs or heterogeneous expectations. Observational equivalence is central: similar price dynamics can arise from different mechanisms. A credible empirical study should report sensitivity to payout assumptions, discounting, dividend smoothing, horizon and post-sample information. It should avoid equating unexplained volatility with a specific psychological bias without independent identifying evidence.

## 6. Exercises and their solutions

**A.** Let $V$ take values 80 and 120 with equal probabilities. Find its variance. **Solution:** mean is 100 and variance $\frac12(80-100)^2+\frac12(120-100)^2=400$. If price is the conditional expectation given no signal, its variance is zero; with perfect information it can reach 400, not more under the strict model.

**B.** With permanent payout growth 2%, next dividend 3 and required return 8%, what is perpetuity value? **Solution:** $3/(0.08-0.02)=50$. At a 7% required return, value becomes $3/0.05=60$. An observed rise of 10 can therefore reflect lower discount rates with unchanged expected dividends.

**Counterexample.** An analyst estimates variance of nominal stock prices over a century and compares it to variance of real detrended dividends without reconciling units, terminal values or evolving constituents. The inequality is not being tested on comparable random variables; any rejection is uninterpretable.

## Additional statistical point: prices, fundamentals and conditional expectations

The variance inequality is a population identity for a fixed joint distribution of $V$ and information $\mathcal I$. A historical stock-price sample may be highly persistent and nonstationary, so raw sample variances across calendar years are not automatically consistent estimates of those population objects. Future dividend realizations used to build $V$ overlap heavily across adjacent dates, generating correlated forecast errors and making naïve independent-observation confidence intervals unreliable. A serious empirical replication must account for that dependence, uncertainty about terminal dividends and alternative inflation/earnings measures.

The expectation of $V$ conditional on date-$t$ information is not measurable without estimating forecasting rules. If one estimates it using the entire future sample and then labels the result “what investors knew,” look-ahead bias contaminates the exercise. Contemporary forecasting information and reconstructed future fundamentals serve different roles in the test. The conditional-expectation benchmark is sharp precisely because it makes those roles explicit; weakening the distinction risks turning the proposition into an unfalsifiable claim about investor sentiment.


## 7. Research record and linked methods

Shiller's 1981 article, *Do Stock Prices Move Too Much to Be Justified by Subsequent Changes in Dividends?*, developed empirical present-value variance tests; Campbell and Shiller (1988) investigated dividend forecasts and long-horizon return predictability. Their empirical evidence should not be merged into a single claim that all price variability is irrational. Sources: [Shiller 1980 working paper and published-version record](https://www.nber.org/papers/w0456), [Campbell–Shiller (1988)](https://www.nber.org/papers/w2511), [2013 laureates and research overview](../chapters/2013.md). Compare [present-value pricing](present-value-asset-pricing.md), [efficient markets](efficient-markets-hypothesis.md), [return predictability](long-horizon-return-predictability.md) and [discount factors](stochastic-discount-factor.md).

These cases are synthetic and checked for basic variance and discounted-value arithmetic, not historical stock-market replication. The original empirical questions remain open to independent methods review and source-specific reproduction.
