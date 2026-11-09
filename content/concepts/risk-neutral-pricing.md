---
slug: risk-neutral-pricing
title: "Risk-neutral valuation: change of measure, replication and limitations"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# Risk-neutral valuation: change of measure, replication and limitations

**Definition.** Risk-neutral pricing expresses the value of a traded payoff as its discounted expectation under a probability measure $Q$ chosen so that discounted traded asset prices are martingales. The adjective *risk-neutral* describes this mathematical pricing measure, not the psychological preferences or physical probabilities of real investors. A suitable equivalent martingale measure is closely linked to no-arbitrage under explicit technical conditions; it is unique for fully spanned marketed claims in a complete model, but may be nonunique in incomplete models.

## 1. Solve a one-step change of measure

Suppose a stock worth $S_0$ becomes $S_u$ or $S_d$ next period and a zero-coupon bond has gross return $R$. Under the pricing measure, expected *discounted* stock appreciation must vanish:

$$
S_0=\frac{qS_u+(1-q)S_d}{R}.
$$

Solving for $q$ yields

$$
q=\frac{RS_0-S_d}{S_u-S_d}.
$$

In the stock example $S_0=100$, $S_u=120$, $S_d=90$ and $R=1.05$, so $q=(105-90)/30=1/2$. This measure prices any contingent payoff spanned by the stock and bond, including a call struck at 100 with outcomes $(20,0)$. Its price is $(0.5\cdot20+0.5\cdot0)/1.05=9.523810$. One can obtain the identical figure by stock–bond replication, with no assumptions about physical transition frequency.

If the actual up probability is $p=0.6$, the physical expected stock payoff is $0.6(120)+0.4(90)=108$. Its expected gross return is 1.08, not 1.05. The difference is a risk premium: changing to $Q$ removes the premium from the *drift used for pricing*, not from investors' actual expected profits. Forecasting the real-world up frequency as $q=0.5$ would confuse distinct economic questions.

## 2. Link the pricing measure to the SDF

Let the physical state probabilities be $p_s>0$ and no-arbitrage state prices $\pi_s>0$. The pricing identity is $P(X)=\sum_s\pi_sX_s$. Normalize the state prices with the risk-free return to obtain $Q_s=R_f\pi_s$. Then

$$
P(X)=\frac{1}{R_f}E_Q[X]=E_P[mX],\qquad m_s=\frac{Q_s}{R_fp_s}.
$$

This is a finite-state change-of-measure formula. Its logic also underlies continuous-time Girsanov changes of drift, but the latter require stochastic-process regularity and should not be claimed from this finite algebra alone. A subtlety is the asset used as numeraire. With a stochastic money-market account, the factor is the random discount $B_t/B_T$ rather than simply $e^{-r(T-t)}$ with a made-up constant interest rate.

The SDF and the measure $Q$ are complementary descriptions. A positive SDF is the payoff-specific marginal price per physical-probability unit; $Q$ rescales these marginal prices to sum to one. Complete-market uniqueness concerns pricing a specified set of contingent claims, not uniqueness of a single economic preference system explaining the kernel.

## 3. Derive Black–Scholes risk-neutral pricing, with caveats

In the idealized Black–Scholes diffusion under the pricing measure,

$$
dS_t=rS_tdt+\sigma S_tdW_t^Q,
$$

with constant $r$, volatility $\sigma$, no dividends and continuous feasible trading. A European call paying $(S_T-K)^+$ costs $e^{-r(T-t)}E_t^Q[(S_T-K)^+]$. The lognormal expectation evaluates to

$$
C=S_t\Phi(d_1)-Ke^{-r\tau}\Phi(d_2),\quad d_1=\frac{\ln(S_t/K)+(r+\sigma^2/2)\tau}{\sigma\sqrt\tau},\quad d_2=d_1-\sigma\sqrt\tau.
$$

The familiar formula is a consequence of a specific lognormal *risk-neutral* law and no-arbitrage replication. It is not a universal price for all option contracts, particularly those exposed to jumps, discrete dividends, early exercise, stochastic rates or hard-to-hedge underlyings.

## 4. An incomplete-market counterexample

If the stock has three terminal states but only itself and one bond trade, there are three unknown positive Arrow prices and only two independent pricing equations. Normalizing to a risk-neutral measure leaves an interval of possible probabilities. A nonlinear derivative whose payoff is not in the stock–bond span then has several no-arbitrage-consistent valuations. Selecting one $Q$ by utility maximization, least squares, entropy minimization or calibration imposes *extra economic or modeling structure*. The phrase “risk-neutral valuation” cannot conceal those assumptions.

