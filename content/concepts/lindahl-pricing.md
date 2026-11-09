---
slug: lindahl-pricing
title: "Lindahl pricing: personalized public-good cost shares and preference revelation"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 2007, 2009]
---

# Lindahl pricing: personalized public-good cost shares and preference revelation

**Definition.** A Lindahl equilibrium is an idealized allocation of a jointly consumed public good in which households face **personalized marginal prices** whose sum finances the marginal cost. Each household chooses the *same* equilibrium public-good quantity when taking its own price as given. This is not a conventional market with a single posted price; it is a conceptual device for reconciling heterogeneous valuations with resource feasibility. The key links are [public-goods provision](public-goods-provision.md), [Pareto efficiency](pareto-efficiency.md), [budget balance](budget-balance.md) and [2007 mechanism design](../chapters/2007.md).

## 1. Personalized demand for a shared quantity

Let household $i$ have utility $x_i+b_i(G)$, private endowment $m_i$, and personalized per-unit tax price $p_i$. In a price-taking thought experiment its budget is $x_i=m_i-p_iG$. It chooses $G$ to maximize $m_i+b_i(G)-p_iG$. For an interior choice, the marginal benefit equals its own marginal price:

$$
b_i'(G_i)=p_i,\qquad \sum_{i=1}^n p_i=C'(G),\qquad G_1=\cdots=G_n=G^*.
$$

Combining these equations yields $\sum_i b_i'(G^*)=C'(G^*)$, precisely the [Samuelson condition](public-goods-provision.md). The first equation expresses each person's demand; the second requires personalized marginal prices to cover marginal resource cost; the last imposes the feasibility of a *shared* quantity. With linear cost $C(G)=cG$, total price revenue $G\sum_i p_i=cG$ covers cost as well. With nonlinear cost, marginal-cost prices alone need not recover total cost; additional lump-sum financing or a different pricing scheme may be needed.

## 2. A consistent two-household numerical example

Use the same economy as [public-goods provision](public-goods-provision.md): $b_1(G)=12\ln(1+G)$, $b_2(G)=8\ln(1+G)$, and $C(G)=4G$. The efficient collective quantity is $G^*=4$. At this level person 1's marginal valuation is $12/5=2.4$ and person 2's is $8/5=1.6$. Setting personalized prices $p_1=2.4,p_2=1.6$ makes both independently choose $G=4$. Since the prices sum to $4$, collected revenue is $2.4(4)+1.6(4)=9.6+6.4=16$, exactly the production cost.

The gross monetary benefits are $12\ln5\approx19.313$ and $8\ln5\approx12.876$. After personalized payments, their net monetary gains relative to no project are approximately $9.713$ and $6.476$, respectively. Both prefer the project under these preferences and transfers. Notice that equality of *marginal* benefits is neither required nor desirable; the marginal valuations differ, but each matches the personally assigned price.

## 3. How the Lindahl tax shares are determined

The familiar demand diagram places each person's willingness to pay per unit on a vertical axis. For each candidate common $G$, the sum of household marginal valuations gives total marginal willingness to pay. The planner or an idealized pricing process seeks the $G$ at which this sum equals marginal cost. At that quantity, the separate valuations are the candidates' personalized tax rates.

In practice, the pricing authority does not observe private preferences directly. Asking someone what price they are willing to pay is not the same as eliciting truthful values when their answer determines their tax bill. If person 1 pretends to have the weaker valuation function $10\ln(1+G)$, the proposed Lindahl calculation changes both the equilibrium quantity and her assigned share. Under real institutional rules, how that misreport affects her welfare depends on strategic responses and the mechanism. A Lindahl allocation **under truthful preference knowledge** is not by itself a dominant-strategy truthful reporting mechanism.

## 4. Redistribution and participation

Personalized prices divide the cost according to marginal willingness to pay, which can correlate with ability to pay, but the two are not identical. A wealthy household may have high willingness to pay for a flood barrier because it owns valuable property; charging proportionally to marginal values may reinforce unequal burdens or ignore benefits to renters. If utility is not quasi-linear, income changes shift marginal valuations, so redistribution before or after the financing scheme can alter the efficient quantity as well as who pays.

