---
slug: no-arbitrage
title: "No-arbitrage pricing: linear replication, bounds and market completeness"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# No-arbitrage pricing: linear replication, bounds and market completeness

**Definition.** An arbitrage is an admissible trading strategy with no net initial cost (or a net receipt), a nonnegative terminal payoff in every state, and a strictly positive payoff or initial receipt in at least one relevant state. No-arbitrage says such free gains cannot be available under the specified trading, financing and admissibility rules. The law of one price follows when portfolios can be bought and sold without friction: identical future cash flows must command identical current prices. It is a restriction on relative prices, not a claim that investors forecast correctly or that prices equal welfare value.

## 1. Derive the replicating-price restriction

Assume a single-period economy with a riskless gross return $R>0$, one stock priced $S_0$, and exactly two future stock values $S_u>S_d$. Let a call payoff be $C_u$ after the up move and $C_d$ after the down move. A portfolio of $\Delta$ shares and $B$ invested in the riskless asset today has payoffs

$$
\Delta S_u+RB=C_u,\qquad \Delta S_d+RB=C_d.
$$

Subtracting equations yields $\Delta=(C_u-C_d)/(S_u-S_d)$, while $B=(C_d-\Delta S_d)/R$. The replicating portfolio costs

$$
C_0=\Delta S_0+B.
$$

If the quoted call cost more, short the call and buy the replicating portfolio; if it costs less, buy the call and short the portfolio. Matching terminal payoffs cancel. This trade is an arbitrage only if both legs are tradable, short sales and financing are feasible, and transaction costs do not absorb the price gap. Without those conditions one may observe temporary or persistent pricing wedges.

The stock–bond market itself is arbitrage-free only when $S_d<RS_0<S_u$ in this simple model. Rearranging the replication formula gives $C_0=(qC_u+(1-q)C_d)/R$ with

$$
q=\frac{RS_0-S_d}{S_u-S_d},\qquad 0<q<1.
$$

This $q$ is the unique *risk-neutral* up probability for this complete two-state market, not the actual likelihood of an up move. If the market has more states than independent traded payoffs, replication may fail and only price intervals are obtainable.

## 2. Solved hedge and call price

Choose $S_0=100$, $S_u=120$, $S_d=90$, $R=1.05$, and $K=100$. The call pays $(20,0)$. Thus $\Delta=20/30=2/3$ and $B=(0-(2/3)90)/1.05=-57.142857$. The call price is $(2/3)100-57.142857=9.523810$. The negative bond holding is borrowing, not an omitted cost. Check the two cash-flow identities: at maturity $\Delta(120)+1.05B=80-60=20$, and $\Delta(90)+1.05B=60-60=0$. Meanwhile $q=(105-90)/30=0.5$, so risk-neutral valuation gives $(0.5\cdot20)/1.05=9.523810$.

A common mistake is to treat the hedge ratio as the probability of the up state. The hedge is $0.666667$ shares; risk-neutral probability is $0.5$; physical probability may be any value consistent with security pricing and preferences. These are distinct objects. Another mistake is to discount the *stock value* twice when constructing the hedge; the borrowing position already accounts for interest.

## 3. A second case: static inequalities without replication

For a European call on a non-dividend stock with strike $K$ and nonnegative rates, its payoff is nonnegative and never exceeds $S_T$. Hence, with appropriate trading assumptions, $0\leq C_0\leq S_0$. The call payoff exceeds $S_T-K$, so comparing to a strategy of one share minus a zero-coupon bond paying $K$ gives

$$
\max\{0,S_0-K/R\}\leq C_0\leq S_0.
$$

At $S_0=100$, $K=100$, $R=1.05$, the lower bound is 4.761905, far below the replicated call price 9.523810. This inequality is useful even when a stochastic-process model is unidentified. For dividend-paying stocks, exercise styles, uncertain rates or negative interest rates, the simple textbook inequalities need modification. Static dominance proves a range, not an exact call valuation.

Put–call parity is another purely payoff-based restriction for European options with matched strikes and maturities. Its proof requires consistent dividend and financing assumptions; see [put–call parity](put-call-parity.md). Different expiration settlement conventions can create apparent violations that are not real trades.

## 4. Fundamental theorem, interpretation and obstacles

