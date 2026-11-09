---
slug: joint-hypothesis-problem
title: "The joint-hypothesis problem in tests of market efficiency"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [2013]
---

# The joint-hypothesis problem in tests of market efficiency

**Definition.** The joint-hypothesis problem arises because a test of whether market prices rationally incorporate an information set requires a model of *normal expected returns* or a stochastic discount factor. Rejecting that combined model does not tell us whether market efficiency failed, the risk-return benchmark failed, or the researcher measured the information set incorrectly. This logical obstacle is central to empirical asset pricing, not an excuse to declare that the efficient-markets hypothesis is beyond scientific inquiry.

## 1. Make the maintained null explicit

Let $R_{i,t+1}$ be an asset's gross return and $\mathcal I_t$ the public information available when the price was determined. A convenient conditional asset-pricing restriction is

$$
E_t[m_{t+1}R_{i,t+1}\mid\mathcal I_t]=1,
$$

where $m_{t+1}$ is a stochastic discount factor. For a chosen model $m(\theta)$, empirical research tests moment restrictions such as

$$
E\left[z_t\{m_{t+1}(\theta)R_{i,t+1}-1\}\right]=0,
$$

where $z_t$ is an instrument measurable using the relevant information set. A rejection can mean the efficiency/information claim is false, the assumed $m$ is incorrect, the instrument timing is wrong, or the sampling model is misspecified. In practice, the data often identify a *joint* failure rather than one unique mechanism. That is why Fama's 1970 and 1991 reviews emphasize how benchmark expected-return models are inseparable from conventional efficiency tests.

An event study often instead uses abnormal return $AR_{i,t}=R_{i,t}-R_{i,t}^{benchmark}$. This subtraction is not simply measurement: it implicitly chooses a risk and return model. Changing the benchmark can change whether a strategy appears to earn positive alpha. A researcher should not report a rejected CAPM intercept as a direct measure of investor irrationality without evaluating competing factors and data assumptions.

## 2. Derive what CAPM alpha does and does not say

Consider the time-series regression in excess simple returns

$$
R_{i,t}-R_{f,t}=\alpha_i+\beta_i(R_{m,t}-R_{f,t})+\varepsilon_{i,t}.
$$

The classical CAPM plus suitable econometric conditions implies $\alpha_i=0$ in expectation. A nonzero fitted alpha rejects that null within the chosen benchmark. It is not a self-financing arbitrage unless the residual excess payoff can be obtained without risk or financing constraints. It may instead reflect an omitted factor, model instability, incorrect market proxy, sample selection, or out-of-sample luck.

**Synthetic case A.** Suppose the risk-free rate is 3%, expected market return is 9%, and an asset has beta 1.2. Classical CAPM expected return is $3\%+1.2(9\%-3\%)=10.2\%$. If its observed mean return over a sample is 13%, the difference is $2.8$ percentage points. Calling 2.8 points an *estimated CAPM alpha* does not establish a profit opportunity: sampling uncertainty, residual variance and omitted factors have not yet been calculated.

**Synthetic case B — omitted factor.** Suppose the true excess-return relation is $R_i-R_f=1.2(R_m-R_f)+0.7HML+\epsilon$, with factor $HML$ averaging 4% in the sample and appropriately orthogonalized to the fitted market factor. The market-only regression can show alpha roughly $0.7(4\%)=2.8\%$ even if the richer two-factor model has zero alpha. The point is not that a particular factor model is “true” but that a test depends on its maintained expected-return benchmark. Factor returns are random, not riskless constant premiums.

## 3. Information sets, efficiency and predictability

A weak-form efficiency hypothesis considers information in past market prices; a semi-strong hypothesis adds publicly available information. Strong-form efficiency concerns all information, including privately held information, and is not a realistic blanket claim that legal insider information never has value. Researchers must specify what information was available *before* a decision. Using revised macro data, subsequent analyst restatements, or ex-post index constituents contaminates a test with look-ahead information.

Return predictability is not automatically a violation of rational pricing. Investors can rationally require time-varying compensation for exposure to adverse aggregate states. A predictable conditional mean $E_t[R_{i,t+1}]$ can therefore arise under an efficient price with a time-varying stochastic discount factor. A long-horizon return regression by itself cannot distinguish risk-premium variation from mispricing; see [long-horizon predictability](long-horizon-return-predictability.md).

