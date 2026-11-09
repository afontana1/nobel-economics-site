---
slug: self-financing-hedge
title: "Self-financing trading strategies: cash-account conservation and option replication"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# Self-financing trading strategies: cash-account conservation and option replication

**Definition.** A trading strategy is self-financing when changes in the value of its holdings are paid for entirely by gains, losses and exchanges among assets already in the portfolio, rather than external injections or withdrawals. The condition is central to arbitrage arguments because otherwise a supposed replicating strategy could secretly receive subsidy capital at each rebalance. Self-financing does not mean zero initial investment, no borrowing, zero risk or frictionless cost in actual trading.

## 1. Discrete-time budget accounting

Let $\Delta_t$ be shares held after trading at date $t$, $B_t$ the value invested in a riskless account, and $S_t$ the ex-dividend stock price. Portfolio wealth immediately after trades is $V_t=\Delta_t S_t+B_t$. If the stock has no dividends and the money-market account grows at gross return $R_{t,t+1}$, wealth just before next trading is

$$
V_{t+1}^-=\Delta_t S_{t+1}+R_{t,t+1}B_t.
$$

When the trader resets the position to $\Delta_{t+1}$ shares, self-financing requires

$$
\Delta_{t+1}S_{t+1}+B_{t+1}=V_{t+1}^-,
$$

so the purchase of extra shares $(\Delta_{t+1}-\Delta_t)S_{t+1}$ is offset by a decrease in the bank balance. If there are dividends, their cash proceeds belong on the right-hand side; if there are trading costs, they also reduce cash. Skipping one of these entries creates an accounting identity that may seem to mint wealth.

## 2. Derive continuous-time self-financing

With a money-market account $M_t$ and dollar *units* $\psi_t$ held in that account, wealth is $V_t=\Delta_t S_t+\psi_tM_t$. In the ideal frictionless semimartingale model, self-financing means

$$
dV_t=\Delta_t\,dS_t+\psi_t\,dM_t,
$$

not $dV_t=d(\Delta_t S_t)+d(\psi_tM_t)$ with unfinanced changes in holdings. Integration by parts introduces terms $S_t\,d\Delta_t$ and $M_t\,d\psi_t$ (plus cross-variation terms under general stochastic strategies); self-financing requires that the net trading-rebalance expenses cancel in the appropriate stochastic-integral formulation. For finite-variation strategies the familiar cash transfer expression is particularly transparent. In unrestricted stochastic settings one must specify predictable integrands and integrability rather than treat $S\,d\Delta$ informally.

This distinction is critical for replicating arguments: a candidate delta trajectory that tracks an option's price but requires unrecorded fresh cash is not a valid self-financing replicator. Mathematical existence of a dynamic strategy and practical accessibility under market costs are separate issues.

## 3. A worked one-period hedge balance sheet

Take the two-state stock market used throughout this batch: $S_0=100$, future $(120,90)$, and riskless gross return $1.05$. A call struck at 100 pays $(20,0)$. To replicate one call hold $\Delta_0=2/3$ share and borrow $57.142857$ at date zero. Initial net cost is $(2/3)(100)-57.142857=9.523810$.

At maturity, borrowing repayment is $57.142857(1.05)=60$. In the up state the stock position is worth 80; ending wealth is 20. In the down state it is worth 60; ending wealth is zero. No outside funds enter the hedge between dates. A trader selling a call for 9.523810 and investing the received cash in this position has a zero net *combined* initial cost and zero terminal net position (under the model), but the standalone replication requires initial capital equal to the option premium.

## 4. A two-date rebalance with explicit cash

Suppose a trader holds one share worth 100 and a money-market account of 20, so wealth is 120. After one period the share trades at 110, and the cash has grown to 21 because the account earned 5%. Before rebalancing wealth is 131. The trader sells 0.4 shares for 44 and now holds 0.6 shares worth 66 and a cash account of $21+44=65$. Wealth remains $66+65=131$. This is a self-financing rebalance even though both asset quantities changed.

If the trader instead reported 0.6 shares worth 66 and a cash account of 80, the resulting 146 of wealth would require 15 of external funding; it is not self-financing. A change in the hedge ratio is not itself investment performance. The correct account asks where the cash paid for purchases or received from sales went and whether the timing is internally consistent.

