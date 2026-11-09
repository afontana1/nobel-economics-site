---
slug: marginal-tax-rate
title: "Marginal and average tax rates: schedules, phaseouts and incentives"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 1998, 2010]
---

# Marginal and average tax rates: schedules, phaseouts and incentives

**Definition.** A **marginal tax rate** is the fraction of an incremental unit of taxable income paid in net taxes, locally $T'(z)$ when the schedule is differentiable. An **average tax rate** is net tax liability divided by income, $T(z)/z$ for positive income. They can differ sharply because rates apply to *bands*, while deductions, refundable credits and benefit phaseouts affect the complete tax–transfer schedule. For deeper policy analysis, see [optimal income taxation](optimal-income-taxation.md), [deadweight loss](deadweight-loss.md), [poverty measurement](poverty-gap-index.md), and [1996](../chapters/1996.md).

## 1. A progressive schedule with correctly separated rates

Consider a synthetic income tax with zero tax on the first 10 income units, 20% on earnings between 10 and 30, and 40% above 30. The tax liability is

$$
T(z)=0.20\max\{0,\min(z,30)-10\}+0.40\max\{0,z-30\}.
$$

At earnings $z=40$, liability is $0.20(20)+0.40(10)=4+4=8$, average rate $8/40=20\%$, and marginal rate $40\%$ for small increases in earnings. Moving from 40 to 41 increases tax by 0.4, not by 40% of the entire 41. A reader who confuses marginal with average rates can wrongly conclude that crossing a bracket causes a sudden fall in total after-tax income. Under a correctly continuous bracket schedule, after-tax income remains continuous at the threshold.

At a kink such as $z=30$, the left and right derivatives differ. It is more accurate to report the rate immediately below and immediately above than to assert that a unique derivative exists at the kink. Notches are different: an eligibility rule can make an entire transfer disappear when income crosses a threshold, producing a discrete loss and possibly nonmonotonic disposable income.

## 2. Transfers can create high effective marginal rates

Suppose earnings $z$ are taxed at 20%, while a social benefit $B(z)=6-0.3z$ is paid for $0\le z\le20$. Household disposable income in this range is $d(z)=z-0.2z+B(z)=6+0.5z$, so an extra unit of earnings raises disposable income by only 0.5. The effective marginal tax rate (EMTR) is therefore $1-d'(z)=50\%$: 20 percentage points from the income tax plus 30 from the benefit withdrawal.

At $z=10$, the benefit is 3, tax is 2, disposable income is $10-2+3=11$. At $z=20$, the benefit has reached zero, tax is 4, disposable income is 16. Over this ten-unit earnings change the household gains five units of spendable income. It would be a mistake to describe the effective marginal rate as the statutory 20% rate alone. Equally, the 50% local rate does not tell us the individual's total average net tax burden; at $z=10$, net tax is $2-3=-1$, so the average *net* rate is negative.

## 3. Behavioral decisions depend on budget geometry

