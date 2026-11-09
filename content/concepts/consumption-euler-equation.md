---
slug: consumption-euler-equation
title: "Consumption Euler equation: marginal utility, risk and asset returns"
related_years: [1978, 1995, 2026]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Consumption Euler equation: marginal utility, risk and asset returns

**Core question.** CRRA Euler first-order condition, stochastic moments and binding-constraint inequality. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## The margin that defines optimal saving

The consumption Euler equation is a first-order condition for shifting a small amount of consumption from today to tomorrow. It is not the assertion that spending is constant or follows a literal random walk under all circumstances. It connects the marginal benefit of consuming now to the discounted expected marginal benefit from future consumption financed by saving. The condition is central to modern macroeconomics and asset pricing because it makes expectations and risk explicit. With multiple assets, one Euler restriction applies to each interior, tradable return; different risks can then imply different prices while respecting a single stochastic discount factor.


## Derivation from optimality

For preferences $E_0\sum_{t=0}^{T}\beta^t u(c_t)$, real asset payoff $R_{t+1}$, and a feasible interior variation that sacrifices $\varepsilon$ units at $t$ to purchase $R_{t+1}\varepsilon$ at $t+1$, the change in expected utility is approximately $-\beta^t u'(c_t)\varepsilon+\beta^{t+1}E_t[u'(c_{t+1})R_{t+1}]\varepsilon$. Its vanishing implies

$$
 u'(c_t)=\beta E_t\left[R_{t+1}u'(c_{t+1})\right].
$$

For CRRA utility $u'(c)=c^{-\gamma}$ the deterministic gross consumption growth factor is

$$
 \frac{c_{t+1}}{c_t}=(\beta R)^{1/\gamma}.
$$

This second expression holds only with known returns and consumption, no shocks, and an interior asset position. Under uncertainty the expectation cannot generally be moved outside the nonlinear marginal-utility function.


## Numerical example and interpretation

Set $\beta=0.96$, $R=1.04$ and $\gamma=2$. Then $\beta R=0.9984$, so deterministic $c_{t+1}/c_t=\sqrt{0.9984}\approx0.99919968$. At $c_t=100$, next-period consumption is approximately $99.91997$. If the gross real return instead increases to $1.06$, the growth factor becomes $\sqrt{1.0176}\approx1.00876162$. The higher return encourages postponement of consumption in this substitution-only example. General equilibrium changes in human wealth and income can offset the substitution effect, so one cannot simply predict aggregate saving from the sign of the interest-rate change.


## Risk, Jensen inequality and precaution

With uncertain consumption, the Euler equation includes $E_t[c_{t+1}^{-\gamma}]$, which is not equal to $E_t[c_{t+1}]^{-\gamma}$. Since marginal utility is convex in consumption for positive $\gamma$, downside risk can increase expected marginal utility even with unchanged average future consumption. This gives a precautionary-saving channel; incomplete insurance and borrowing limits make it more important. Observed assets may carry default, inflation, tax or transaction-cost risk. Econometric work must match the return payoff with the consumer’s information set and the specific consumption aggregator used in the model. A nominal interest rate cannot simply be inserted as a real gross return.


## Borrowing limits and Kuhn–Tucker conditions

If the household would prefer to borrow more but faces a lower bound on assets, the simple equality generally becomes an **inequality**. In the convention where the agent is prohibited from reducing tomorrow’s assets further, current marginal utility can exceed the discounted marginal gain from saving: $u'(c_t)\geq\beta E_t[R_{t+1}u'(c_{t+1})]$. Equality returns away from the binding constraint. This wedge is an economic shadow value rather than evidence of irrational behavior. The [liquidity-constraints](liquidity-constraints.md) and [permanent-income-hypothesis](permanent-income-hypothesis.md) articles work the corresponding two-period budget explicitly.


## Testing: conditional moments, instruments and pitfalls

