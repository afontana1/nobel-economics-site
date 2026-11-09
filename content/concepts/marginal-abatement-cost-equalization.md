---
slug: marginal-abatement-cost-equalization
title: "Marginal abatement costs: least-cost environmental targets"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Marginal abatement costs: least-cost environmental targets

**Definition and scope.** Marginal abatement cost (MAC) is the additional real resource cost of reducing one more unit of emissions. For a *given* total emissions-reduction target, least-cost allocation requires equal MAC across active polluters when costs are convex, there are no binding firm-specific constraints, and each unit of the pollutant has the same environmental effect. This is a cost-effectiveness result—not an argument for choosing any particular stringency. See [carbon pricing](carbon-pricing.md), [negative externalities](negative-externalities.md), and the [2018 chapter](../chapters/2018.md).

## 1. Constrained derivation

Let firm $i$ abate $a_i\geq0$ tons at cost $C_i(a_i)$, with $C_i''>0$. Given required aggregate reductions $A$, solve

$$
\min_{a_i\ge0}\sum_i C_i(a_i)\quad\text{subject to}\quad\sum_i a_i\ge A.
$$

Write the Lagrangian $\mathcal L=\sum_i C_i(a_i)+\lambda(A-\sum_i a_i)$. An interior optimum satisfies $C_i'(a_i)=\lambda$ for every firm and $\sum_i a_i=A$. If one firm has MAC 30 and another 10, moving a small reduction from the first to the second lowers aggregate cost while holding emissions constant. This argument fails at corner solutions, where a low-capacity abater may face a hard limit, and under heterogeneous location-specific damage, when one ton's environmental benefit is not equivalent across sources.

## 2. Fully worked two-firm allocation

In an invented example, let $C_1(a_1)=a_1^2$ and $C_2(a_2)=2a_2^2$ (currency units) and require $A=12$ tons. The marginal costs are $2a_1$ and $4a_2$. Therefore $2a_1=4a_2$ and $a_1+a_2=12$, giving $a_1=8$, $a_2=4$, and $\lambda=16$ per ton. Total cost equals $8^2+2(4^2)=96$.

An equal-split requirement ($a_1=a_2=6$) costs $36+72=108$, so allowing inexpensive cross-firm substitution saves 12. A carbon emissions price of 16 makes each firm privately choose precisely those reductions if firms minimize real abatement costs plus payments for remaining emissions and can freely adjust. A tradable cap requiring 12 aggregate reductions can replicate this allocation in the idealized competitive setting. The quantity 12 is imposed by the regulator; cost equalization does not establish that 12 is socially optimal.

## 3. From cost effectiveness to optimal abatement

The socially preferred total reduction must equate the marginal *benefit of abatement* with the marginal cost of achieving it. If damage avoided from aggregate abatement $A$ has benefit $B(A)$, the policymaker chooses $\max_A B(A)-C^*(A)$, where $C^*$ is the minimum cost at each target. The envelope theorem gives $dC^*/dA=\lambda(A)$, so at an interior optimum $B'(A^*)=\lambda(A^*)$. The environmental benefit schedule may be highly uncertain, especially if it depends on climate thresholds or ecosystem services that are not traded.

For the same two firms, an arbitrary constant marginal benefit $B'(A)=20$ would imply $a_1=10$ and $a_2=5$ for $A^*=15$, provided there are no bounds. The resulting total cost is $100+50=150$, while the benefit is $20\times15=300$. Neither the optimal target nor the benefit numbers is an empirical claim: the purpose is to separate **where** abatement occurs from **how much** society should demand.

## 4. Prices, quantities and uncertainty

