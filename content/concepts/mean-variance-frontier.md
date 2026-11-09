---
slug: mean-variance-frontier
title: "Mean–variance frontiers: portfolio diversification and constrained efficiency"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1990, 2013]
---

# Mean–variance frontiers: portfolio diversification and constrained efficiency

**Definition.** The mean–variance frontier describes portfolios with the smallest possible return variance for a specified expected return, given a particular set of assets, expected returns, covariance matrix and trading constraints. Its *efficient upper branch* comprises portfolios for which no available alternative offers equal or higher expected return with lower variance. A mathematical frontier is only as economically meaningful as the estimates and investable opportunity set underlying it.

## 1. The optimization problem

For $n$ risky assets, let $w$ be portfolio weights, $\mu$ expected simple returns, and $\Sigma$ their covariance matrix. A fully invested portfolio has $\mathbf1^\top w=1$. Its expected return and variance are

$$
E[R_p]=w^\top\mu,\qquad \operatorname{Var}(R_p)=w^\top\Sigma w.
$$

The target-return frontier solves

$$
\min_w\;w^\top\Sigma w
\quad\text{subject to}\quad
\mathbf1^\top w=1,\;w^\top\mu=\mu_*.
$$

Without short-sale constraints or leverage limits, the Lagrangian first-order condition implies $2\Sigma w=\lambda\mathbf1+\eta\mu$. For nonsingular $\Sigma$, the solution lies in the span of $\Sigma^{-1}\mathbf1$ and $\Sigma^{-1}\mu$. This is why frontier portfolios can be generated from two efficient reference portfolios when the standard regularity conditions hold. With non-negativity limits $w_i\ge0$, the KKT conditions replace the unconstrained formula, and the frontier can have kinks.

The *global minimum-variance* (GMV) portfolio drops the target mean constraint. For invertible covariance,

$$
w_{GMV}=\frac{\Sigma^{-1}\mathbf1}{\mathbf1^\top\Sigma^{-1}\mathbf1}.
$$

A portfolio on the lower branch of the hyperbola is mean–variance inefficient if there exists another portfolio with the same variance and higher expected return. Variance treats upside and downside deviations symmetrically; for skewed or fat-tailed payoffs, it may be a poor stand-alone description of investor risk.

## 2. Derive diversification in a two-asset portfolio

Take assets $A$ and $B$ with standard deviations $\sigma_A,\sigma_B$ and correlation $\rho$. A weight $w$ in $A$ and $1-w$ in $B$ gives

$$
\sigma_p^2=w^2\sigma_A^2+(1-w)^2\sigma_B^2
+2w(1-w)\rho\sigma_A\sigma_B.
$$

Differentiate with respect to $w$, set the result to zero, and solve:

$$
w_A^{GMV}=\frac{\sigma_B^2-\rho\sigma_A\sigma_B}
{\sigma_A^2+\sigma_B^2-2\rho\sigma_A\sigma_B}.
$$

The denominator is the variance of $R_A-R_B$; it is positive unless their returns differ by a constant almost surely. Negative correlation improves diversification, but there is no guarantee that correlation remains stable in a crisis. If $w_A^{GMV}<0$ or $>1$, an unrestricted solution involves shorting one asset; a long-only investor must respect the boundary.

## 3. Fully worked two-asset example

Assume **synthetic** annual statistics: $E[R_A]=6\%$, $E[R_B]=10\%$, $\sigma_A=15\%$, $\sigma_B=25\%$, $\rho=0.20$. The covariance is $0.2(0.15)(0.25)=0.0075$, with variances 0.0225 and 0.0625. The GMV weight in $A$ is

$$
w_A^{GMV}=\frac{0.0625-0.0075}{0.0225+0.0625-0.015}
=\frac{0.055}{0.070}\simeq0.785714.
$$

Thus $w_B\simeq0.214286$. Expected return is approximately $0.785714(0.06)+0.214286(0.10)=6.85714\%$. Portfolio variance is $w_A^2(0.0225)+w_B^2(0.0625)+2w_Aw_B(0.0075)\simeq0.0192857$, so standard deviation is about 13.887%—less than the 15% volatility of asset A. This demonstrates diversification even though the new portfolio holds some of the more volatile asset B.

**Different objective.** An investor requiring expected return 9% faces the equation $0.06w+0.10(1-w)=0.09$, giving $w=0.25$ in A and $0.75$ in B. Its expected return is higher than the GMV portfolio's, but its variance is also higher; that alone does not make it inefficient. Compare it with all feasible allocations at the *same target expected return*.

