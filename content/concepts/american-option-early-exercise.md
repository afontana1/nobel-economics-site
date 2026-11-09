---
slug: american-option-early-exercise
title: "American options: optimal stopping and early-exercise boundaries"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997]
---

# American options: optimal stopping and early-exercise boundaries

**Definition.** An American option permits exercise at any eligible date up to expiry, unlike a European option which permits exercise only at maturity. Its value is determined by an *optimal stopping problem*: at every eligible date, the holder compares immediate exercise value with the value of continuing to hold the option. The exercise boundary divides states in which surrendering the option is optimal from those in which retaining optionality is more valuable. A contractual right to exercise early is not evidence that exercising is always economically attractive.

## 1. Derive dynamic-programming valuation

In a discrete-time arbitrage-free model, let $V_t(S_t)$ be the value of the American claim and $g(S_t)$ its immediate exercise value. If the next state is $S_{t+1}$ and $Q$ is a correctly specified risk-neutral measure, continuation has value $E_t^Q[M_{t,t+1}V_{t+1}]$ for an appropriate discount factor $M$. When short rates are constant over the step and the market is complete, the Bellman recursion is

$$
V_t(S_t)=\max\left\{g(S_t),e^{-r\Delta t}E_t^Q[V_{t+1}(S_{t+1})]\right\}.
$$

For a put, $g(S)=(K-S)^+$; for a call, $g(S)=(S-K)^+$. At expiry $V_T=g(S_T)$. Backward induction solves the finite tree and implicitly identifies early-exercise nodes. In continuous time, this becomes an obstacle/free-boundary valuation problem; the American price solves a variational inequality with the European pricing operator in the continuation region. These formulations presume a well-defined exercise calendar, settlement, dividends and funding arrangement.

Because early exercise is a *choice*, an American claim cannot be less valuable than the otherwise identical European claim if other contract terms and market prices are consistent:

$$
V_t^{American}\ge V_t^{European}\ge0.
$$

The additional right may be worthless in some states and strictly valuable in others. It is not universally positive at every instant.

## 2. A complete two-step numerical put tree

Consider a **synthetic** two-step binomial stock with $S_0=100$, up multiplier $u=1.2$, down multiplier $d=0.8$, gross risk-free growth $R=1.05$ per step, and strike $K=100$. No dividends are paid, and exercise is allowed at dates 0, 1 and 2. The one-step risk-neutral probability is

$$
q=\frac{R-d}{u-d}=\frac{1.05-0.8}{1.2-0.8}=0.625.
$$

Terminal stock prices are $144,96,64$ with put payoffs $0,4,36$. At the first-step up node $S=120$, immediate put exercise is zero; continuation is $[0.625(0)+0.375(4)]/1.05=1.428571$. Therefore retain the option. At the first-step down node $S=80$, immediate exercise pays $20$, but continuation is

$$
\frac{0.625(4)+0.375(36)}{1.05}=15.238095.
$$

Exercising early is worth more; the put value is 20 at that node. At the root, immediate exercise is zero; the backward-induction value is

$$
V_0=\frac{0.625(1.428571)+0.375(20)}{1.05}\simeq7.993197.
$$

If early exercise were forbidden, the down-node value would stay at $15.238095$, producing a European put worth approximately $6.292517$. The *American premium* in this tree is therefore about $1.700680$. The result follows from precisely stated synthetic parameters; it is not a market premium or a universal percentage.

## 3. Why American calls often should not be exercised early

For a frictionless non-dividend-paying stock with nonnegative interest rates and no market frictions, early exercise of an American call is not optimal. A simple argument uses the European lower bound:

$$
C_t^{European}\ge S_t-Ke^{-r(T-t)}\ge S_t-K\qquad (r\ge0).
$$

The first inequality is call–put parity plus nonnegative put value. The second holds because $e^{-r(T-t)}\le1$. Exercising early gives only $S_t-K$, discarding both time value and the benefit of deferring payment of the strike. Thus selling or retaining the call dominates exercise under these particular conditions. At zero rates, additional qualification about strict dominance matters; at negative rates the simple inequality can reverse. Known dividends, borrow constraints and frictions can change the result.

