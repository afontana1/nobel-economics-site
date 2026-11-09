---
slug: replicating-portfolio
title: "Replicating portfolios: spanning contingent claims and determining prices"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# Replicating portfolios: spanning contingent claims and determining prices

**Definition.** A replicating portfolio combines traded securities so that its future cash flows exactly equal those of a target claim at every relevant state and date. With frictionless trading and admissible shorting, equal cash flows entail equal costs by the law of one price. Replication is stronger than a high historical correlation, a statistical hedge, or an approximate delta hedge. Market completeness means the traded payoff space spans the claims of interest; it is not implied by having many securities listed.

## 1. Linear algebra of spanning

Suppose there are $n$ states at maturity and $k$ marketed assets. Write a matrix $A$ with an $n$-vector of future payoffs for each asset, let $w$ be the quantities held, and let $x$ be a desired contingent-claim payoff. A static replicating portfolio solves

$$
Aw=x,\qquad P(x)=p^\top w,
$$

where $p$ is the vector of current traded-asset prices. If $x$ is in the column span of $A$, replication is feasible. If $A$ has full row rank $n$, every claim in this finite state space can be replicated. If some claims are outside that span, they are *unspanned*: market prices alone do not generally identify their unique values. If there are redundant securities, $w$ need not be unique, but a no-arbitrage market gives the same cost for every exact replicating portfolio.

This matrix perspective is useful for complex cash flows: coupons, stock options, credit derivatives and insurance-like claims can be decomposed by state and date. However, the set of **tradable** strategies matters as much as rank. Regulatory capital and margin constraints can exclude mathematically possible negative positions. A claim that pays at two dates also cannot be replicated by matching only its final total payoff when interim cash requirements differ.

## 2. Derive one-period stock-and-bond replication

Take $S_0=100$, up price $S_u=120$, down price $S_d=90$, and riskless gross return $R=1.05$. A call struck at 100 pays $20$ up and $0$ down. Holding $\Delta$ shares and $B$ units of *money in the bank today* generates $\Delta S_u+RB$ and $\Delta S_d+RB$. Hence

$$
\Delta=\frac{20-0}{120-90}=\frac23,\qquad B=\frac{0-\Delta\cdot90}{1.05}=-57.142857.
$$

The price is $\Delta S_0+B=66.666667-57.142857=9.523810$. At expiry, the stock position pays 80 or 60; repaying $60$ of debt leaves exactly 20 or zero. This is exact replication at the two model states. It remains exact even if the physical probability of the up state changes, provided the allowed securities and their prices are as stipulated. A probability model is *not* needed to price a fully spanned payoff.

Suppose someone offers the call at 12. Selling the expensive call for 12 while buying the replicating portfolio for 9.523810 creates an initial receipt of 2.476190 and equal offsetting terminal cash flows. This is a textbook arbitrage. If selling the option requires collateral that cannot be financed, or available quoted spreads consume the gain, the real strategy may not be implementable. Both sides of a theoretical trade should be specified.

## 3. Replication versus variance-minimizing hedging

If a stock can take three states $S_1=(80,100,130)$ but the only instruments are the stock and a bond, a general nonlinear option payoff cannot be matched in all three states with only two independent positions. One may choose $\Delta$ to minimize expected squared hedging error:

$$
\min_{\Delta,B}E[(X-\Delta S_1-RB)^2].
$$

The normal equations involve physical moments and project the option payoff onto the traded-payoff subspace. A least-squares fit may leave large tail-state losses even when the average error is zero. Such hedging reduces risk without eliminating it; its estimated hedge ratio can change as physical probabilities change. Calling its initial cost the no-arbitrage option price would be unjustified in incomplete markets.

For a concrete failure, let a claim pay $(0,0,30)$ across the three stock states. An affine stock-bond payoff vanishing at 80 and 100 must be zero at 130 too, so it cannot reproduce 30 in the third state. A dynamic strategy may expand the payoff span if information arrives and rebalancing is possible, but not every multi-period market becomes complete merely because trading is frequent.

## 4. Dynamic replication and sources of tracking error