A tax system may separately seek ability-to-pay fairness, insurance, equal citizenship, or protection of low-income households. One can combine Lindahl-style marginal signals with lump-sum rebates in a theoretical economy, but real lump-sum instruments may not exist and preference heterogeneity need not align with observable demographic categories. Lindahl pricing is best understood as a benchmark for **efficiency conditional on distribution**, not a general answer to social justice.

## 5. Incomplete markets and exclusion constraints

If the public good is only partially non-excludable, a provider can charge admission or membership dues. The relevant model may become a club or congestible-goods problem, rather than the Lindahl problem of identical joint consumption. If the good is indivisible—a dam either exists or does not—individual quantities cannot adjust continuously and marginal conditions may be inappropriate. Then compare total valuations with the discrete construction cost, considering future maintenance, risk and participation.

Likewise, if benefits interact with household decisions, e.g. road capacity changes residential location or climate adaptation encourages additional development in risky areas, the marginal benefit functions are endogenous. General equilibrium can also affect wages and land prices, changing the incidence of financing. These complications do not refute the Lindahl idea; they identify the boundary of its static complete-information model.

## 6. Lindahl prices versus truthful mechanisms

A [VCG mechanism](vcg-mechanism.md) asks for reported values and makes a participant pay a charge related to their effect on other participants. Under standard quasi-linear, private-value assumptions, truthful reporting can be a dominant strategy. That incentive property does not imply that VCG transfers will raise exactly the cost of a public project. A simple pivotal-payment example in [budget balance](budget-balance.md) produces a public project with a financing deficit. Lindahl and Groves mechanisms therefore solve different subsets of the overall design problem.

Governments also encounter the costs of administering personalized contributions, privacy limits, legal equal-treatment rules, lobbying and litigation. An efficient marginal price vector found on paper can be politically unattainable. A policy analyst should report at least (i) efficiency of the selected public-good quantity, (ii) aggregate budget requirements, (iii) individual incidence, (iv) truthful-revelation incentives, and (v) administrative feasibility as separate evaluation criteria.

## 7. Exercises with solutions

**A. Different valuations.** Let benefits be $b_1(G)=6\ln(1+G)$ and $b_2(G)=9\ln(1+G)$ with linear cost $3G$. **Solution:** $G^*=4$, with Lindahl prices $p_1=6/5=1.2$, $p_2=9/5=1.8$. They sum to 3; total collections are 12, covering the linear cost.

**B. Convex production cost.** Suppose the efficient level is $G=2$ and the marginal cost is $C'(2)=8$ while the actual cost is $C(2)=10$. If Lindahl prices sum to 8, what happens? **Solution:** collecting $8\times2=16$ exceeds resource cost 10 by 6. Marginal-cost payments alone do not determine the correct total-financing adjustment when costs are nonlinear. For a convex quadratic with no fixed cost this overcollection is possible.

**C. Truthfulness.** Does taking the personalized price as given demonstrate that an individual would report their true benefit function? **Solution:** no. The price-taking demand condition is an optimization result conditional on a quoted price, not an incentive-compatibility proof for the mechanism that sets that price.

## 8. Sources and open scholarly questions

The classic text is [Lindahl, *Just Taxation—A Positive Solution*](https://doi.org/10.1007/978-1-349-23426-4_11), reproduced in the 1958 English collection *Classics in the Theory of Public Finance* from earlier work. [Samuelson (1954)](https://doi.org/10.2307/1925895) supplies the aggregate marginal-value condition, and [Green and Laffont (1979)](https://green.scholars.harvard.edu/publications/incentives-public-decision-making) study preference revelation in public decisions. The numbers, logarithmic utility functions, and misreport illustration here are synthetic; this entry does not claim to reproduce Lindahl's original historical apparatus or solve strategic revelation in general. A full implementation analysis would require a precise message space, transfer rule, equilibrium concept and treatment of participation.
