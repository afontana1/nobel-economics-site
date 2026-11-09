---
slug: efficient-markets-hypothesis
title: "Efficient markets: information sets, joint hypotheses and empirical tests"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [2013, 1997]
---

# Efficient markets: information sets, joint hypotheses and empirical tests

**Definition.** The efficient-markets hypothesis (EMH) concerns how security prices incorporate available information under competition and the costs of information and trading. Its useful empirical form asks whether a specified trading strategy using an information set can earn abnormal *risk-adjusted, net-of-cost* returns under a declared benchmark. Efficiency is not a claim that every realized price is morally justified, that returns are constant, that stock values never fall, or that profitable investors cannot exist.

## 1. Information sets and expected returns

Let $\mathcal I_t$ denote information available at date $t$, $R_{i,t+1}$ the asset's gross return, and $R^{\mathrm{bench}}_{i,t+1}$ the return required by an admissible risk-adjustment model. One possible empirical restriction is

$$
E[R_{i,t+1}-R^{\mathrm{bench}}_{i,t+1}\mid\mathcal I_t]=0.
$$

If the benchmark return is predictable, a *fair-game* innovation has conditional mean zero relative to information already in prices. But expected raw returns can vary through time with risk exposures, discount rates, liquidity and business-cycle state. The stronger statement $E[R_{i,t+1}\mid\mathcal I_t]=R_f$ generally fails for risky assets and is not required by efficiency. Whether a strategy produces positive expected returns is not the same as whether it produces *abnormal* returns after appropriate compensation for risk and costs.

Fama's influential 1970 review distinguished weak-form tests using past prices, semi-strong tests of publicly available information, and strong-form tests including private information. These are useful teaching categories, not a hierarchy that automatically supplies a correct empirical asset-pricing model. Fama's 1991 review reframed the empirical agenda around return predictability, event studies and private-information tests, while acknowledging the costs of making information useful in prices. The practical version is marginal: profits from information acquisition need not exceed their costs in equilibrium.

## 2. Why tests necessarily invoke a joint hypothesis

Suppose a researcher finds that an indicator $z_t$ predicts next-period excess returns:

$$
R_{t+1}-R_f=\alpha+\beta z_t+\epsilon_{t+1}.
$$

A significant $\beta$ alone does not show a free trading opportunity. It could represent changing conditional risk premia, a misspecified benchmark, data mining, price pressure, measurement error or a genuine pricing anomaly. Any test of efficiency jointly tests the *pricing model* used to define abnormal returns. An apparent anomaly under a constant-beta CAPM may look different under a multifactor or conditional SDF model. Conversely, a model that adds enough flexible factors to explain everything without genuine out-of-sample restrictions ceases to be a strong test.

Statistical significance is also separate from economic profitability. Costs include bid–ask spreads, brokerage, market impact, shorting constraints, taxes and financing. A one-basis-point gross predictive advantage can be unexploitable. Even a profitable strategy is not logically impossible in an efficient market if it is payment for risk or expensive research rather than an abnormal free gain.

## 3. Synthetic event-study example

Suppose an announcement arrives at noon with information that increases expected future cash flows. A stock rises 4% almost immediately, while an appropriate benchmark predicts 0% over that short window. The event-window abnormal return is about +4%, and a researcher may infer that the announcement contained value-relevant news. This *does not* mean an investor could buy after the release and earn 4%: the price may incorporate the information before such a trade is executed. An event study measures price adjustment, not an accessible arbitrage.

If the stock instead drifts up another 2% over the next week, the interpretation requires a specified risk benchmark, overlapping-event controls, leakage checks and credible timestamps. Post-announcement drift could reflect slow response, additional news, changing risk or selection of events. An event-window return estimated from closing prices cannot cleanly identify a minute-by-minute execution opportunity. The data design must match the market-efficiency claim.

## 4. Predictable returns do not require predictable prices

A long-horizon dividend-price ratio can help forecast returns if time-varying discount rates affect today's price. A high required return depresses price relative to future dividends, creating a high expected subsequent return without necessarily creating abnormal profits. This is the essential distinction developed in modern present-value decompositions. A naïve reading of EMH as an unconditional random walk for prices would incorrectly classify every forecastable expected-return component as an inefficiency.