For a put, exercise produces $K-S_t$ *now*; the cash proceeds can be invested. When the put is deeply in the money, early exercise can outweigh the remaining optional upside. With a non-dividend-paying stock and strictly positive rates, such a region can exist. Higher volatility, all else equal, can raise continuation value and delay exercise, but the boundary need not have a simple constant form.

## 4. Dividend dates, discrete cash flows and settlement

An American call on a dividend-paying stock may optimally be exercised just before an ex-dividend date, because retaining the option can forgo a dividend that an exercised stockholding would collect. This is conditional on the remaining time value, strike funding and expected dividend; not every call just before ex-dividend is an exercise candidate. For a large known discrete dividend, the stock model must treat the expected ex-date price drop and contractual option adjustment accurately.

Professional backtesting should model exercise at actual eligible times, the exercise/assignment process, share delivery or cash settlement, transaction costs and margin. Many quoted exchange options are American; using a European Black–Scholes price directly to compute implied volatility can be materially misleading for deep-in-the-money puts or dividend-sensitive calls. A smooth volatility smile calibrated from such contracts can therefore contain exercise-model errors, not merely volatility risk.

## 5. Counterexamples and robustness

**Counterexample 1 — intrinsic value is not the entire price.** A call has stock price $105$ and strike $100$, so intrinsic value is $5$. If the continuation value is $9$, exercise sacrifices $4$ in option value. The same strike and stock price can give a different answer near a large dividend or with unusual financing rates.

**Counterexample 2 — higher strike alone does not give a constant boundary.** A put exercise boundary depends on maturity, rates, volatility, dividends, and the stochastic process. A statement such as “exercise any put once it is 20% in the money” is not a theorem. Maturity-dependent boundaries and barriers under jumps require numerical techniques or specialized models.

**Research boundary.** Risk-neutral valuation of a stopped claim assumes suitable traded hedges or market completeness. In incomplete markets there may be multiple arbitrage-consistent valuation rules; a single risk-neutral expectation cannot be inferred from no-arbitrage alone. Counterparty risk, exercise limitations and funding constraints modify the holder's true optimal stopping problem.

## 6. Exercises with solutions

**Exercise 1.** In the numerical tree, compute the European and American values and the extra exercise-right value. **Solution:** $6.292517$, $7.993197$, and $1.700680$ respectively. The extra right is exercised only on the first-step down branch under the specified model.

**Exercise 2.** A put node has intrinsic value 18 and discounted expected continuation 16. What is its American value? **Solution:** 18; immediate exercise is optimal at that node. This does not show exercise is optimal one period earlier or at every state.

**Exercise 3.** Why is the American call argument different if a large dividend is imminent? **Solution:** Non-dividend call–put parity no longer supplies the same bound on retaining a call versus holding the stock. Exercising can capture the dividend, possibly overcoming lost time value and strike-financing benefits; calculate both strategies with the ex-date cash flow.

## Primary sources and connected chapters

- Merton (1973), [*Theory of Rational Option Pricing*](https://doi.org/10.2307/3003143): foundations of option valuation and exercise considerations.
- Cox, Ross and Rubinstein (1979), [*Option Pricing: A Simplified Approach*](https://doi.org/10.1016/0304-405X(79)90015-1): discrete-time lattice valuation and backward induction.
- Black and Scholes (1973), [*The Pricing of Options and Corporate Liabilities*](https://doi.org/10.1086/260062): European benchmark and dynamic replication.

See [option contracts](option-contract.md), [risk-neutral pricing](risk-neutral-pricing.md), [put–call parity](put-call-parity.md), [implied volatility](implied-volatility.md) and the [1997 Nobel chapter](../chapters/1997.md). All lattice numbers are **synthetic classroom exercises**, not empirical results from the primary papers.
