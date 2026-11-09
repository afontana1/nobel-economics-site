---
slug: option-contract
title: "Option contracts: payoffs, premiums, exercise and economic exposure"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997]
---

# Option contracts: payoffs, premiums, exercise and economic exposure

**Definition.** An option gives its buyer a contractual right, normally in return for an upfront premium, to buy or sell a specified underlying or settle a specified payoff under stated terms. A *call* benefits from sufficiently high underlying prices; a *put* benefits from sufficiently low prices. The buyer's gross payoff, net profit, exercise right, collateral requirements and risk exposures are distinct objects. An exchange-traded equity option, a physically settled commodity option and an embedded corporate financing option do not have identical operational rules.

## 1. Specify the payoff before discussing value

For a European option at expiry $T$, strike $K$, and stock or underlying settlement price $S_T$, the long-call and long-put payoffs per share are

$$
C_T=(S_T-K)^+,\qquad P_T=(K-S_T)^+,
$$

where $x^+=\max(x,0)$. The writer's contractual terminal payoff is the negative of the buyer's, before premium and any collateral cash flows. If the call costs premium $c_0$ per share, its buyer's terminal *profit measured in expiry-date dollars* when the premium is financed at continuously compounded rate $r$ is

$$
\Pi_T^{call}=\max(S_T-K,0)-c_0e^{rT}.
$$

With no interest on the premium, one often writes $\max(S_T-K,0)-c_0$ as a simple accounting profit. Mixing a time-zero premium and time-$T$ payoff without stating a discount or financing convention is a textbook error. Likewise the premium is **not** an extra payment made to the writer when the option is exercised; it was already paid in the initial purchase.

A European call purchased for $6$ with strike 100 pays 20 when $S_T=120$ but its unfinanced profit is 14, not 20. When $S_T=80$, the payoff is zero and the long buyer loses the $6 premium (ignoring funding). A naked short call can have losses without a finite upper bound in a simple unbounded-stock-price model, even though its writer initially receives $6$.

## 2. No-arbitrage constraints and synthetic positions

Matched European call and put payoffs differ by the underlying minus strike:

$$
(S_T-K)^+-(K-S_T)^+=S_T-K.
$$

For non-dividend-paying stock and a constant risk-free rate under frictionless borrowing and settlement, the value today is

$$
C_0-P_0=S_0-Ke^{-rT}.
$$

This is [put–call parity](put-call-parity.md): it follows from payoff equality, not the assumption of lognormal stock returns. With known dividends, include their present value in the underlying leg. With American exercise, exercise timing may invalidate the same *equality* and requires bounds. Quoting parity as an equality for every style and underlying is incorrect.

A *protective put* consists of a stock plus a long put. At expiry, its payoff is $S_T+(K-S_T)^+=\max(S_T,K)$, providing a gross floor at $K$ before considering the cost of the put and any financing. A *covered call* consists of long stock and short call, yielding $S_T-(S_T-K)^+=\min(S_T,K)$ at expiry. These identities illustrate how options rearrange cash flows rather than creating free returns.

## 3. Worked option balance sheet

Consider a **synthetic** European call and put with $S_0=100$, strike $K=100$, expiry $T=1$, $r=0$ and premiums $C_0=8$, $P_0=8$, consistent with the parity relation at equal strike. With terminal stock prices $80,100,120$, call gross payoffs are $0,0,20$, and put gross payoffs are $20,0,0$. Long-call net profits are $-8,-8,12$; long-put profits are $12,-8,-8$ if premium funding is ignored because $r=0$. These net profit figures show why the option's *breakeven* is different from its strike: the long call breaks even at $S_T=108$.

**A synthetic forward.** Buying the call and selling the put at the same strike gives terminal payoff $S_T-100$, since the two premiums cancel in this constructed zero-rate example. A long call plus a *short* put is not a “risk-free option spread”; it takes stock-like directional risk. With nonzero interest rates, the call–put premium difference reflects the cost of financing the strike.

**Contract multiplier check.** If each option represents 100 shares, one quoted premium of $8$ corresponds to $800$ premium per contract, and terminal call payoff at $S_T=120$ is $2,000$. Confusing per-share and per-contract units creates a 100-fold error. Contract adjustments after splits or special distributions can change deliverables.

## 4. Exercise rights and assignment matter

