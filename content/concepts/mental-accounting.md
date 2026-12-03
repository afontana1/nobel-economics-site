---
slug: mental-accounting
title: "Mental accounting: budgets, fungibility and self-control"
related_years: [2017]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Mental accounting: budgets, fungibility and self-control

**Definition.** Mental accounting refers to the ways people classify, monitor and evaluate economic gains, losses and spending by categories, sources, purposes or accounts. In a frictionless consumption model, a dollar from any source relaxes the same total budget constraint. In a mental-accounting model, labeled resources can have different perceived marginal uses even when the legal purchasing power is identical. This difference is not always wasteful: categories can support planning and self-control.

## Lineage, questions and neighboring research

Richard Thaler's [1985 article](https://doi.org/10.1287/mksc.4.3.199) combined insights on the mental coding of gains and losses with purchase evaluation and household budgeting. Subsequent work applied these ideas to savings, windfalls, insurance and transaction framing. The [2017 Nobel chapter](../chapters/2017.md) gives historical context. A budget label should not automatically be treated as an observed hard constraint: a renter may protect rent money because missing payment creates high real costs. A carefully designed study must distinguish psychological labels, formal restrictions and sensible earmarking.

## The fungible-money benchmark

Let a household allocate total resources $M$ across groceries $x$, entertainment $y$ and future saving $s$, all priced at one for simplicity. Standard intertemporal choice obeys

$$
 x+y+s=M,\qquad (x^*,y^*,s^*)\in\arg\max_{x,y,s\ge0}\{u(x,y)+\delta v(s)\}.
$$

Under this benchmark an extra $20$ has the same opportunity cost whether it arrives as wages, a refund or a gift, assuming identical taxes, timing, information and restrictions. A label-only effect would require the same true choice set to generate different allocations depending on the account name.

A simple descriptive model introduces category allocations $b_x,b_y,b_s$ and penalty $\phi_j(z_j-b_j)$ for exceeding a mental target. For a differentiable piecewise-quadratic example, define $\phi_y(d)=\kappa\max(d,0)^2/2$. A household maximizing $u(x,y)+\delta v(s)-\phi_y(y-b_y)$ experiences a *psychological marginal cost* $\kappa(y-b_y)$ when entertainment exceeds target $b_y$. That penalty can rationalize a self-imposed cap even when an extra dollar could legally move between categories.

## Worked allocation with soft category costs

Suppose entertainment provides $u(y)=12y-y^2/2$, there is a cash opportunity cost of $4$ per unit, and any spending beyond $b_y=5$ triggers $\kappa=2$. With no penalty the optimum solves $12-y=4$, so $y^*=8$. With the penalty active, the first-order condition is

$$
 12-y-4-2(y-5)=0\quad\Longrightarrow\quad y=6.
$$

The penalty is indeed active since $6>5$. The chosen entertainment quantity drops from 8 to 6. The direct consumption surplus before mental-account penalties changes, but the behavioral interpretation depends on whether the penalty represents welfare-relevant self-control benefit, decision discomfort or merely a reporting convention. It would be incorrect to label the difference in utility a proven social loss without selecting the welfare criterion.

## Transaction utility and reference prices

A shopper may distinguish **acquisition utility**—value of the item minus its actual sacrifice—from **transaction utility**—whether the price seems favorable relative to a reference. A stylized score is $U=v-g(p)+\eta(p^{ref}-p)$ for a purchase with intrinsic value $v$, paid price $p$ and reference price $p^{ref}$. If $v=70$, $p=50$, $p^{ref}=60$, $g(p)=p$ and $\eta=0.5$, acquisition surplus is $20$ and transaction utility adds $5$. This calculation illustrates why a consumer can like a 'deal' independent of product usefulness. Reference prices can be manipulated by misleading comparisons; empirical researchers must examine whether subjects know prevailing prices and whether quality also changes.