For example, let a one-period stock have expected total payoff 106 and current price 100. Its expected gross return is 1.06. If a risk-free asset returns 1.05 and the stock's risk appropriately commands a 1% premium, this is consistent with risk-adjusted efficiency. If the required premium jumps to 3% while expected payoff stays 106, the stock price may fall to $106/1.08\approx98.148$, causing return predictability through the discount rate. This calculation is illustrative, not an actual expected-return estimate.

## 5. Methodological challenges and counterevidence

Tests of predictability face overlapping-horizon standard errors, persistence of valuation predictors, small samples of independent business cycles, publication bias and model-selection flexibility. Evidence of long-run return predictability and the excess-volatility debate provide genuine challenges to simple fixed-discount present-value models, while leaving open whether the explanation is rational time-varying discount rates, belief dynamics, market segmentation or other mechanisms. Fama and Shiller's contributions are not interchangeable: their 2013 joint Nobel context emphasizes complementary but contrasting evidence about asset prices.

An informative test should preregister or clearly document predictor selection, avoid survivorship-biased indexes, separate estimation from validation samples, apply realistic transaction costs, and report economic utility under a defensible risk model. Market conditions, access to information and legal trading constraints evolve. A historical strategy that earned high returns can be arbitraged away after publication, or can fail for reasons unrelated to information efficiency.

## 6. Exercises with solutions

**A.** An equity earns 8%, its specified risk benchmark earns 7%, and implementation costs are 1.5 percentage points. **Solution:** gross abnormal return is +1 point; the rough net abnormal return is $1-1.5=-0.5$ points, ignoring compounding and differential benchmark costs. Positive gross alpha is not an executable abnormal profit.

**B.** A future payoff of 110 is expected and its required gross return is 1.10. Find its date-zero price. **Solution:** 100. If required return rises to 1.20 with payoff expectations unchanged, price drops to 91.6667. The price change can arise entirely from a discount-rate revision, not necessarily misinformation.

**Counterexample.** A researcher sorts thousands of strategies on the same dataset and publishes only the top performer. Its in-sample significance is severely selection-biased. Without holdout evaluation, the evidence cannot establish reliable market inefficiency.

## An additional formal distinction: martingale prices versus efficient discounted gains

Even with a valid market-efficiency model, an *undiscounted stock price* need not be a martingale. Dividends may be paid, interest can accumulate, and risk premia can shift. The appropriate object under a correctly specified risk-neutral measure is a discounted **total-gains process**, not simply the raw ex-dividend stock quote. Under a physical measure, one can have conditionally predictable positive excess returns as compensation for priced risks. Therefore a rejection of a random-walk model for levels cannot, by itself, reject rational valuation or risk-adjusted informational efficiency.

This distinction is visible in the simple stock model with gross expected physical return 1.08 and risk-free 1.05. The stock has a predictable expected excess return of 3%, but under risk-neutral probabilities its expected stock payoff is 105, exactly the risk-free accumulation of its present price. A researcher who substitutes $Q$ for physical probabilities when evaluating a forecast will misclassify return risk premia. Tests should announce which probability measure, information set and performance benchmark are in use before drawing conclusions about efficiency.


## 7. Original research, boundary conditions and links

Fama (1970) reviews information efficiency and its empirical testing; Fama (1991) explicitly discusses the practical limits created by information and trading costs. Shiller (1981) investigates variance restrictions from present-value models; Campbell and Shiller (1988) connect valuation ratios with returns and dividends. Primary records: [Fama (1970)](https://doi.org/10.1111/j.1540-6261.1970.tb00518.x), [Fama (1991)](https://doi.org/10.1111/j.1540-6261.1991.tb04636.x), [Shiller (1981)](https://www.nber.org/papers/w0456), [Campbell–Shiller (1988)](https://www.nber.org/papers/w2511).

Continue with [the 2013 Nobel chapter](../chapters/2013.md), [present-value pricing](present-value-asset-pricing.md), [excess volatility](excess-volatility.md), [long-horizon return predictability](long-horizon-return-predictability.md), and [stochastic discount factors](stochastic-discount-factor.md). The examples are pedagogical and unreviewed; no trading-strategy profitability or historical dataset has been replicated here.