For an *unconditional* pricing model with a constant risk premium, prediction from a public signal could reject the specification without violating a more general conditional model. Conversely, finding no statistically significant forecasting relation does not prove efficiency; the test may have low power, poor signal measurement or limited time-series variation.

## 4. A research design that confronts the joint hypothesis

First state the theoretical information set and a candidate pricing kernel or factor model. Then show observable moment implications, the sample period, instrument construction, frequency, handling of dividends and delistings, and the benchmark asset universe. Next estimate uncertainty using methods appropriate to correlated returns and cross-sectional dependence, and test alternative defensible expected-return models. For return strategies, use executable transaction prices, borrowing costs, capacity limits and risk exposure; paper excess performance at midquotes is not the same as an attainable alpha.

A strong design makes at least one additional discriminating prediction: for example, does an apparent alpha concentrate in specific bad consumption states? Is the gain explained by higher drawdown risk, illiquidity, tail exposures or trading restrictions? Do model residuals correlate with observable macroeconomic shocks? None alone fully identifies efficiency, but they reduce the set of plausible stories compared with a single intercept t-statistic.

Formal econometric tests such as GMM $J$ statistics may reject all supplied moments but do not identify which economic assumption is wrong. Tests can be overidentified yet still fail to isolate a single causal mechanism. Publication bias, specification searches and regime changes mean that retrospective significant anomalies need prospective evaluation, not just another in-sample regression.

## 5. Common misreadings and counterexamples

**Counterexample — zero alpha does not prove efficiency.** If an inefficiently priced asset's average mispricing error happens to cancel across the sample, a market-factor regression may estimate alpha near zero. A low-power test or an information signal missing from the regression could fail to detect an exploitable inefficiency. Non-rejection is not verification of the maintained null.

**Counterexample — alpha need not be tradable.** A small-cap strategy may produce a historical gross alpha that vanishes after spreads, market impact, borrowing fees and turnover. If it has a severe crash exposure, investors may demand compensation not captured by a simple market beta. Even a statistically stable alpha is not by itself a mathematical arbitrage because payoffs remain uncertain.

**Counterexample — rationally predictable returns.** A security whose payout is especially low during recessions may offer a high expected premium in states when recession risk rises. A public recession indicator could predict returns without implying that investors disregard available information.

## 6. Solved exercises

**Exercise 1.** With risk-free rate 2%, expected market return 8% and beta 0.5, what does CAPM predict? If observed return is 7%, what is the raw alpha difference? **Solution:** CAPM predicts $2+0.5(8-2)=5\%$. The sample difference is $7-5=2$ percentage points. Its statistical significance and economic interpretation remain unknown until standard errors, the sample and model choice are examined.

**Exercise 2.** Suppose an additional factor has sample mean 3% and loading 0.8. Under suitable factor orthogonality, how much intercept could a market-only model miss? **Solution:** $0.8\times3\%=2.4$ percentage points. This is an omitted-factor illustration, not proof that the added factor prices risk.

**Exercise 3.** A strategy's one-year gross alpha is 1.5% but round-trip trading costs are 2% for the required turnover. Does a positive gross alpha establish an investable opportunity? **Solution:** No: even a simplistic subtraction implies -0.5% before financing, taxes and impact. The appropriate interpretation depends on executable strategy details.

## Sources and links

- Fama (1970), [*Efficient Capital Markets: A Review of Theory and Empirical Work*](https://doi.org/10.1111/j.1540-6261.1970.tb00518.x): foundations and joint-testing logic.
- Fama (1991), [*Efficient Capital Markets: II*](https://doi.org/10.1111/j.1540-6261.1991.tb04636.x): the expanded empirical testing agenda.
- Fama and French (1993), [*Common Risk Factors in the Returns on Stocks and Bonds*](https://doi.org/10.1016/0304-405X(93)90023-5): an example of an alternative empirical factor benchmark.

See [efficient markets](efficient-markets-hypothesis.md), [factor pricing](factor-pricing.md), [the CAPM](capital-asset-pricing-model.md), [stochastic discount factors](stochastic-discount-factor.md) and the [2013 Nobel chapter](../chapters/2013.md). The returns, loadings and examples above are **synthetic**, not a historical test of Fama's hypotheses. A rigorous replication must reconstruct contemporaneous information sets and original sample definitions.
