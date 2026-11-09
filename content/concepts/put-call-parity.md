---
slug: put-call-parity
title: "Put–call parity: payoff identity, implied forwards and arbitrage bounds"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997]
---

# Put–call parity: payoff identity, implied forwards and arbitrage bounds

**Definition.** Put–call parity is an exact payoff identity linking European calls, European puts, the underlying and a zero-coupon bond when option strike, maturity, underlying, exercise style and settlement terms match. With a non-dividend-paying stock and deterministic discount factor $D(0,T)$, it states $C_0-P_0=S_0-KD(0,T)$. This relation is not a test of investors' beliefs or a prediction of future stock returns; it comes from matching terminal payoffs.

## 1. Derive the identity state by state

At maturity $T$, a European call pays $C_T=(S_T-K)^+$ and a European put pays $P_T=(K-S_T)^+$. For $S_T\geq K$, call minus put is $S_T-K$; for $S_T<K$, it is $0-(K-S_T)=S_T-K$. Therefore the *same algebra* applies in every state:

$$
(S_T-K)^+-(K-S_T)^+=S_T-K.
$$

The left side is a long call and a short put. The right side is long one share and short a bond promising $K$ at maturity. Under frictionless trading, equal maturity payoffs demand equal prices:

$$
C_0-P_0=S_0-Ke^{-rT}
$$

if rates are continuously compounded at constant $r$ and no dividends occur. With gross accumulation $R$, replace $e^{-rT}$ by $1/R$. With a known present value of dividends $PV(D)$ paid before expiration, the usual European-stock relation becomes $C-P=S_0-PV(D)-Ke^{-rT}$. For contracts on futures or forwards, change the underlying leg accordingly. Mixing a stock option with a futures option without correcting carry can create a spurious violation.

## 2. Fully worked no-dividend numerical case

Let the stock cost 100, with one-period up/down values $120$ and $90$, strike $K=100$ and riskless gross return $R=1.05$. Risk-neutral up probability is 0.5. The call payoffs are $(20,0)$ and the put payoffs are $(0,10)$, giving prices

$$
C_0=\frac{0.5(20)}{1.05}=9.523810,\qquad P_0=\frac{0.5(10)}{1.05}=4.761905.
$$

Subtracting yields $4.761905$. The stock–bond expression is $100-100/1.05=4.761905$. The check succeeds without assuming that the real-world up probability is 0.5. This payoff method is stronger than a regression showing calls and puts move together: no-arbitrage parity is an accounting identity given its enforceable trade assumptions.

If a put is quoted at 7 while the call remains at 9.523810, parity is violated by $2.238095$ in this idealized market. One can buy the underpriced *synthetic put* (long call, short stock, long bond paying $K$) and sell the quoted expensive put; or equivalently construct the opposite cash-flow spread. Terminal payoffs net to zero and the initial spread is positive before costs. But an executable arbitrage requires matching contracts, bid/ask prices, shorting permission, settlement compatibility, and funding at the assumed rate.

## 3. Dividend and forward adjustments

Suppose a stock has current price 100, a known dividend with present value 3 before expiration, $K=100$, and the one-period discount factor is $1/1.05$. If a European call costs 8, parity implies

$$
P=C-[S_0-PV(D)-K/R]=8-[100-3-95.238095]=6.238095.
$$

Ignoring the dividend would imply a put price 3.238095, a three-unit mistake. If the dividend is stochastic, treating its present value as a sure bond may be wrong; in practical markets synthetic forwards, dividend futures or appropriate models may be needed. The relevant assumption is not that some company “usually” pays dividends, but that the hedge portfolios produce identical dated net cash flows.

For a non-dividend forward with price $F_0=S_0/D$, the parity identity can also be written $C-P=D(F_0-K)$. This version makes explicit the forward value embedded in options and is often convenient for testing foreign-exchange and commodity options after correct carry and collateral adjustments. A put–call parity trade does not eliminate every operational risk if custody, taxes, early termination or default conventions differ across instruments.

