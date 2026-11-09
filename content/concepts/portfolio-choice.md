---
slug: portfolio-choice
title: "Portfolio choice: risk aversion, dynamic allocation and intertemporal constraints"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997, 2013]
---

# Portfolio choice: risk aversion, dynamic allocation and intertemporal constraints

**Definition.** Portfolio choice is the household or investor problem of selecting risky and safer claims to balance consumption opportunities, expected return, uncertainty and exposure to bad states. The optimum depends on preferences, available assets, income risk, investment horizon, liquidity constraints and the probability law for returns. A one-period mean–variance optimum is a useful benchmark, but portfolio choice in an economic life cycle is a joint saving, insurance and asset-allocation problem.

## 1. One-period expected utility

A simple investor starts with wealth $W_0$, invests fraction $w$ in a risky asset with random gross return $R$, and $1-w$ in a safe claim with gross return $R_f$. Terminal wealth is

$$
W_1=W_0\{wR+(1-w)R_f\}.
$$

An expected-utility investor chooses $w$ to maximize $E[u(W_1)]$. Differentiating at an interior optimum yields

$$
E\left[u'(W_1)W_0(R-R_f)\right]=0.
$$

The marginal utility of wealth weights investment returns *more heavily in bad states*. Thus a risky asset with high arithmetic average return can be undesirable if it loses wealth when the investor most needs consumption. Quadratic mean–variance preferences approximate this problem under explicit assumptions; they do not capture every preference over skewness, fat tails or background risk.

With constraints $0\le w\le1$, the optimality condition becomes a Kuhn–Tucker inequality at a boundary rather than zero interior derivative. Borrowing constraints, collateral needs and emergency liquidity can lead a rational household to hold a lower risky fraction than an unconstrained model suggests.

## 2. Derive the familiar continuous-time risky share

In the simplest Merton-style continuous-time setup, a safe asset earns rate $r$ and risky price follows

$$
\frac{dS_t}{S_t}=\mu\,dt+\sigma\,dW_t,
$$

with constant investment opportunities and CRRA utility $u(W)=W^{1-\gamma}/(1-\gamma)$ for $\gamma>0$ and $\gamma\ne1$ (log utility is the continuous limit). In a pure terminal-wealth problem with no constraints and no labor income, an investor placing fraction $\pi$ of current wealth in the risky asset has wealth drift $r+\pi(\mu-r)$ and diffusion $\pi\sigma$. Applying Itô's lemma to expected power utility, the relevant local optimization term is

$$
\pi(\mu-r)-\frac{\gamma}{2}\pi^2\sigma^2.
$$

Differentiating gives the well-known *myopic demand*:

$$
\pi^*=\frac{\mu-r}{\gamma\sigma^2}.
$$

This result is not a universal asset-allocation recommendation. It assumes a continuous diffusion, no transaction costs, a stationary investment opportunity set, constant risk aversion parameter and unconstrained access to borrowing or shorting. With predictable changes in expected returns, investors may additionally hold *intertemporal hedging portfolios*, which Merton's broader model studies.

## 3. Fully worked allocation examples

**Synthetic case A.** Let risky expected *instantaneous* return $\mu=0.08$, safe rate $r=0.02$, volatility $\sigma=0.20$, and relative risk aversion $\gamma=3$. The benchmark risky share is

$$
\pi^*=\frac{0.08-0.02}{3(0.20)^2}
=\frac{0.06}{0.12}=0.50.
$$

So the unconstrained model invests half of financial wealth in the risky asset. This 50% is not a guaranteed optimal allocation for someone with labor income, taxes or liquidity needs; the parameter values are invented, and even under the exact diffusion model the realized risky investment can lose value.

**Synthetic case B — different risk aversion.** Keeping the opportunity set fixed but raising $\gamma$ from 3 to 6 halves the share to $0.25$. Lowering $\gamma$ to 1 yields $1.5$, implying 150% risky exposure financed partly by borrowing. If the investor faces a no-borrowing constraint, the feasible optimum is at most 100%. Therefore the formula by itself is not a feasible trading instruction.

**Synthetic case C — higher risk.** With $\sigma=0.30$, $\gamma=3$ and the same risk premium of 6 points, the risky fraction becomes $0.06/[3(0.09)]\simeq0.2222$. A volatility increase lowers the myopic fraction, holding expected return and all other inputs fixed. Empirical changes in volatility can coincide with changes in risk premia and so need not generate this comparative static in real data.

## 4. Portfolio choice across the life cycle

Actual financial decisions also allocate consumption across dates. A two-period problem can maximize $u(c_0)+\beta E[u(c_1)]$, subject to a budget linking consumption, saving and portfolio returns. The Euler condition values an incremental risky payoff by its covariance with future marginal utility. In a frictionless optimum, for each freely traded asset

$$
1=E_t\left[\beta\frac{u'(c_{t+1})}{u'(c_t)}R_{i,t+1}\right].
$$

This is the same [stochastic discount factor](stochastic-discount-factor.md) used to price securities from consumption allocations. Constraints introduce wedges: an investor unable to borrow cannot always smooth consumption even if expected returns are attractive. Nontradable labor income can act as implicit exposure to the business cycle; the true risky balance sheet must include this background risk rather than only brokerage-account positions.

Long horizons do not universally justify higher equity shares. The prediction depends on return predictability, state persistence, preferences, liabilities and the rebalancing policy. A household saving for tuition in two years and a pension with inflation-linked liabilities face different consumption risks, even at equal financial wealth. Tail losses and illiquidity can matter more than a sample covariance estimate.

## 5. Rebalancing, dynamic hedging and model uncertainty

A constant target weight is not a buy-and-hold strategy: after market gains the risky weight rises unless shares are sold, and after losses it falls unless new risk is purchased. Rebalancing incurs costs and can be infeasible under price gaps or market closures. The theoretical continuous-time control assumes frictionless adjustment; practical policies must specify a timing or tolerance band, taxes and spreads. Portfolio diversification controls exposure to individual shocks but cannot remove economy-wide risk that is correlated across securities.

The key statistical difficulty is estimation of $\mu$ and $\sigma$: tiny changes in estimated premia can dramatically alter $\pi^*$ because the formula divides by variance. Historical expected returns are uncertain, and a high Sharpe ratio from a short sample may reflect lucky draws. Robust portfolio research reports sensitivity to input beliefs, tail scenarios, parameter uncertainty, borrowing rates and constraint changes. The underlying expected-utility approach is normative only conditional on a specified preference function; it cannot determine each person's risk aversion from data without additional identification.

## 6. Solved exercises

**Exercise 1.** Let $\mu=0.07$, $r=0.03$, $\sigma=0.20$ and $\gamma=2$. Compute the unconstrained risky share. **Solution:** $\pi=0.04/[2(0.04)]=0.5$.

**Exercise 2.** Suppose the same investor must keep at least 70% in the safe asset. What fraction is feasible? **Solution:** A 70% safe minimum implies risky fraction no greater than 30%; with a single risky asset and a positive desired unconstrained share of 50%, the constraint binds at 30%, assuming no other issues.

**Exercise 3.** Why does a constant target 60% equity weight require trading after a large equity price increase? **Solution:** Equity's portfolio share rises above 60% while the safe asset's share falls, so maintaining the target requires selling equity or buying safe assets (subject to contributions and other cash flows). This is a dynamic rule, not buy-and-hold.

## Sources and connections

- Markowitz (1952), [*Portfolio Selection*](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x): portfolio risk-return tradeoffs.
- Merton (1971), [*Optimum Consumption and Portfolio Rules in a Continuous-Time Model*](https://doi.org/10.1016/0022-0531(71)90038-X): continuous-time dynamic portfolio choice.
- Hansen and Jagannathan (1991), [*Implications of Security Market Data for Models of Dynamic Economies*](https://doi.org/10.1086/261749): restrictions connecting marginal utility and traded-asset moments.

See [mean–variance frontier](mean-variance-frontier.md), [CAPM](capital-asset-pricing-model.md), [factor pricing](factor-pricing.md), [consumption smoothing](consumption-smoothing.md), and the [1997 Nobel chapter](../chapters/1997.md). Numerical portfolios are **synthetic teaching illustrations**; the preference model is not individual financial advice or an empirical replication of the primary publications.
