---
slug: delta-hedging
title: "Delta hedging: local risk cancellation, dynamic rebalancing and hedge P&L"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997]
---

# Delta hedging: local risk cancellation, dynamic rebalancing and hedge P&L

**Definition.** Delta hedging offsets the first-order sensitivity of an option or portfolio to moves in an underlying asset. A short option with delta $\Delta$ can be locally hedged with a long position of $\Delta$ units of the underlying, adjusted for contract size. It is distinct from exact, self-financing continuous-time replication, and it does not by itself eliminate gamma, volatility, jumps, borrow-cost or funding risk.

## 1. Build the instantaneous hedge

Let an option have model price $V(S,t)$ and let the underlying follow the idealized diffusion $dS=\mu Sdt+\sigma SdW$. Itô's formula gives

$$
dV=V_SdS+V_tdt+\tfrac12V_{SS}\sigma^2S^2dt.
$$

A short option plus $\Delta=V_S$ shares has value $\Pi=\Delta S-V$ and instantaneous *price-change* exposure $d\Pi=\Delta dS-dV$ when positions are held fixed over the instant. Choosing $\Delta=V_S$ cancels the $dW$ term. The remaining predictable drift in the idealized frictionless setup must be consistent with financing at the riskless rate. Importantly, one cannot use $d(\Delta S)=\Delta dS$ for an arbitrary changing $\Delta$ without recording the cost of trades $S\,d\Delta$. That accounting belongs to the [self-financing condition](self-financing-hedge.md).

For a Black–Scholes European call, $\Delta_C=\Phi(d_1)$ with $d_1=[\ln(S/K)+(r+\sigma^2/2)\tau]/(\sigma\sqrt\tau)$. A long call has positive delta; a short call negative delta; a long put has negative delta. The sign of the shares needed to hedge is determined by the *portfolio* delta. Statements such as “buy the stock to hedge the call” are incomplete until the option position's sign and units are given.

## 2. Contract-level numerical example

Consider a call with $S=K=100$, $r=0.05$, $\sigma=0.20$, and one year to maturity. Its idealized Black–Scholes delta is $\Phi(0.35)\approx0.636831$. A dealer short 10 contracts, each representing 100 shares, has delta $-10(100)(0.636831)=-636.831$ share equivalents. To start with roughly zero first-order underlying exposure, buy 637 shares if only whole shares are possible, or 636.831 in a stylized divisible-share market. Rounding leaves a residual exposure; share borrow and lot-size rules also matter.

The same option has gamma approximately $0.018762$ per share-dollar. Short 1,000 underlying-share equivalents of the call implies position gamma about $-18.762$. A five-dollar stock move produces a second-order short-option loss around $0.5(18.762)(5)^2\approx234.525$ before theta, vega, delta changes and transaction costs. A portfolio can be delta-flat at time zero yet be materially exposed to curvature. This is one reason a delta-neutral trading rule is not a profit guarantee.

## 3. Discrete rebalancing and the gamma/theta tradeoff

In practice hedges are adjusted at specified intervals or thresholds rather than continuously. For a hedge frozen between $t$ and $t+\Delta t$, a second-order option value change is approximately

$$
\Delta V\approx\Delta_t\Delta S+\tfrac12\Gamma_t(\Delta S)^2+\Theta_t\Delta t+\mathrm{Vega}_t\Delta\sigma.
$$

The stock hedge offsets the first term but not the rest. For a short call hedge, the gamma term is a cost after large realized stock moves, while theta can generate income in relatively quiet intervals. Within the Black–Scholes idealization, the theta and gamma terms offset in expectation under the model's volatility and financing assumptions. When realized quadratic variation differs from the implied volatility used for pricing, the realized hedge result can diverge. This is an *exposure decomposition*, not an automatic arbitrage based on implied minus realized volatility.

Increasing the hedge frequency may reduce diffusion tracking errors in an ideal continuous setting, but increases spreads and market impact. Jumps may arrive between any two revisions. Transaction costs and liquidity constraints imply a nontrivial choice of rehedging rule. Delta hedges may also change sharply near expiry or near the strike, where gamma becomes large.

## 4. Second example: delta updates and financing