## 4. Why American exercise complicates the formula

American options can be exercised before expiration. Their holders own *stopping rights*, so matching only final-date exercise payoffs no longer replicates the contractual opportunity set. For a non-dividend-paying stock at positive rates, early exercise of a standard American call is usually not optimal in the textbook model, but early exercise of puts can be. The simple European equality generally fails for an American call–put pair; bounds can replace it under suitable nonnegative-rate assumptions. Dividends can make early call exercise rational near ex-dividend dates. Claiming a parity violation because an American put is expensive relative to a European call is conceptually wrong.

A subtle distinction is that forward and option positions may be subject to different margining and daily settlement. Futures and options on futures can use different cash-flow timing even when final reference prices are identical. Any empirical arbitrage study must ensure that the instruments being netted have the same legal rights and settlement dates, not just similar ticker symbols.

## 5. Additional solved questions

**Problem A.** No dividend; $S_0=50$, $K=52$, $R=1.04$, call $C=3$. Find the put. **Solution:** $P=C-S_0+K/R=3-50+50=3$. Both instruments have a consistent parity price.

**Problem B.** $S_0=100$, $K=90$, riskless gross return 1.05, known dividend PV 2, put $P=5$. Compute the corresponding European call. **Solution:** $C=P+S_0-PV(D)-K/R=5+100-2-85.714286=17.285714$.

**Counterexample.** A trader compares a European call expiring on Friday with an American put expiring one week later and claims arbitrage after observing a gap. The payoff vectors differ in both early-exercise rights and maturity. No exact no-arbitrage identity applies to those unmatched contracts.

## 6. Evidence and implementation workflow

A disciplined parity test aligns contract expiration, strike, exercise style, trading venue, stock-borrow terms and timestamps. Apply bid prices to legs sold and ask prices to legs bought; use the correct borrowing and lending rates if asymmetric. Treat announced dividends, tax treatment and funding as dated cash flows. Measure the distribution of **executable net** spreads, not differences calculated from last-traded mids. Apparent persistent deviations may reveal fees, risk of early assignment, stale quotes or hard-to-borrow stock rather than a hidden theoretical failure.

## Supplement: extracting a synthetic forward and checking carry

Rearranging parity yields the implied forward value in a simple deterministic-rate, no-dividend setting: $F_0=K+(C-P)/D$ where $D=e^{-rT}$. If the call–put spread is 4.761905 in the 100-dollar stock example, $D=1/1.05$ and $F_0=100+4.761905/(1/1.05)=105$, consistent with $S_0R=105$. This is a powerful consistency check because it uses tradeable option prices to infer a carry-adjusted forward price rather than relying directly on a forecast of the stock's future value.

The actual forward contract price and a futures settlement price can differ under stochastic rates because futures are marked to market daily. Thus the textbook futures–forward equivalence is not completely general. Borrow fees and stock-loan rebates also alter the economics of carrying the underlying. In practice one should compare the synthetic forward to a correctly matched executable forward, not to a casual market expectation of the stock's next price. The parity identity constrains no-arbitrage carry, not the physical expected return.


## 7. Source lineage and related articles

The parity identity is an elementary dominance and replication result that pre-dates modern stochastic-volatility calibration. Black and Scholes (1973) and Merton (1973) developed the broader arbitrage approach; Cox, Ross and Rubinstein (1979) give explicit tree valuations. Publication records: [Black–Scholes (1973)](https://doi.org/10.1086/260062), [Cox–Ross–Rubinstein (1979)](https://doi.org/10.1016/0304-405X(79)90015-1). Follow [1997 derivatives chapter](../chapters/1997.md), [no-arbitrage](no-arbitrage.md), [replication](replicating-portfolio.md), [risk-neutral pricing](risk-neutral-pricing.md), and [American early exercise](american-option-early-exercise.md).

**Provenance:** all quotes and prices are hypothetical. The checks test selected numerical parity statements; they do not substitute for verifying live trading costs or an expert audit of all market microstructure claims. This article remains an unreviewed first-pass revision.