A European holder cannot normally elect exercise before maturity; an American holder can exercise on eligible earlier dates. An American put's value is the greater of intrinsic exercise payoff and discounted continuation value in a suitable pricing tree. For standard non-dividend-paying stock with nonnegative rates, early exercise of an American call is not optimal in the frictionless benchmark, but substantial known dividends can alter the conclusion. See [American early exercise](american-option-early-exercise.md) for a complete backward-induction example.

An option seller may be assigned following a holder's exercise; settlement can involve delivery of shares or cash. Assignment risk is particularly relevant around ex-dividend dates. Margin and collateral requirements, early-exercise cutoffs, and market hours are exchange- and contract-specific. The mathematical long-option payoff alone is not a full description of trading risk. Option rights can exist in employee compensation, convertible debt and contingent capital, but vesting and transfer restrictions change the valuation problem.

## 5. Risk sensitivities, volatility and hedging limits

The option delta measures a *local change in model price* for a small change in the underlying; gamma measures the curvature. A call delta near 0.5 does not mean a 50% probability of exercise in an arbitrary real-world probability law. In the Black–Scholes benchmark with no dividends, $\Phi(d_2)$ is the *risk-neutral* probability of finishing in the money; $\Phi(d_1)$ is the model call delta. These are different numbers and neither is automatically an observed physical probability.

An option's value depends on time to expiry, expected dividend cash flows, implied volatility, rates, moneyness and contract terms. A held option can lose value even when the underlying moves favorably if time decay or implied volatility moves adversely. A delta hedge is not riskless when trading is discrete, volatility jumps, liquidity dries up, the funding account diverges from model assumptions, or the underlying is not perfectly hedgeable.

## 6. Failure cases and informed use

A *cheap* option premium in dollar terms is not necessarily cheap relative to the distribution of losses; far-out-of-the-money options often have low premiums for a reason. A bull call spread may limit both gain and loss, but it still requires a properly financed and settled position. Options traded on illiquid underlyings can be expensive to transact; a midpoint-marked strategy may not be executable. For empirical option returns, the researcher must specify entry price, assignment, collateral and whether the backtest assumes exercise when beneficial.

A good teaching or research presentation records the style, multiplier, strike, maturity, settlement, dividends, borrow and margin terms *before* calculating payoff or implied volatility. A backtest of option writing should not report premium collected as “income” without subtracting terminal obligations, mark-to-market losses and risk capital. Similarly, an option buyer's maximum loss is often the initial premium, but some positions involve additional settlement or financing exposure.

## 7. Solved exercises

**Exercise 1.** A call costs 4, has strike 95 and stock expiry price 102, with zero interest. Compute gross payoff and net profit. **Solution:** Gross payoff is $102-95=7$ per share, net profit is $7-4=3$. With multiplier 100, the profit is $300$ excluding fees.

**Exercise 2.** A protective put holds one stock share and a strike-90 put. Compute gross terminal value at stock prices 60 and 120. **Solution:** At 60, stock 60 plus put 30 gives 90. At 120, stock 120 plus put zero gives 120. The floor is a gross *payoff*, not a guarantee of profit after paying premiums.

**Exercise 3.** With $S_0=100$, $K=100$, $r=0$ and $P_0=7$, use European put–call parity to compute $C_0$. **Solution:** $C_0-P_0=0$, so $C_0=7$. If the actual market call price were 9 under identical frictionless terms, the quoted package would violate parity.

## Sources and connections

- Black and Scholes (1973), [*The Pricing of Options and Corporate Liabilities*](https://doi.org/10.1086/260062): baseline European call pricing under specified assumptions.
- Merton (1973), [*Theory of Rational Option Pricing*](https://doi.org/10.2307/3003143): derivation of option valuation and exercise properties.
- Cox, Ross and Rubinstein (1979), [*Option Pricing: A Simplified Approach*](https://doi.org/10.1016/0304-405X(79)90015-1): worked discrete replication framework.

See [contingent claims](contingent-claims.md), [put–call parity](put-call-parity.md), [replicating portfolios](replicating-portfolio.md), [option Greeks](option-greeks.md) and the [1997 Nobel chapter](../chapters/1997.md). All premiums and trade examples are **synthetic teaching constructions**; the article is an unreviewed guide, not advice to trade options.