In a simple labor choice, a person selects earnings $z=w\ell$ and leisure so as to maximize utility subject to consumption $c=z-T(z)$. The net-of-tax wage at an interior point is $(1-T'(z))w$. If a smooth preference optimum lies at a tax-schedule kink, a worker may instead bunch at the kink because the incentives differ on the two sides. A notch can create a dominated interval in which earning a little more reduces disposable income, and may encourage avoidance or underreporting.

However, the observed response to a kink does not identify a universal labor-supply elasticity without assumptions about measurement error, optimization frictions and preference heterogeneity. Individuals may be paid fixed salaries, unable to choose hours continuously, unaware of the schedule or constrained by employment contracts. Taxes may affect employment entry more strongly than weekly hours. A model of one smooth marginal rate cannot capture all those choices.

## 4. Marginal versus average incentives in policy debates

The marginal rate is central to the return from the *next* unit of taxable activity. The average rate measures net payment relative to current earnings and matters for distribution, participation and budget incidence. Under a piecewise schedule, two households with the same marginal rate can have very different average liabilities because their income positions and transfers differ. Likewise, a tax-rate reform might leave many people's current payments unchanged but alter the incentives they face when contemplating a raise, a second job or retirement.

For firms and self-employed workers, taxable income differs from economic profits or gross revenue. Deductions and credits can make effective rates depend on investment choice, financing and timing. Marginal effective tax rates on investment are distinct from the tax rate on a worker's extra wage dollar. A coherent comparison states the tax base, person or entity, jurisdiction, year, and whether employer contributions and transfer withdrawal are included.

## 5. Revenue and deadweight effects are not mechanical

For a constant tax $t$ on a responsive base $z(t)$, tax receipts are $R(t)=tz(t)$ and the total derivative is $R'(t)=z(t)+t z'(t)$. The first term is the mechanical effect of raising the rate with the base fixed; the second is the behavioral effect from a changing base. If taxable income decreases as $t$ rises, the second term is negative. But observing that the base moves does not identify how much reflects less production, legal shifting of reported income, migration, or tax evasion.

A complete welfare calculation must account for what the government does with the revenue, whose behavior changes and how changes affect third parties. Some behavioral adjustments are transfers across tax bases rather than net social losses. In addition, a refundable credit may improve participation and reduce poverty while increasing phaseout marginal rates; describing that tension requires both extensive-margin and intensive-margin responses.

## 6. Incidence is not the same as statutory payment

The taxpayer who remits a levy need not bear all of its economic burden. Payroll levies can affect wages, employment or prices depending on labor supply and demand elasticities and institutions. A sales tax formally collected from retailers can be partly passed to purchasers and partly absorbed through sellers' net receipts. This is the economic **incidence** problem, distinct from an accounting of tax brackets. A tax change that increases a nominal wage may not raise real purchasing power if prices and benefits also change.

Distributional reporting should therefore distinguish statutory marginal rates, effective marginal rates, average net tax rates and equilibrium incidence. Analysts should avoid comparing a single headline tax figure across countries when social insurance, consumption taxes and in-kind transfers differ substantially. It is often useful to plot household disposable income against gross earnings, highlighting kinks and notches, rather than presenting only a rate table.

## 7. Empirical implementation and uncertainty

Policy researchers use administrative tax returns, employer records, surveys and reform-based quasi-experiments to estimate responses. Administrative data can measure declared earnings accurately but omit unpaid labor or nonfilers. Survey information can cover households and informal work but be subject to recall errors. The choice of earnings window matters: temporary income shifting around a reform can resemble a durable response. Anticipation may move income before a rate change takes effect.

A robustness plan should compare alternative definitions of taxable income, inclusion or exclusion of payroll contributions, benefit eligibility, household size, and exposure to fiscal notches. Counterfactual simulations need sensitivity to elasticities and enforcement. Since behavioral responses and budgets can be heterogeneous, a single population-average marginal rate may hide large burdens at critical income ranges.

## 8. Exercises with solutions

**A. Tax bands.** In the headline schedule, what is tax at earnings 40? **Solution:** $0.2(20)+0.4(10)=8$; marginal rate 40%, average rate 20%.

**B. Means-tested benefit.** With $B=6-.3z$ and a 20% tax, what is the effective marginal rate for $z$ between 0 and 20? **Solution:** $0.2+0.3=0.5$, or 50%, because the next earnings dollar is partly taxed and partly offsets the benefit.

**C. A tax notch.** If crossing an income threshold makes an entire subsidy disappear instantly, can disposable income fall as earnings rise? **Solution:** yes. That is a *notch*, different from a continuous rate bracket or a smoothly phased-out benefit.

## 9. Research sources and boundary

[Mirrlees (1971)](https://doi.org/10.2307/2296779) models income-tax design when ability is private information; [Diamond and Saez (2011)](https://doi.org/10.1257/jep.25.4.165) connect tax-design mechanisms to policy constraints. The bracket and benefit schedules here are synthetic, not descriptions of current law in any jurisdiction. Their liabilities and rates are checked independently, but actual fiscal incidence and tax responses require jurisdiction-specific data and policy definitions. The exercise is a rigorous teaching benchmark, not legal or personal tax advice.
