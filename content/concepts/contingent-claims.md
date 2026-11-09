---
slug: contingent-claims
title: "Contingent claims: state prices, replication and incomplete markets"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997, 2013]
---

# Contingent claims: state prices, replication and incomplete markets

**Definition.** A contingent claim is a contract whose payment varies with a verifiable future state, price, or event. Ordinary insurance, a put option, credit-sensitive corporate debt, inflation-indexed bonds and weather derivatives are examples. A *claim* is a payoff rule; whether that claim has a unique market price depends on traded securities, arbitrage conditions, contract enforceability and the set of states that matter. State-contingent insurance does not become uniquely priced just because its mathematical payoff is clear.

## 1. Construct the payoff space

In a finite economy with $n$ states, write a payoff as a column vector $x=(x_1,\dots,x_n)^\top$. A security portfolio with positions $h$ produces payoffs $Ah$, where $A$ is the matrix of traded-asset payoffs. Its current cost is $p^\top h$, where $p$ contains traded prices. An Arrow claim pays exactly one unit in state $j$ and zero elsewhere. If a full set of Arrow claims can be traded, *state prices* $\pi_j>0$ give

$$
P(x)=\sum_{j=1}^{n}\pi_jx_j=\pi^\top x.
$$

No-arbitrage in a regular finite frictionless model entails positive state prices for the spanned securities. When the rank of the payoff matrix is $n$, every state payoff can be replicated and is uniquely valued. When its rank is less than $n$, there are generally many possible positive state-price vectors consistent with the traded assets; some unspanned claims have *arbitrage bounds* rather than a unique value. Positivity and linearity should not be casually imposed in markets with transaction costs, defaulting intermediaries and collateral constraints.

The connection to a stochastic discount factor is $\pi_j=p_j^{P}m_j$ for strictly positive physical state probabilities $p_j^{P}$ and a positive discount kernel $m_j$. These $p_j^{P}$ describe event frequencies under the chosen economic probability law, not arbitrage-implied state prices. Replacing physical probabilities with state-price weights without a normalization mixes two different objects.

## 2. Work through a complete three-state example

Imagine a **synthetic** economy with one-year states $L,M,H$. A risk-free bond promises $105$ in every state and sells for $100$, implying gross risk-free return 1.05. A traded stock costs $100$ and pays $80,100,130$ in the three states. The state-price equations are

$$
105(\pi_L+\pi_M+\pi_H)=100,
\qquad 80\pi_L+100\pi_M+130\pi_H=100.
$$

There are two price equations for three state prices. Choosing $\pi_M=0.4$ yields $\pi_L\simeq0.2361905$ and $\pi_H\simeq0.3161905$; all are positive, and the weights price both securities. But another positive choice for $\pi_M$ can generate another state-price system that also prices the stock and bond. Thus a digital contract paying $10$ only in state $M$ has one admissible price $10(0.4)=4$ but need not have unique price 4.

To derive the family of prices, let $\pi_M=z$. Then

$$
\pi_H=\frac{100-80(100/105)-20z}{50}
=\frac{10}{21}-0.4z,
\quad \pi_L=\frac{100}{105}-z-\pi_H
=\frac{10}{21}-0.6z.
$$

Positivity requires $z>0$, $\pi_H>0$ and $\pi_L>0$, so in this example $0<z<\min(25/21,50/63)=50/63\simeq0.79365$. Accordingly, the simple digital price $10z$ can range over $(0,7.9365)$ under strict positivity of all state prices. Endpoints may arise as bounds or limits; not every boundary is compatible with strict positive state-price measures. No-arbitrage *alone* cannot narrow the price to one number.

## 3. Replication and the logic of option pricing

When an option's payoff can be written as $Ah$ for some portfolio $h$, pricing it differently from $p^\top h$ gives an arbitrage by purchasing the cheaper payoff and selling the more expensive identical payoff. This is the replication logic behind idealized option-pricing models. A put with strike $K$ on a corporate asset has payoff $(K-V_T)^+$; limited-liability equity with one terminal debt promise has payoff $(V_T-K)^+$. Both are contingent claims, but their market valuation may differ from a naive actuarial expected payoff because prices weight aggregate consumption states differently.