Mental accounting also changes risk aggregation. A loss framed as one of many independent daily outcomes may feel worse than the same outcome embedded in annual wealth. However, aggregate risk tolerance also depends on liquidity, insurance, opportunity to rebalance and the time path of consumption. Apparent narrow framing is not a proof of neglect of overall resources.

## Welfare: beneficial rules versus costly rigidity

Budget categories can prevent impulsive overspending, provide information and coordinate household commitments. They may also lead to costly outcomes, such as retaining a low-interest 'vacation' fund while revolving expensive credit-card debt. But even that pattern can reflect loss of credit access, tax treatment, uncertainty or deliberate insurance against emergency spending. Test the actual costs and reasons before classifying behavior as a mistake.

Suppose a person keeps $500 in an account earning 2% while carrying $500 of revolving debt charging 18%, over one year with no fees, taxes or liquidity shocks. The net interest opportunity cost is approximately $(0.18-0.02)500=\$80$. A transfer that pays the debt saves $80 **only under the stated assumptions**; if drawing down the balance removes a valuable emergency buffer, the net welfare change can be smaller or negative. The benchmark is a *cost comparison*, not a command to eliminate all mental accounts.

## Design and evidence

A randomized field study could give equal-sized rebates labeled either 'education' or 'general expenses' while holding legal restrictions constant. Compare spending allocations and total consumption, then follow educational outcomes. If the label shifts spending, it supports a labeling effect in that sample; it does not prove households are worse off. Follow-up interviews may test whether households infer a moral recommendation from the label. A separate experiment can distinguish a *soft mental target* from a *hard contractual lock*. For policy, disclosure of fees and flexible account portability may matter as much as the label itself.

Heterogeneity is central: people with volatile income may use budgeting categories differently from salaried households; families may have shared-account rules that act like informal contracts. External validity across digital apps, cash envelopes and payroll deductions is a research question, not an assumption.

## Heterogeneity and a distributional counterexample

Imagine two households each receiving a $200 rebate. One faces stable wages and pays off an expensive loan; the other faces unpredictable hours and retains $200 in a rent account despite debt. Identical labels need not have identical effects because income uncertainty and the future cost of a missed rent payment differ. A simple experiment that compares spending categories but ignores household liquidity risks may misclassify protective earmarking as inefficient compartmentalization. For an economic evaluation, record outstanding balances, lender penalties, access to replacement credit, family decision rules and shocks after the intervention.

A second issue is fungibility at the **margin**. A household can respond to an education-labeled grant by spending it directly on textbooks while reducing its own previous education spending by the same amount, leaving total spending unchanged. This is displacement or crowd-out rather than a failure of the label to affect bookkeeping. A grant evaluation must measure total expenditure by category, not just transactions charged to the tagged account. The same argument applies to public transfers and charitable donations. These counterexamples explain why financial diaries, balance sheets and longer-term outcomes are often more informative than one-time stated intentions.

## Exercises with answers

**1. Soft spending target.** Repeat the entertainment calculation with $\kappa=1$ and $b_y=5$. **Solution:** $12-y-4-(y-5)=0$ yields $y=6.5$, consistent with being above the target.

**2. Interest accounting.** Retaining $1,000$ at 3% while borrowing $1,000$ at 21% costs how much over one year? **Solution:** about $180$ if rates are simple, balances fixed and no other frictions exist.

**3. Identification.** A holiday-labeled cash gift increases holiday spending. **Solution:** the effect could reflect preferences about the giver's intent, a social obligation, or a category rule; the label alone cannot distinguish them.

## Source-by-claim map and links

- Thaler, [*Mental Accounting and Consumer Choice* (1985)](https://doi.org/10.1287/mksc.4.3.199): core budgeting and transaction-utility concepts.
- [2017 chapter](../chapters/2017.md); [present bias](present-bias.md), [choice architecture](choice-architecture.md), [behavioral welfare](behavioral-welfare.md), [prospect theory](prospect-theory.md).

**Provenance:** All numerical models are pedagogical examples. Publication metadata have been checked; no underlying psychological parameter estimates or trials have been replicated here.