A common empirical strategy sets moments $E[z_t(u'(c_t)-\beta R_{t+1}u'(c_{t+1}))]=0$ for instruments $z_t$ known at date $t$. Such equations permit GMM estimation, but useful instruments must also be relevant and measured correctly. Small asset-return variation can create weak identification; aggregate consumption data obscure heterogeneity and durables adjustment. Consumption growth may appear predictable because households anticipate earnings or because preferences include habits. Asset-pricing puzzles add restrictions on how high and volatile the stochastic discount factor must be. The [GMM](generalized-method-of-moments.md) and [stochastic discount factor](stochastic-discount-factor.md) entries explore those problems.


## Solved exercises

**Exercise 1.** Derive the deterministic growth factor with logarithmic utility. **Solution:** set $\gamma=1$ to obtain $c_{t+1}/c_t=\beta R$. **Exercise 2.** For $\beta=.96$, $R=1.04$, $\gamma=2$, determine whether consumption rises. **Solution:** since $\beta R<1$, it declines slightly. **Exercise 3.** Why is $E[c^{-2}]$ generally above $E[c]^{-2}$? **Solution:** the function $x\mapsto x^{-2}$ is convex for $x>0$; Jensen’s inequality applies. **Exercise 4.** If borrowing is restricted, is equality automatically true? **Solution:** no; derive the complementary-slackness wedge.


## Research fidelity

[Hall (1978)](https://doi.org/10.1086/260724) studied testable stochastic restrictions under explicit preference and information assumptions. The formula here is a deliberately simplified teaching reconstruction. Related Nobel material appears in [1995](../chapters/1995.md) and [2026](../chapters/2026.md). The checker verifies deterministic examples and sign conventions; it does not replicate Hall’s postwar time-series exercise or resolve the empirical asset-pricing puzzles.

## Further applications and identification safeguards

### Extension: stochastic discount factors and aggregation

The asset-pricing expression $E_t[m_{t+1}R_{t+1}]=1$ follows by defining $m_{t+1}=\beta u'(c_{t+1})/u'(c_t)$. Its interpretation depends on whose marginal utility is relevant and which market trades are feasible. A representative-agent model aggregates heterogeneity under stringent conditions; if some households are at borrowing limits while others save, an aggregate Euler equality may not hold even when every household optimizes. This creates tension between good aggregate fit and a believable microeconomic model. Empirical asset returns also require matching inflation and taxes to consumption timing. An error such as treating an annual rate as a gross monthly return alters the restriction and can manufacture apparent rejection.

### Extension: empirical moment construction

A valid empirical moment multiplies the Euler residual by a variable in the date-$t$ information set. Future income, observed only at date $t+1$, generally cannot serve as an instrument dated $t$. Weak instrument variation can produce extremely uncertain estimates of risk aversion even when a test statistic looks conventional. One should inspect joint confidence sets, the covariance structure, sampling frequency and sensitivity to durable-goods service flows. With missing consumption observations, selection may correlate with income risk and future returns. The derivation is local—based on a feasible infinitesimal saving change—so corner choices and discrete adjustment costs require Kuhn–Tucker conditions. When teaching this equation, always state whether $R$ is risk-free, state contingent or gross of fees, and whether expectations are conditional on information available when the choice was made.

### Additional diagnostic check

Another conceptual pitfall is confusing **expected return** with a sure payoff. For risky assets, the Euler equation contains the covariance of returns with marginal utility; replacing the random return by its mean generally discards the risk adjustment. The asset can command a premium precisely because it pays poorly in states where consumption marginal utility is high. Likewise, transversality and a consistent lifetime budget are needed to rule out paths that satisfy local first-order conditions but accumulate unsustainable obligations. A locally correct Euler equation is necessary, not sufficient, for a globally admissible optimal plan. Testing the theory therefore requires budget feasibility and an empirically defensible information set, not only a statistically insignificant residual.

## Related concepts and study path

[permanent income hypothesis](permanent-income-hypothesis.md) · [liquidity constraints](liquidity-constraints.md) · [stochastic discount factor](stochastic-discount-factor.md) · [generalized method of moments](generalized-method-of-moments.md) · [household risk sharing](household-risk-sharing.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
