---
slug: state-price-density
title: "State prices, Arrow securities and the construction of pricing kernels"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# State prices, Arrow securities and the construction of pricing kernels

**Definition.** A state price $q_s$ is the current cost of receiving one unit of the numeraire in state $s$ at a specified future date, and zero in all other states. Its relationship to a *state-price density* depends on how the state space and reference probability measure are specified. In a finite-state model with strictly positive physical probabilities $p_s$, the pricing kernel is $m_s=q_s/p_s$. A risk-neutral probability is instead $Q_s=R_fq_s$ when the discount bond is traded. None of these numbers is automatically the actual probability of the state.

## 1. Derivation from linear pricing and traded claims

Suppose there are $n$ mutually exclusive and exhaustive states tomorrow, and a security pays $X_s$ in state $s$. If one can purchase every Arrow claim, linear no-arbitrage pricing gives

$$
P(X)=\sum_{s=1}^n q_sX_s.
$$

A one-unit riskless claim pays 1 in every state, costs $\sum_s q_s$, and has gross return $R_f=(\sum_s q_s)^{-1}$. Define $Q_s=q_s/\sum_jq_j=R_fq_s$; then $\sum_s Q_s=1$ and

$$
P(X)=\frac{1}{R_f}\sum_s Q_sX_s=E_Q[X]/R_f.
$$

If the actual probability of each state is $p_s>0$, $m_s=q_s/p_s$, so the same price becomes $E_P[mX]$. Thus state prices, risk-neutral expectations and stochastic discount factors are three coordinate descriptions of one positive linear pricing functional, provided the relevant assumptions hold. The word *density* becomes literal in continuous states, where $dQ/dP$ is a Radon–Nikodym derivative and the SDF in a one-period model is $(dQ/dP)/R_f$.

## 2. Solve the Arrow prices from a stock and a bond

Take a stock costing 100 and paying 120 after an up move and 90 after a down move. The cost of a claim paying 1 in either state is $1/1.05$. Let $q_u,q_d$ be Arrow prices. They must solve

$$
120q_u+90q_d=100,\qquad q_u+q_d=1/1.05.
$$

Subtract ninety times the second equation from the first: $30q_u=100-90/1.05=14.285714$, so $q_u=0.476190476$ and $q_d=0.476190476$. In this constructed economy the risk-neutral up probability is $1.05q_u=0.5$ even though the physical up probability can be 0.6. The fact that Arrow prices add to the *bond price*, not to 1, is a frequent accounting error.

**Synthetic option valuation.** A call with strike 100 pays 20 up and zero down. Its price is $20q_u\approx9.523810$. A put pays zero up and 10 down; it costs $10q_d\approx4.761905$. Both results match the replicating-portfolio calculations in [no-arbitrage](no-arbitrage.md) and [put–call parity](put-call-parity.md). No option-pricing model needs the physical probability to obtain those prices in this *complete* two-state market.

## 3. Completeness versus positivity

Write traded payoffs as a matrix $A$ with states as rows, securities as columns, and their prices as a vector $p$. State prices satisfy $A^\top q=p$. If the columns of $A$ span all $n$ states, the pricing vector $q$ is unique (given the traded security prices). If the payoff rank is lower than $n$, the equation can have many positive solutions. The absence of arbitrage places positivity restrictions, but does not turn incomplete markets into complete ones.

For example, with three states and only a riskless bond, prices determine $q_1+q_2+q_3=1/R_f$, leaving many positive triples. A new security paying only in state 1 has an interval of admissible prices unless other assets or economic restrictions narrow it. Arbitrarily assuming equal state prices is **not** a theorem. Likewise, if a purported state price is negative while its Arrow claim is traded and freely shortable, buying that claim at a negative price generates a nonnegative payoff and immediate receipts, an arbitrage.

## 4. Worked incomplete-market price bounds

Suppose only a bond paying one in each of three states trades for $0.95$. A hypothetical claim paying 10 in state 1 and zero elsewhere has price $10q_1$; positivity and $q_1+q_2+q_3=0.95$ imply $0<10q_1<9.5$ if all three Arrow prices are strictly positive. Neither bound is a *unique prediction*; it is a no-arbitrage range in the underspecified market. Add a second traded claim paying $(1,0,1)$ with price 0.55. Then $q_1+q_3=0.55$ and $q_2=0.40$, but the division of 0.55 between states 1 and 3 remains undetermined. An additional independent claim could complete the system. Price uniqueness requires spanning and appropriately constrained trading, not simply an econometric fit.