A trader initially owns a short call and buys $0.60$ shares per option as its hedge. After an up move, call delta rises to 0.75. To restore neutrality, buy another 0.15 share per option. If the market stock price at the rebalance is 105, that extra share purchase costs $0.15(105)=15.75$ per option unit. It is not “free” because the initial hedge was funded; the cash account decreases or borrowing increases by 15.75. After a down move, selling shares generates cash. These adjustments cause the hedge's trading pattern to buy after rises and sell after falls when short gamma. Counting the stock gains while forgetting the changing cash account creates fictitious hedging profits.

The example uses a hypothetical delta change, not one calculated from a specified time and volatility path. It illustrates accounting, not a complete dynamic backtest. A valid performance report would track stock holdings, cash interest, option mark, trading costs, dividends and eventual option settlement under one coherent time series.

## 5. Implementation and empirical checks

Before claiming an effective delta hedge, state whether the target is day-to-day variance, tail loss, inventory-neutral market making, regulatory delta or replication. Different objectives produce different hedge frequencies, stress tolerances and transaction costs. Use executable bid/ask estimates, realistic financing, volatility surface scenarios and position limits. Hedging results should be reported both in model units and cash P&L, with separate attribution to delta, gamma, vega, theta, residual cross terms and discrete jumps.

It is also important to distinguish physical risk exposures from risk-neutral calibration. A delta computed under one volatility smile convention may cease to hedge after the smile changes. Liquidity shocks often raise both hedging expense and volatility, making a backtest that holds spreads fixed particularly misleading. A good empirical study should preserve forecast and hedge timestamps: information observed after the hedge decision cannot be used to select delta retroactively.

## 6. Questions and solutions

**A.** Short five call contracts, 100 shares each, option delta $0.4$. **Solution:** option delta is $-5(100)(0.4)=-200$; buy 200 shares to offset first-order risk. If delta later becomes 0.7, buy another $5(100)(0.3)=150$ shares, financed through the cash account.

**B.** Short-option gamma is $-2$ per one-dollar squared stock move at portfolio scale. Estimate the gamma term for $\Delta S=4$. **Solution:** $\frac12(-2)(16)=-16$ dollars. This is only the quadratic contribution; total P&L includes the initial delta hedge, time, volatility and funding changes.

**Counterexample.** A trader quotes a delta-flat portfolio at close, ignores the weekend and loses money on a Monday gap. The strategy was locally hedged under a smooth-path model, not immune to unhedgeable jump states.

## Additional scenario: why shorter hedge intervals are not always better

Imagine a short-gamma dealer choosing between daily and hourly rebalancing. In a frictionless diffusion, more frequent trading can reduce the part of replication error generated by the difference between actual and continuously updated delta. But if each trade crosses a spread, total execution cost usually rises with turnover. On a volatile announcement day, the two effects can interact: larger stock moves increase gamma-related rehedging volume just when spreads and market impact expand. A realistic optimal frequency is therefore a decision under costs and risk preferences, not a simple mathematical instruction to trade as often as possible.

One can evaluate competing rules with a common set of *precommitted* paths. For each rule, report self-financing option-plus-stock-plus-cash wealth at expiry; mean hedging loss, 95th-percentile loss, turnover, and worst-case financing exposure. Avoid letting a sophisticated rule read realized future volatility to pick its historical hedge threshold. The higher-frequency strategy can have a lower raw tracking-error variance yet worse after-cost average performance. This does not contradict no-arbitrage theory; it uses a different, more realistic feasible trading set.


## 7. Intellectual lineage and further study

Black and Scholes (1973) and Merton (1973) developed diffusion-based option replication. Discrete-time models such as Cox–Ross–Rubinstein (1979) help clarify why hedge ratios depend on payoffs and state-spanning. Original publication links: [Black–Scholes](https://doi.org/10.1086/260062), [Cox–Ross–Rubinstein](https://doi.org/10.1016/0304-405X(79)90015-1). See [1997 chapter](../chapters/1997.md), [Greeks](option-greeks.md), [replicating portfolios](replicating-portfolio.md), [self-financing hedges](self-financing-hedge.md) and [option volatility smiles](option-implied-volatility-surface.md).

These are synthetic exposures and teaching-level Taylor expansions. No historical option hedging performance or event data are reconstructed; claims about empirical effectiveness require additional independently reviewed evidence.