In finite-state economies, an appropriate no-arbitrage condition corresponds to the existence of a strictly positive linear state-price vector for marketed payoffs. With complete spanning, that vector is unique; with incomplete spanning, multiple positive vectors can exist. In more general dynamic markets, proving the theorem needs admissible strategies, topological regularity and a suitably formulated no-free-lunch condition. Quoting a simple slogan as an unrestricted universal theorem obscures these qualifications.

Arbitrageurs need balance sheets. Margin constraints, capital regulation, hard-to-borrow shares, funding liquidity, collateral haircuts, taxation, settlement risk and bid–ask spreads can prevent theoretically profitable offsets from being implemented. Marked-to-market losses before the strategy matures can trigger forced liquidation even when terminal payoffs match. The empirical exercise is therefore not only to find quoted differences but to verify synchronized executable prices, position limits, cash-flow dates, shorting availability and net profits after costs.

A deterministic identical-payoff comparison also differs from *statistical arbitrage*: a strategy profitable on average may lose money in some states and is not a risk-free violation. Likewise a security's price deviating from a forecast fundamental value does not prove an arbitrage, because the forecast is not a traded replicating portfolio.

## 5. Exercises with solutions

**Problem A.** A call on the same stock has strike 110, so its payoffs are $(10,0)$. Compute replication and price. **Solution:** $\Delta=10/30=1/3$, $B=-(1/3)90/1.05=-28.571429$, and $C_0=33.333333-28.571429=4.761905$. Its risk-neutral price is $0.5(10)/1.05=4.761905$.

**Problem B.** A security costs 4 and guarantees 5 at maturity when $R=1.1$. **Solution:** the riskless present value of 5 is $5/1.1=4.545455$. Buy the underpriced security and finance it by shorting an equivalent bond, if both strategies are feasible. Initial receipt is approximately 0.545455 and terminal payoffs cancel. Without a legally enforceable guaranteed payoff or executable financing rate, the trade need not exist.

**Failure example.** With only a riskless bond traded in three possible states, an unmarketed state-1 disaster claim generally has multiple consistent no-arbitrage values. No-arbitrage cannot manufacture the missing securities needed to identify one price.

## Additional practical test: bid–ask parity bands

A market often quotes an ask price to buy and a bid price to sell. In that setting exact equality of midpoints is not the appropriate arbitrage test: one must show that a strategy bought at the relevant asks and sold at the relevant bids generates a positive initial receipt or zero-cost nonnegative payoff after funding and collateral. Suppose an option has a replicating midpoint value 9.52381 but the option quote is 9.40 bid and 9.70 ask, while the stock–bond hedge costs between 9.30 and 9.80 depending on direction. Overlapping intervals leave no executable arbitrage despite different midpoints. A claim of “mispricing” therefore needs an interval of feasible replication costs rather than one idealized number.

The theory also requires *simultaneous* observations. Comparing yesterday's derivative quote with today's stock price manufactures differences that were never tradable. For dynamic hedges, future fees and state-dependent liquidity costs make a single static interval insufficient; a defensible empirical test should specify the admissible strategy set, execution horizon and worst-case wealth constraints before computing a gain.


## 6. Original research, cross-links and review status

Black and Scholes (1973) and Merton (1973) developed continuous-time contingent-claim pricing; Cox, Ross and Rubinstein (1979) presented a transparent discrete-time procedure; Harrison and Kreps (1979) contributed deeper martingale/arbitrage foundations. Source records: [Black–Scholes](https://doi.org/10.1086/260062), [Cox–Ross–Rubinstein](https://doi.org/10.1016/0304-405X(79)90015-1), [Harrison–Kreps](https://doi.org/10.1016/0022-0531(79)90043-7). Related: [1997 chapter](../chapters/1997.md), [state prices](state-price-density.md), [replication](replicating-portfolio.md), [self-financing hedges](self-financing-hedge.md), [risk-neutral pricing](risk-neutral-pricing.md).

**Source-by-claim note:** the papers motivate distinct theories, not the constructed stock prices in these questions. Assertions about derivatives in real markets require trading feasibility and instrument-specific contractual checks. This is an unreviewed teaching reconstruction; package tests check selected arithmetic, not every theorem.