## 5. Economic interpretation and empirical challenges

Arrow prices compress both event likelihood and the economic marginal value of money delivered in that event. An expensive disaster claim may be expensive because the disaster is likely, because money in disaster is especially valuable, or both. Extracting physical event probabilities from option prices therefore requires a separate risk-premium model or other data. Inferring complete distributions from finite strike grids further requires smoothing, static-arbitrage constraints, dividend treatment and extrapolation. Risk-neutral densities from liquid options are model- and measurement-dependent approximations, not a direct measurement of investors' beliefs.

Discounting also changes with numeraire and maturity. For multiple periods, a density process may be needed; pricing a payoff at maturity $T$ with a time-one density and treating all rates as deterministic can misstate the cash flows. When rates are stochastic, $P_t=E_t^Q[D_{t,T}X_T]$ uses the stochastic discount factor $D_{t,T}$; it cannot generally be simplified to $e^{-r(T-t)}E^Q[X_T]$ with an arbitrary constant $r$.

## 6. Assessment with solutions

**Question A.** A two-state riskless bond costs 0.8, and Arrow prices are $q_1=0.3$, $q_2=0.5$. Derive $R_f$ and risk-neutral probabilities. **Solution:** $R_f=1.25$, $Q=(1.25(0.3),1.25(0.5))=(0.375,0.625)$. The probabilities sum to one although state prices do not.

**Question B.** Actual state probabilities are $(0.25,0.75)$ for the same example. Find the kernel. **Solution:** $m=(0.3/0.25,0.5/0.75)=(1.2,0.666667)$. $E_P[m]=0.25(1.2)+0.75(0.666667)=0.8$, as required. The higher physical probability of state 2 does not force a higher kernel there.

**Counterexample.** In a market with unspanned disaster risk, distinct positive kernels can price every observed asset but assign different values to a novel disaster security. Selecting one density by a smoothness penalty is an *estimation convention*, not evidence of completed markets.

## Additional application: units, maturity and contract specifications

State prices must be assigned to a date and payoff currency. A promise of one euro tomorrow and a promise of one dollar tomorrow are not the same Arrow security; valuing them requires a currency numeraire and exchange-rate-contingent payoffs. Similarly, a claim paying one dollar at the start of a month is not interchangeable with a claim paying at month-end when funding rates matter. The state-price vector is therefore indexed by both maturity and state, and rolling a short-maturity density into a long horizon requires additional dynamic assumptions. Such bookkeeping is central to pricing credit or insurance contracts with intermediate payments.

For a simple alternative market with bond price $0.9$ and state prices $(0.3,0.6)$, the risk-free gross return is $1/0.9=1.111111$ and risk-neutral probabilities are $(1/3,2/3)$. A claim paying $(5,10)$ has value $0.3(5)+0.6(10)=7.5$. Its physical expected payoff could be larger or smaller than $7.5(1.111111)=8.333333$ depending on actual state frequencies. Observing only the price and payoff, without reliable physical probabilities, does not reveal either the expected return or investor risk aversion.


## 7. Attribution and linked research

Arrow–Debreu contingent commodities provide the conceptual lineage, while Harrison and Kreps (1979) formalize arbitrage valuation in multiperiod markets and Harrison and Pliska (1981) extend the continuous-trading theory. See [Harrison–Kreps](https://doi.org/10.1016/0022-0531(79)90043-7) and [Harrison–Pliska](https://doi.org/10.1016/0304-4149(81)90026-0). For the applied connections, read [1997 derivatives pricing](../chapters/1997.md), [2013 asset pricing](../chapters/2013.md), [the SDF](stochastic-discount-factor.md), [risk-neutral pricing](risk-neutral-pricing.md), and [replication](replicating-portfolio.md).

**Source/provenance distinction:** the historical papers justify particular frameworks, not these invented state prices or bounds. Those are teaching constructions. No real option surface or archival state-price data were reestimated, and all theorems remain subject to specialist assumptions and academic review.