Suppose actual costs differ from expected costs. A tax fixes an incentive price but lets emissions reductions vary; a cap fixes a quantity but lets the allowance price vary. [Weitzman (1974)](https://doi.org/10.2307/2296698) established a framework comparing expected welfare losses using the relative slopes of marginal damages and abatement costs under uncertainty. It is incorrect to say taxes always dominate or that a cap always wins. A steep marginal-damage curve, especially near a safety threshold, can make quantity assurance valuable; steep marginal abatement costs and relatively flat marginal damages can favor a price instrument in a local approximation. Banking, price floors, collars, and dynamic adjustments complicate this benchmark.

Market power in permit trading can prevent price-taking equalization. Transaction costs may keep high-cost firms from purchasing permits even when it would be mutually beneficial, and large installations can strategically withhold permits. Uncertain measurement can invalidate the simple first-order conditions: claimed reductions from an offset must be additional, persistent and not double-counted. A marginal private *compliance cost* is not necessarily the economy's real resource cost if a policy relies on subsidies, rebates or transfers.

## 5. Environmental heterogeneity and justice

A pollutant that damages neighboring communities should often be weighted by local exposure or toxicity. A spatially explicit planner may solve $\min\sum C_i(a_i)$ subject to a damage-weighted exposure reduction $\sum_i w_i a_i\ge X$. Then interior conditions become $C_i'(a_i)/w_i=\lambda$: *cost per unit of environmental benefit* is equalized, not cost per physical ton. The extra weights require scientific estimation and may themselves be uncertain. The environmental-justice implications cannot be read from total dollar efficiency alone; distributional safeguards or localized standards may be needed.

Reported abatement costs also depend on baseline definitions, discounting, learning curves and whether indirect energy-market changes are included. A firm installing clean machinery may lower future costs through learning, making its short-run MAC higher than its long-run dynamic incremental cost. If a carbon-tax program returns revenue to emission-intensive producers conditional on output, a production subsidy may blunt output changes even while emissions intensity falls. These mechanisms require structural policy design, not just a common price.

## 6. Exercises with solutions

**A.** The same firms must reduce $A=9$ tons. **Solution:** $a_1=6,a_2=3$, $\lambda=12$, cost $36+18=54$. A 50–50 allocation would cost $4.5^2+2(4.5^2)=60.75$.

**B.** Firm 2 cannot abate more than two tons but $A=12$. **Solution:** impose $a_2=2,a_1=10$, total cost $100+8=108$. Equal MAC is not satisfied because the capacity constraint binds; claiming the allocation inefficient merely because MACs differ would ignore feasibility.

**C.** Local exposure weights are $w_1=2,w_2=1$. **Solution:** for equal exposure-adjusted benefits, compare $C_1'/2$ with $C_2'/1$. Equality of unweighted MAC is not the least-cost condition for this modified problem.

## 7. Source attribution and limits

[Weitzman (1974)](https://doi.org/10.2307/2296698) provides the canonical uncertain-cost instrument analysis. [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) places carbon policy in a dynamic economy–climate system. This article's linear/quadratic abatement schedules are invented pedagogy, not published cost curves. The derivation proves a conditional cost-minimization theorem, not the empirical superiority of a policy in any jurisdiction. See [dynamic carbon shadow price](dynamic-carbon-shadow-price.md) for the time dimension and [carbon pricing](carbon-pricing.md) for real-world instrument choices.

## 8. Shadow-price proof with capacity limits and taxes

When there are firm capacities $0\le a_i\le\bar a_i$, a constrained optimizer uses the Kuhn–Tucker conditions. Interior firms equalize $C_i'(a_i)=\lambda$; a firm at maximum feasible abatement can have $C_i'(\bar a_i)<\lambda$, because it would profitably abate more if allowed. A firm kept at zero may have $C_i'(0)>\lambda$, since even the first ton costs more than the common shadow value. The appropriate statement is therefore equality **among unconstrained marginal abaters** and inequality at binding boundaries, not universal equality in every actual market.

$$
C_i'(a_i)-\lambda-\nu_i^{L}+\nu_i^{U}=0,
\quad\nu_i^{L}a_i=0,\quad\nu_i^{U}(\bar a_i-a_i)=0.
$$

If a regulator subsidizes abatement rather than taxing emissions, the same first-order incentive can arise at a chosen payment rate, but total fiscal cost and strategic baseline manipulation differ. It matters whether the subsidy rewards *verified incremental reductions* or merely low emissions conditional on a self-reported baseline. Additionality, leakage and permanence are not algebraic details; they determine whether the credited unit achieves the environmental target. A program can equalize reported marginal compliance costs while failing to equalize genuine real-resource costs.
