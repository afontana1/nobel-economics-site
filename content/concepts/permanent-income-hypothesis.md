---
slug: permanent-income-hypothesis
title: "Permanent income: annuity consumption and temporary income shocks"
related_years: [1978, 1992, 2026]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Permanent income: annuity consumption and temporary income shocks

**Core question.** Intertemporal budget, annuity consumption and heterogeneous MPC. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Income is not the consumption budget for one date

The permanent-income hypothesis is a framework for distinguishing transitory changes in receipts from changes in a household’s longer-run command over resources. A family that temporarily receives a bonus may save much of it, while a credible permanent raise may finance a much larger sustained increase in spending. Friedman's 1957 argument was not the claim that actual households always borrow freely or forecast perfectly. It was a theory of why current income and current consumption need not move proportionately. Subsequent optimization models formalized intertemporal consumption and introduced explicit risks, interest rates, and liquidity limits. Unlike a mechanical smoothing rule, permanent income depends on information and discounting.


## Two-period present-value budget

Let assets at date zero be zero, real income $y_0,y_1$, and gross real interest factor $R=1+r$. A household choosing consumption $c_0,c_1$ faces

$$
 c_0+\frac{c_1}{R}=y_0+\frac{y_1}{R}\equiv W.
$$

The right-hand side is present-value wealth: current income plus discounted future income. Under log preferences $\log c_0+\beta\log c_1$, the first-order condition implies $c_1=\beta R c_0$. Substituting produces

$$
 c_0=\frac{W}{1+\beta},\qquad c_1=\frac{\beta R W}{1+\beta}.
$$

Under $\beta=1/R$, consumption is equal across dates. The result requires no binding borrowing constraint, a known budget, an interior optimum, and a commitment to the assumed objective.


## Numerical annuity and MPC

Take $y_0=60$, $y_1=140$, and $R=1.05$ with $\beta=1/1.05$. The equal-consumption solution is $c_0=c_1=203/2.05\approx99.0244$. A temporary bonus of $20$ arriving today raises both consumptions by $21/2.05\approx10.2439$; a bonus of $20$ arriving next year raises them by $20/2.05\approx9.7561$. Thus the date of an income receipt affects its discounted contribution, but both isolated bonuses have a smaller impact on consumption today than their entire cash amount. If the same $20$ arrives in **both** periods, the model raises each date’s consumption by $20$. All these figures are synthetic.


## Uncertainty and consumption innovations

When income is uncertain, permanent resources should reflect the expected discounted path and the consumer’s attitude toward risk. With quadratic preferences, certain restrictions yield a martingale-like consumption process; with CRRA utility the Euler equation disciplines expected *marginal utility*, not necessarily the conditional expectation of consumption itself. Hall’s [1978 analysis](https://doi.org/10.1086/260724) tested whether other observable variables predict consumption changes. Forecastability can arise with changing interest rates, measurement error, precautionary saving, habits or binding constraints. Calling predictable consumption growth a simple rejection of all forward-looking choice models is therefore inaccurate. The relevant result is conditional on information, preferences, asset markets and the empirical proxy for consumption.


## Liquidity and distribution matter

Permanent-resource calculations presume households can transfer spending between periods at a relevant market return. People who cannot borrow against expected wages may consume near their current cash resources even when lifetime expected wealth is high. Households with unstable employment, health costs or uncertain pension rules may rationally hold extra precautionary assets. Households with high wealth can also choose spending paths that vary with mortality and bequest goals. The [liquidity-constraints](liquidity-constraints.md), [consumption-euler-equation](consumption-euler-equation.md), and [household-risk-sharing](household-risk-sharing.md) pages make these departures explicit.


## Empirical evaluation without shortcut inference

A credible test needs high-frequency measured income surprises, not simply realized income changes; households may have anticipated the latter. Survey questions on expectations, event timing, known payment dates and balance sheets help separate shocks from predictable receipts. Measurement errors in both income and expenditure bias estimated pass-through. Aggregating households with different liquid wealth can conceal high marginal propensities to consume among constrained subgroups. Transfer design can also change beliefs about future taxes or benefits. Experimental payment timing identifies a policy-relevant consumption response, not necessarily a structural discount factor. The [2002](../chapters/2002.md) chapter provides additional behavioral cautions.


## Exercises and failure cases

**Exercise 1.** Derive $c_0$ when $\beta=1/R$. **Solution:** substitute $c_1=c_0$ into the budget: $c_0=(Ry_0+y_1)/(R+1)$. **Exercise 2.** With the example above, can the household spend $99.0244$ today? **Solution:** only if it can borrow roughly $39.0244$ against future resources. **Exercise 3.** If a researcher observes an MPC of $0.9$ after an unexpected payment, does that prove present bias? **Solution:** no; a binding borrowing limit, urgent expenditures or unmeasured expenditure commitments could produce a high response.


## Sources and attribution

Primary historical framing: [Friedman (1957), *The Permanent Income Hypothesis*](https://www.nber.org/books-and-chapters/theory-consumption-function/permanent-income-hypothesis). A subsequent optimization and time-series test is [Hall (1978)](https://doi.org/10.1086/260724), relevant to the [2026 chapter](../chapters/2026.md). These sources do not imply that the two-period log example is a literal estimate from a historical household dataset. The present-value arithmetic is verified separately in the release checker; welfare comparisons across actual households require much more evidence.

## Further applications and identification safeguards

### Extension: transitory versus permanent shocks in event studies

Suppose two households report an unexpected $1,000 payment. One expects a one-time rebate, whereas the other learns that annual earnings will permanently rise by that amount. A regression that codes both as the same income shock cannot test the present-value prediction. The analyst must measure information at the announcement date, the duration of the change and the household’s remaining planning horizon. Anticipated income changes may trigger consumption before the deposit reaches an account, so identifying an event date as its cash-settlement date can produce an apparent null response. Conversely, a timing surprise can shift purchases even without changing lifetime wealth if cash-flow constraints bind. Distinguishing these cases requires expectations and liquid-asset data in addition to spending.

### Extension: longer horizons and robustness checks

In an infinite-horizon model, the annuity value depends on a transversality condition, the timing of income, a path of real rates and a feasible borrowing set. Retirement, mortality, taxes and government insurance complicate this budget. A two-period closed form is a useful benchmark because all transfers and interest payments are visible, not because two dates are literally sufficient for empirical work. For empirical sensitivity, estimate results separately by liquid-asset buffer, income volatility, age and access to credit. Repeat calculations with both expenditure and nondurable-consumption definitions. Do not infer welfare from the estimated current marginal propensity to consume alone: a large immediate response can be desirable under acute liquidity needs or reflect low information and adverse borrowing terms. Sensitivity to the announced duration of income changes is particularly diagnostic.

### Additional diagnostic check

A useful teaching diagnostic is to vary the *expected duration* of the income change while keeping its first payment fixed. In the simple present-value model, extending its duration increases wealth and hence current consumption. In a constrained model, the immediate response can remain high regardless of duration. This contrast helps explain why transitory-payment experiments and lifetime earning-surprise studies answer different economic questions. It is also a reminder that a regression of consumption on measured wages is not a clean experiment on permanent income.

## Related concepts and study path

[consumption euler equation](consumption-euler-equation.md) · [consumption smoothing](consumption-smoothing.md) · [liquidity constraints](liquidity-constraints.md) · [household risk sharing](household-risk-sharing.md) · [present bias](present-bias.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