In a continuous-time diffusion with frictionless trading, a smooth option value $V(S,t)$ has price changes approximated by $dV=V_SdS+V_tdt+\tfrac12V_{SS}(dS)^2$. Holding $\Delta=V_S$ shares eliminates the instantaneous diffusion exposure *if* the assumed stock dynamics apply. The remainder must be financed in the riskless account. Derivation of the Black–Scholes PDE demands that strategy be self-financing and that the assumed diffusion is correctly specified. The hedge ratio is state- and time-dependent; holding yesterday's delta is not a continuously replicating strategy.

Transaction costs, discrete hedging, price jumps, stochastic volatility, dividends, and illiquid underlyings break exact replication. A hedge backtest must report cash flows from trading and funding, option settlement, spread paid each rebalance, corporate actions, and the distribution of cumulative P&L. A good fit of marked prices at inception is not proof of a successful dynamic strategy during stressed markets.

## 5. Second solved construction: a digital payoff

In the original two-state example, a digital claim pays 1 up and 0 down. Its hedge is $\Delta=1/(120-90)=1/30$ shares, with bank balance $B=-(90/30)/1.05=-2.857143$. The digital price is $100/30-2.857143=0.476190$. This is also the up-state Arrow price. Multiplying this digital by 20 produces the call, reflecting linearity of replication. In a continuous distribution a digital option generally has additional discontinuity and gap-risk issues; the simple two-state result does not imply a digital can always be hedged accurately close to maturity.

## 6. Assessment with complete solutions

**Question A.** A payoff is $(10,0)$ in the same stock market. Find its price. **Solution:** it is one-half of the call payoff in the worked model, so replication costs $9.523810/2=4.761905$; solving directly gives $\Delta=1/3$, $B=-28.571429$.

**Question B.** There are two equally likely outcomes and only a bond paying $(1,1)$. Can it replicate $(1,0)$? **Solution:** no. Every bond portfolio has a constant payoff in both states. Physical probabilities do not repair missing span. If an independent state-contingent security is introduced, recompute the payoff matrix rank.

**Counterexample.** Two funds can be 99.9% correlated in a sample but have different default or liquidity cash flows. Buying one and shorting the other is a risky spread trade, not a guaranteed arbitrage. Replication requires equality in every allowed state, not merely a high regression $R^2$.

## Further derivation: the cost of redundant strategies

Suppose $w$ and $v$ are two different portfolios that replicate the same payoff: $Aw=Av=x$. Their difference satisfies $A(w-v)=0$, so it delivers zero in every state. If their costs differed, then $p^\top(w-v)\ne0$ would allow a trader to take the zero-payoff portfolio in the direction that provides initial cash, violating no-arbitrage. Hence exact replicators must satisfy $p^\top w=p^\top v$. This argument proves price uniqueness **conditional on replication**, without requiring unique portfolio weights.

It also exposes the limits of calibration. An econometric model can choose one of many portfolios that approximately matches historical prices, but those fitted weights do not establish the true payoff vector equality $Aw=x$ outside the estimation states. Out-of-sample payoff decomposition is more informative than a tiny in-sample tracking error. A trader interested in hedging a catastrophe claim should inspect the residual payoff specifically in catastrophic states; average regression loss can be dominated by frequent, low-damage outcomes and miss the economically important exposure.


## 7. Research, related concepts, audit trail

Black and Scholes (1973) and Merton (1973) used continuous-time replication arguments; Cox, Ross and Rubinstein (1979) made the discrete-tree construction particularly transparent; Harrison and Pliska (1981) treated dynamic trading more formally. Records: [Black–Scholes](https://doi.org/10.1086/260062), [Cox–Ross–Rubinstein](https://doi.org/10.1016/0304-405X(79)90015-1), [Harrison–Pliska](https://doi.org/10.1016/0304-4149(81)90026-0). See [the 1997 Nobel chapter](../chapters/1997.md), [no-arbitrage](no-arbitrage.md), [state prices](state-price-density.md), [delta hedging](delta-hedging.md), and [self-financing strategies](self-financing-hedge.md).

The numbers are intentionally synthetic; neither original-paper market data nor a real hedge portfolio has been independently replicated. The checks test cash-flow equality and pricing arithmetic, not complete dynamic replication in actual markets.
