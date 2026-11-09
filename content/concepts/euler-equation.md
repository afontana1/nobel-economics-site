---
slug: euler-equation
title: "Intertemporal Euler equation"
status: deep-concept-revision-unreviewed
related_prize_years: [2026, 1995, 2004, 2018]
revision: v2.8
---

# Euler equation: the marginal value of resources across dates

**Definition.** An intertemporal Euler equation is a necessary first-order condition for an **interior optimum** in a dynamic choice problem. It equates the marginal utility foregone by reducing a choice today with the discounted expected marginal gain tomorrow. Euler conditions appear in consumption, capital accumulation, asset pricing, and investment; their specific form depends on preferences, technology, uncertainty, timing and constraints.

## 1. Derivation from a two-date problem

Let a consumer choose $c_0,c_1$ to maximize $u(c_0)+\beta E_0u(c_1)$, where $u'>0,u''<0$ and the real gross return on savings is a known $R>0$. The present-value budget is $c_0+c_1/R=W$. Form the Lagrangian $\mathcal L=u(c_0)+\beta E_0u(c_1)+\lambda(W-c_0-c_1/R)$. Interior first-order conditions imply $u'(c_0)=\lambda$ and $\beta E_0u'(c_1)=\lambda/R$. Eliminating $\lambda$ yields:

$$
u'(c_0)=\beta R E_0u'(c_1).
$$

This equation describes a *marginal trade-off*. It is neither sufficient for optimality without suitable concavity and transversality conditions, nor proof that consumers actually face unconstrained borrowing markets. In a stochastic-return setting replace $\beta R E_0u'$ with $\beta E_0[R_1u'(c_1)]$; generally $E_0[R_1u']\ne E_0R_1 E_0u'$ due to covariance.

### Time and assets

A convenient dynamic budget uses $c_t+b_{t+1}=y_t+R_tb_t$. The value function is $V_t(b_t)=\max_{c_t,b_{t+1}}\{u(c_t)+\beta E_tV_{t+1}(b_{t+1})\}$ subject to the budget. The envelope theorem links $V_t'$ to marginal utility of consumption. Combining the first-order condition for $b_{t+1}$ with the next-period envelope relation produces the multi-period Euler equation. A proper infinite-horizon solution must also rule out unlimited debt financed by new debt; otherwise the budget set is meaningless.

## 2. Examples with different preferences

**Logarithmic utility.** Under certainty, $u(c)=\log c$ implies $c_{t+1}/c_t=\beta R$. With $\beta=.96$ and $R=1.05$, the ratio is $1.008$, a planned .8% increase between dates. This is a deterministic benchmark. Under income risk, log marginal utility appears inside an expectation and the same ratio need not hold for expected consumption.

**Constant relative risk aversion.** With $u(c)=c^{1-\gamma}/(1-\gamma)$, $\gamma>0$, marginal utility is $c^{-\gamma}$. Deterministic growth is:

$$
\frac{c_{t+1}}{c_t}=(\beta R)^{1/\gamma}.
$$

The intertemporal elasticity of substitution is $1/\gamma$ in this simple specification. A greater $R$ tends to encourage substitution toward later consumption, holding income effects and risks fixed. In general equilibrium the same change in the interest rate affects wealth, wages and dividends, so the aggregate response is not just that partial derivative.

**Quadratic utility.** A linear marginal utility can yield $E_tc_{t+1}=c_t$ under $\beta R=1$ and a constant rate. This familiar Hall random-walk result should not be extended to CRRA consumers in uncertainty by changing the utility function silently.

## 3. Borrowing restrictions and Euler inequalities

If $b_{t+1}\ge -B$ binds, the household cannot increase spending by taking additional debt. It may choose the constrained maximum today even when the marginal value of today's consumption exceeds the discounted marginal value of future consumption. Its necessary Kuhn–Tucker relation is:

$$
u'(c_t)\ge \beta E_t[R_{t+1}u'(c_{t+1})],
$$

with equality when the relevant credit restriction is slack. The sign follows by asking whether *saving more* could increase the objective. Since saving is feasible and borrowing more is not, a constrained optimum cannot have a strictly positive gain from additional saving. This distinction is fundamental to empirical tests using household spending growth.

## 4. Euler equations outside household consumption

A firm choosing capital $K_{t+1}$ balances a unit of forgone current resources against the discounted marginal future contribution of capital. In a simple frictionless growth model, the relevant condition is:

$$
1=\beta E_t\left[\frac{u'(c_{t+1})}{u'(c_t)}\big(F_K(K_{t+1},L_{t+1})+1-\delta\big)\right].
$$