## 4. Adding a risk-free asset and the tangency portfolio

With unrestricted lending/borrowing at risk-free rate $r_f$ and positive-definite covariance, the risky tangency portfolio (when defined) is proportional to

$$
w_T\propto\Sigma^{-1}(\mu-r_f\mathbf1).
$$

Its weights are normalized to sum to one, provided the normalizing denominator is nonzero. Each investor can combine the tangency portfolio with the risk-free asset in a fraction that depends on risk tolerance. This is two-fund separation, which under additional equilibrium assumptions supports the [CAPM](capital-asset-pricing-model.md). The theory does **not** imply that every investor ought to borrow at the same rate or that the tangency allocation can be estimated precisely.

If borrowing costs exceed lending returns, or short sales and leverage are constrained, there may be no single straight capital-allocation line spanning every investor's optimum. Nontraded labor income, taxes, downside-risk preferences and background risks modify the efficient set. When mean estimates are noisy, optimizing $\Sigma^{-1}\mu$ can produce extremely unstable and concentrated weights.

## 5. Statistical and implementation problems

The main practical challenge is not solving a quadratic program; it is estimating its inputs. Sample means are far noisier than they look over short histories, covariance matrices become ill-conditioned when assets are highly correlated, and optimization magnifies estimation error. A one-percentage-point revision to an expected return can cause a very large change in unconstrained weights. Estimation-window choice, regime shifts, survivorship bias, stale prices and the omission of trading costs can produce a seemingly perfect but infeasible historical frontier.

A credible empirical study distinguishes *ex ante* frontier optimization using only information then available from *ex post* performance computed later. Benchmark portfolios such as equal-weight or minimum-variance can be surprisingly hard to beat out of sample. Robust approaches may shrink estimates, penalize turnover or incorporate explicit constraint uncertainty; these are design choices, not implications of the original Markowitz theorem.


## 6. Decomposing risk contributions

The total variance of a portfolio can also be written as $\sigma_p^2=\sum_i w_i\operatorname{Cov}(R_i,R_p)$. Thus the contribution of asset $i$ to variance is $w_i\operatorname{Cov}(R_i,R_p)$, not simply its standalone variance times its weight. An asset can look risky by itself but reduce total portfolio risk if its covariance with the rest is low or negative. For an interior unconstrained global minimum-variance portfolio, first-order conditions equalize marginal variance contributions with respect to small reallocations that preserve the budget: otherwise shifting a little weight would reduce variance. With binding long-only or sector constraints, the corresponding KKT inequalities replace equality. This provides an operational diagnostic: inspect both marginal contribution and constraints rather than judging holdings solely by their own historical volatility. But estimated covariances can vary precisely when they matter most, so ex-post risk decomposition is not a stable prospective hedge guarantee.

## 7. Exercises and solutions

**Exercise 1.** If two assets each have standard deviation 20% and correlation -1, what 50–50 portfolio volatility results? **Solution:** Variance is $0.25(0.04)+0.25(0.04)+2(0.5)(0.5)(-0.04)=0$. This is perfect cancellation under a fixed -1 correlation and matching variances, not a practical guarantee.

**Exercise 2.** For the synthetic A/B portfolio above, what weight in A gives 8% expected return? **Solution:** Solve $0.06w+0.10(1-w)=0.08$, so $w=0.5$. Variance is $0.25(0.0225)+0.25(0.0625)+0.5(0.0075)=0.025$, standard deviation $\sqrt{0.025}\simeq15.81\%$.

**Exercise 3.** Why is the GMV portfolio potentially more stable to expected-return estimation error than the tangency portfolio? **Solution:** GMV weights depend on the covariance matrix but not on the estimated mean vector. Covariance estimation still matters, yet one major source of input error has been excluded by design.

## Literature and links

- Markowitz (1952), [*Portfolio Selection*](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x): foundational return-variance tradeoff.
- Sharpe (1964), [*Capital Asset Prices*](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x): equilibrium implications of portfolio separation.
- Merton (1971), [*Optimum Consumption and Portfolio Rules in a Continuous-Time Model*](https://doi.org/10.1016/0022-0531(71)90038-X): dynamic portfolio choice beyond a single period.

See [portfolio choice](portfolio-choice.md), [CAPM](capital-asset-pricing-model.md), [factor pricing](factor-pricing.md), [risk-neutral pricing](risk-neutral-pricing.md), and the [2013 Nobel chapter](../chapters/2013.md). All market statistics are **invented classroom parameters**; none represents a historical efficient frontier or verified future investment opportunity.