For instance, consider a risk-free bond priced at 0.95 with payoffs one in three states. Any triple of positive state prices summing to 0.95 prices the bond. A claim paying only in state 1 may cost anything strictly between zero and 9.5 if its payoff is 10 in that state; $Q$ is not identified without more traded claims. Risk-neutral valuation remains a framework, not an answer to an unspanned-pricing problem.

## 5. Empirical estimation and model risks

Risk-neutral distributions are often inferred by calibrating option models to strike–maturity prices. Practitioners must distinguish model fit from out-of-sample replication, treat dividend yields and forwards consistently, and guard against static arbitrage in interpolated volatility surfaces. Bid–ask ranges can allow many implied distributions. Deep out-of-the-money option quotes may be sparse or stale; tails are therefore particularly model-dependent. Comparing $Q$ with survey beliefs or realized returns gives estimates of risk adjustments only after choices about conditional information, sample timing and forecasting models.

**Second synthetic illustration.** With $R_f=1.05$, $p_u=0.8$, but unchanged no-arbitrage state prices, $Q_u$ remains 0.5 and $m_u=0.5/(1.05\cdot0.8)=0.595238$. The down-state kernel is $0.5/(1.05\cdot0.2)=2.380952$. The stronger economic price on rare down-state wealth explains why $Q_d$ can be larger than its physical probability. Actual risk aversion and consumption behavior would have to justify that kernel in a structural model.

## 6. Exercises, solutions and interpretive checks

**Question A.** With $S_0=80$, terminal values $(100,60)$ and gross riskless rate 1.10, find $q$. **Solution:** $q=(88-60)/(100-60)=0.7$. If strike is 80, the call pays $(20,0)$ and costs $0.7(20)/1.1=12.727273$.

**Question B.** Suppose a claim costs 25 and pays 30 in every state with $R_f=1.2$. Does valuation depend on $Q$? **Solution:** no; $30/1.2=25$ regardless of the measure. For risky payoffs it does, but only a pricing-consistent $Q$ is admissible.

**Failure case.** An option model fitted with a constant volatility may reproduce one at-the-money quote yet systematically misprice downside strikes. The implied $Q$ is then at best model-conditional, not a validated physical prediction. Arbitrage-free pricing does not itself certify forecast accuracy.

## Further interpretation: expected returns and option calibration

A risk-neutral stock distribution is commonly identified from option prices only after a discounting convention and assumptions about how a continuum of option payoffs spans terminal states. A dense set of ideal European call strikes can in principle constrain risk-neutral tail probabilities via derivatives of call prices with respect to strike, but actual markets quote only a finite grid with errors and spreads. The recovered density depends on how no-arbitrage interpolation and extrapolation are handled. A smooth fitted curve is not independently identified evidence about rare disasters beyond observed strikes.

For example, two candidate physical distributions can assign different probabilities to extreme crashes while producing nearly identical prices for available near-the-money options after adjusting their stochastic discount factors. Distinguishing those models might require deep-tail option quotes, additional assets or restrictions on investor preferences. The correct statement is not “options reveal what everyone expects,” but “options help restrict risk-adjusted values of payoff states.” This distinction matters when risk-neutral distributions are used to communicate financial stability, central-bank forecasts or household expectations.


## 7. Literature and cross-references

Black–Scholes (1973) and Merton (1973) developed the continuous-time option-pricing approach; Harrison and Kreps (1979) and Harrison–Pliska (1981) develop the deeper martingale-trading foundation; Cox–Ross–Rubinstein (1979) provide the binomial construction. References: [Black–Scholes](https://doi.org/10.1086/260062), [Harrison–Kreps](https://doi.org/10.1016/0022-0531(79)90043-7), [Cox–Ross–Rubinstein](https://doi.org/10.1016/0304-405X(79)90015-1). Start with [no-arbitrage](no-arbitrage.md), [state prices](state-price-density.md), [SDF](stochastic-discount-factor.md), [1997 Nobel chapter](../chapters/1997.md) and [2013 chapter](../chapters/2013.md).

**Provenance:** the exercises' distributions are invented to expose assumptions. No empirical risk-neutral surface has been estimated and no general martingale-measure theorem is proved in full mathematical generality here. The article remains an unreviewed teaching manuscript.