## 5. Link to Black–Scholes replication

Under the frictionless Black–Scholes assumptions, stock dynamics are $dS=\mu Sdt+\sigma SdW$ and the bank account follows $dM=rMdt$. Let the smooth option value be $V(S,t)$, and set $\Delta=V_S$. Itô's lemma gives the option-price dynamics

$$
dV=V_SdS+(V_t+\tfrac12\sigma^2S^2V_{SS})dt.
$$

A self-financing portfolio holding $V_S$ shares and cash $B=V-SV_S$ has change $dV=V_SdS+r(V-SV_S)dt$. Matching drift terms gives

$$
V_t+\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV=0.
$$

The cost of changing delta is funded through the cash account. The PDE derivation is not proof of practical perfect replication when the underlying jumps, volatility is stochastic, borrowing rates differ from deposit rates, transaction costs exist, or continuous trading is infeasible.

## 6. Implementation, limits and empirical claims

A live strategy should record timestamped executions, quantities, stock splits, dividends, borrowing charges, margin flows and option settlements. A clean performance study computes self-financing wealth changes from *tradeable* prices, not from future-informed model deltas. Continuous-time theory typically assumes predictable, sufficiently integrable strategies and excludes doubling strategies that can generate apparent arbitrage under unbounded negative wealth. Without such admissibility conditions, a naïve arbitrage theorem is false or ill-posed.

A realistic strategy with bid/ask spreads loses some wealth whenever it rebalances. Self-financing still holds if transaction fees are deducted from its wealth rather than subsidized externally. The absence of external capital does not imply it can meet a margin call: forced liquidation is a genuine economic constraint that may prevent an otherwise well-defined ideal hedge. The distinction between theoretical financing and operational solvency must remain explicit.

## 7. Exercises with solutions

**A.** Initial holdings: two shares at $50$, cash $30$. Stock rises to $55$, cash to $31.50$. Trader reduces shares to one. **Solution:** pretrade wealth is $110+31.50=141.50$; selling a share produces cash $55$, so posttrade cash is $86.50$, and wealth $55+86.50=141.50$.

**B.** A two-state call hedge holds $0.5$ shares that cost $50$, and a bank position of $-40$. What is its initial net cost? **Solution:** $50-40=10$. Replication requires checking *both* terminal payoffs; initial net cost alone does not prove the payoff matches the derivative.

**Failure case.** A backtest marks a rebalanced portfolio using updated target share holdings but keeps the previous cash balance unchanged. It records phantom wealth. Reconcile the trading cash flow before interpreting any alleged hedging alpha.

## Supplement: dividends, collateral and asymmetric funding

Suppose a stock pays an ex-dividend cash amount $D$ during a rebalancing period. If a trader holds $\Delta$ shares through the record date, the self-financing wealth change must include $\Delta D$ cash. Recording only the price drop from cum-dividend to ex-dividend stock price creates a fictitious trading loss. Stock lending and shorting also change who owes dividend-equivalent payments. A correct replication ledger needs dated entitlements, not only terminal derivative payoffs.

With asymmetric borrowing and lending rates, a hedger cannot generally value every cash position at one common riskless rate. Margin assets may earn a collateral rate while negative cash pays a higher financing charge. This can turn a frictionless unique replication price into a range of feasible transaction prices under funding constraints. The accounting identity remains self-financing when fees and interest are charged to portfolio wealth, but the dynamics are no longer those of the elementary Black–Scholes bank account. A robust test should reconcile broker statements, financing balances and internal trading records before labeling a residual “arbitrage profit.”


## 8. Sources and connections

Black–Scholes (1973) and Merton (1973) used self-financing replication in continuous-time valuation; Harrison and Pliska (1981) placed trading in a more general stochastic-integral setting. Records: [Black–Scholes](https://doi.org/10.1086/260062), [Harrison–Pliska](https://doi.org/10.1016/0304-4149(81)90026-0). See [the 1997 chapter](../chapters/1997.md), [delta hedging](delta-hedging.md), [replicating portfolios](replicating-portfolio.md), [no-arbitrage](no-arbitrage.md), and [option Greeks](option-greeks.md).

These balance-sheet cases and parameter values are synthetic and independently checkable. They are not a full stochastic-calculus proof or empirical evidence of hedge profitability; specialist review remains necessary.