In a one-period *complete* two-state stock-bond economy, the stock and bond span every two-state terminal payoff; replication pins down the call price. In the three-state two-security example above, the absence of a third independent traded security leaves a one-dimensional family of compatible state prices. Introducing a fully traded third independent payoff could complete the market and identify all three prices. If a new traded digital were quoted at $4$, it would restrict $z=0.4$ in the example; quotation accuracy, liquidity and enforceability would still matter in practice.

## 4. Insurance and credit: contracts are not frictionless Arrow securities

An insurance policy that reimburses $10,000$ for a verified loss seems to be a simple binary claim. But the contract may include deductibles, limits, exclusions, claims adjustment and moral hazard, so the legally payable amount is not just a function of exogenous physical damage. When insured behavior changes the distribution of losses, the state space and probabilities are *endogenous*. A textbook state-price formula is not a substitute for incentive-compatible contract design.

Similarly, corporate debt repays a contingent amount after default. Debt priority, bankruptcy court outcomes, restructuring bargains, and recovery delays are contractual and institutional states not captured by a single terminal asset value. The [structural-credit-risk](structural-credit-risk.md) article explains the most stripped-down option representation and its limitations. A default-free nominal bond is contingent on inflation in real consumption units even when its contractual dollar amount is fixed. Thus “risk-free” is always relative to a unit of account and a defined set of states.

## 5. Research and identification cautions

A calibrated risk-neutral distribution cannot be treated as a literal probabilistic forecast without an account of risk preferences and pricing-kernel variation. Inferring state prices from a finite, noisy option cross-section is an ill-posed inverse problem; smoothing restrictions can dominate tail estimates. Bid–ask spreads, non-trading, collateral, and counterparty risk create price intervals rather than exact linear equalities. In dynamic markets the admissibility of trading strategies matters: a mathematically formulated self-financing strategy can still require unbounded borrowing or unrealistic continuous rebalancing.

For empirical studies, document which states are modeled, which payoffs are actually tradable, settlement dates, margin and default arrangements, market completeness assumptions, and the measures of probability. Test prices within executable spreads where possible. A recovered pricing kernel may be a useful *representation* without identifying the true marginal utility of a representative investor.

## 6. Exercises with solutions

**Exercise 1.** In the three-state example, verify the proposed state-price vector with $\pi_M=0.4$. **Solution:** $105(0.2361905+0.4+0.3161905)\simeq100$, and $80(0.2361905)+100(0.4)+130(0.3161905)\simeq100$. Both traded asset prices are reproduced.

**Exercise 2.** If the state-$M$ digital pays 10, why is 4 not its uniquely implied price? **Solution:** The underlying bond and stock generate only two independent payoff equations for three states. Another positive $z$ gives a different price $10z$, still without violating the original two traded prices.

**Exercise 3.** If the firm at maturity has assets of $80$ and owes $100$ under the simple terminal-debt rule, calculate equity, debt and creditor shortfall. **Solution:** Equity is zero, debt receives 80, and the unpaid promise is 20. The relationship is contingent-claim arithmetic, not a forecast of default probabilities.

## Primary sources and connected ideas

- Harrison and Kreps (1979), [*Martingales and Arbitrage in Multiperiod Securities Markets*](https://doi.org/10.1016/0022-0531(79)90043-7): theoretical foundations of pricing and admissible trading.
- Cox, Ross and Rubinstein (1979), [*Option Pricing: A Simplified Approach*](https://doi.org/10.1016/0304-405X(79)90015-1): replication of contingent option payoffs in a simple model.
- Merton (1974), [*On the Pricing of Corporate Debt*](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x): credit liabilities treated as nonlinear contingent claims.

See [state prices](state-price-density.md), [stochastic discount factors](stochastic-discount-factor.md), [no-arbitrage](no-arbitrage.md), [replicating portfolios](replicating-portfolio.md) and the [1997 Nobel chapter](../chapters/1997.md). Numerical states, prices, and bounds above are **constructed teaching quantities**; independent theorem-by-theorem and market-data review is still required.