This integrates labor, production and depreciation; it is not the same object as a nominal-bond consumption Euler equation. Adjustment costs, taxes, depreciation shocks and imperfect competition add terms. In asset pricing, the stochastic discount factor $m_{t+1}=\beta u'(c_{t+1})/u'(c_t)$ delivers $1=E_t[m_{t+1}R^j_{t+1}]$ for an asset with gross return $R^j_{t+1}$. This restriction links marginal utility risk to expected returns and highlights why replacing an expectation of a product with a product of expectations destroys risk pricing.

## 5. Evidence, limitations and exercises

Tests of Euler equations require a credible information set, correctly timed prices and returns, assumptions about measurement error, and often instruments unrelated to contemporaneous preference shocks. Estimated slopes can be biased by weak instruments, aggregate heterogeneity and changing participation. A time-series correlation between spending growth and interest rates is therefore not a direct estimate of the intertemporal elasticity. Micro studies may distinguish mortgage borrowers, liquid savers and households receiving transfers; aggregation requires careful weighting.

**Exercises.** (1) With $\beta=.98$, $R=1.04$ and $\gamma=2$, planned consumption growth under certainty is $\sqrt{1.0192}-1\approx.955\%$. (2) Show why $E(1/c)\ne1/E(c)$ when $c$ is genuinely random: $1/c$ is convex, so Jensen's inequality gives $E(1/c)>1/E(c)$. (3) If a consumer cannot borrow and today has unusually low income, explain why the Euler inequality may be strict even with rational expectations and optimizing behavior.

**Primary research:** Hall (1978), [DOI](https://doi.org/10.1086/260724); Kydland and Prescott (1982), [original paper record](https://doi.org/10.2307/1913386); Woodford (2003), [publisher](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices). See [2026](../chapters/2026.md) and [2004](../chapters/2004.md). These are instructional derivations, not a claimed independent proof of the referenced authors' full models.

**Related:** [Consumption smoothing](consumption-smoothing.md) · [New Keynesian IS](new-keynesian-is.md) · [Rational expectations](rational-expectations.md) · [Liquidity constraints](liquidity-constraints.md).


## 6. Euler errors, transversality and why a local condition is not a full solution

The Euler equation is a *local* necessary condition on adjacent decisions. Even when it holds, an infinite-horizon choice can be invalid if debt is rolled over forever or resources are left unused when they could increase utility. A standard additional restriction is a transversality or no-Ponzi condition appropriate to the model. In a deterministic representative-agent growth problem with assets $a_{t+1}$, a typical terminal restriction involves $\lim_{T\to\infty}\beta^T u'(c_T)a_{T+1}=0$ under the chosen timing and feasibility convention. This rules out certain explosive asset paths, but the exact condition depends on how wealth and returns are defined.

For an empiricist, an **Euler residual** is the deviation between measured marginal utility today and the discounted expected marginal utility tomorrow. With CRRA preferences and known $R$, one might define:

$$
e_{t+1}=\beta R\left(\frac{c_{t+1}}{c_t}\right)^{-\gamma}-1.
$$

The model predicts $E_t e_{t+1}=0$ at an interior optimum. Yet an analyst observing a realized $e_{t+1}\ne0$ has not refuted optimization; realized shocks make the residual random. The restriction concerns **conditional expectations** with respect to information known at the choice date. A valid instrument $z_t$ measurable at time $t$ implies $E[z_t e_{t+1}]=0$. Weak instruments, nonstationary consumption, imputed prices and aggregation can distort such tests.

## 7. Capital returns, taxes and heterogeneity

If income from saving is taxed, the household's relevant return is the **after-tax** gross real return. In a simple certain nominal environment, a tax on nominal interest does not necessarily translate one-for-one into a tax on real interest when inflation is positive. Firms face different Euler conditions when depreciation allowances, financing premia or adjustment costs matter. A household's apparent borrowing rate can exceed the policy rate by a substantial margin; using the central-bank rate to test that household's Euler equation then imposes a false common opportunity set.

**Extension exercise.** Let $\gamma=2$, $\beta=.96$, and $R=1.05$, so planned deterministic consumption growth is $\sqrt{1.008}-1\approx0.399\%$. Replace $R$ with $1.01$ while holding $\beta$ fixed: growth is $\sqrt{.9696}-1\approx-1.532\%$. Explain why the comparison is only partial equilibrium: changing an economy's interest rate can alter wage income, investment, asset values and inflation simultaneously.

The core discipline is to report *which intertemporal margin is active* and *which constraints are relevant*, rather than using “Euler equation” as a generic signal of mathematical rigor.
