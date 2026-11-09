---
slug: social-welfare-function
title: "Social welfare functions: aggregation, inequality aversion and policy choice"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1998, 1996, 2007]
---

# Social welfare functions: aggregation, inequality aversion and policy choice

**Definition.** In normative economics, a **Bergson–Samuelson social welfare function** makes the evaluator's value judgments explicit by assigning a ranking to feasible allocations on the basis of individuals' welfare. This is not the same technical object as an **Arrow social welfare function**, which aggregates individual preference orderings into a social ordering under specified axioms. Confusing these two meanings hides the difference between comparing well-being and designing collective decision rules. Related entries are [Pareto efficiency](pareto-efficiency.md), [social choice](social-choice.md), [optimal taxation](optimal-income-taxation.md), and [1998 welfare and poverty](../chapters/1998.md).

## 1. The planner's normative criterion

Suppose there are $n$ persons with utilities $u_i(x)$ at feasible allocation $x\in X$. A standard normative representation is $W(x)=\Phi(u_1(x),\ldots,u_n(x))$, where $\Phi$ is increasing in each argument if the evaluator respects Pareto improvements. Its exact form embodies social judgments about trade-offs, distribution, uncertainty and whose interests count. In a weighted-utilitarian example,

$$
W(x)=\sum_{i=1}^n\omega_i u_i(x),\qquad \omega_i\ge0.
$$

The weights are not facts estimated by a regression and need not be equal. Even if all weights are equal, cardinal utility normalization matters: replacing an individual's utility by a nonlinear monotone transformation can change a sum of utilities while preserving that individual's preferences. Hence a planner cannot infer a uniquely justified cardinal aggregator from observed market choices alone. Normative measurement requires an ethically and empirically defended interpersonal comparison method.

## 2. Redistribution under concave utility

Take two equally weighted people with private consumption $(10,30)$ and utility $u_i(c_i)=\ln c_i$. With fixed total resources of 40 and no administrative or behavioral costs, total welfare is initially $\ln10+\ln30=\ln300$. Transferring five units from person 2 to person 1 changes the allocation to $(15,25)$ and welfare to $\ln15+\ln25=\ln375$. Since $375>300$, the weighted sum of logs rises even though one person loses consumption. This is **not a Pareto improvement**; it is a gain according to a particular inequality-averse social criterion.

The marginal social values of consumption are $1/c_1$ and $1/c_2$, so moving a small unit from richer to poorer has positive first-order welfare effect when their consumptions differ. Equalizing consumption maximizes the sum of logs in this frictionless example. If the transfer reduces labor supply or requires costly administration, those costs change the conclusion. A redistributive case for a specific tax must therefore compare social gains against incentive and collection costs, not merely invoke diminishing marginal utility.

## 3. Equally distributed equivalent consumption

A common way to summarize inequality is to ask which equally distributed consumption level $c_{EDE}$ yields the same average welfare as the observed distribution under a specified isoelastic utility $u_\varepsilon(c)$. For positive consumption and inequality-aversion parameter $\varepsilon\ne1$, let $u_\varepsilon(c)=c^{1-\varepsilon}/(1-\varepsilon)$. Then

$$
c_{EDE}=\left(\frac1n\sum_i c_i^{1-\varepsilon}\right)^{1/(1-\varepsilon)};
\quad \varepsilon=1:\ c_{EDE}=\exp\left(\frac1n\sum_i\ln c_i\right).
$$

With consumptions 10 and 30 and $\varepsilon=1$, the equally distributed equivalent is the geometric mean $\sqrt{300}\approx17.321$, below arithmetic mean 20. The gap is a welfare-relevant inequality penalty *given the chosen criterion*. At consumptions 15 and 25, it becomes $\sqrt{375}\approx19.365$. It would be misleading to present either number as an objective measure of happiness: the parameter, household equivalence scale, treatment of nonmarket services and cardinal utility assumptions require explicit defense.

## 4. Welfare weights versus social marginal values

Even with a fixed $\omega_i$, a marginal dollar of consumption changes welfare by $g_i=\omega_i u_i'(c_i)$. These **social marginal welfare weights** vary with consumption and other circumstances. For log utility and equal social weights, the person consuming 10 has a marginal social value three times that of the person consuming 30. If tax-benefit policy transfers a dollar from the latter to the former at 20 cents administrative cost, the first-order calculation compares $u_1'(10)$ with the marginal welfare cost and lost recipient resources. More complex models account for tax-base responses and indirect general-equilibrium effects.

Distinguish three claims: (i) distributional weights are normative; (ii) marginal utility estimates are model-based and may use observed choices; and (iii) behavioral elasticities and fiscal costs are empirical. Conflating them can make a political objective appear like a technical economic necessity. Analyses should report sensitivity to alternative social weights, including priority for the worst off or equal opportunity rather than simply equal realized consumption.

## 5. Pareto and compensation tests within welfare analysis

If $W$ is strictly increasing in each individual's utility, a feasible welfare maximum will be Pareto efficient under appropriate continuity and existence conditions. The converse fails: the entire Pareto frontier can contain many allocations, each maximizing some suitably chosen increasing criterion under convexity and support assumptions. A policy that increases total money surplus can nevertheless lower a particular social welfare function if it imposes large losses on people with high social marginal welfare weights.

The tension appears in public projects. Suppose an investment benefits a wealthy group by 100 monetary units and harms a low-income group by 50. Net benefit in money is 50, but the welfare ranking depends on marginal social values and whether compensation occurs. An evaluation that weights poorer people's consumption gains more heavily may reject the uncompensated project. This does not negate the role of aggregate cost–benefit analysis; it shows why **efficiency, distribution and compensation must be reported separately**.

## 6. Collective choice is a different problem

A democracy may aggregate citizens' judgments through votes, deliberation or representation, rather than choosing a welfare formula directly. The [Arrow impossibility result](social-choice.md) describes constraints on aggregating ordinal rankings into one coherent social ordering under universal domain and other axioms. It is not a theorem showing that concave welfare aggregation is mathematically impossible: the normative function above starts from *cardinal* individual welfare numbers and accepts explicit interpersonal comparisons. Those extra data and value judgments evade some ordinal-impossibility premises, while raising their own measurement and legitimacy problems.

Nor does a welfare-maximizing plan automatically satisfy incentive-compatibility constraints. When agents privately know productivity, risks or costs, an unconstrained planner's chosen transfers may be infeasible to implement. [Mirrlees optimal taxation](optimal-income-taxation.md) is an example of *constrained* social welfare maximization: redistribution is desirable under one objective, yet observable earnings respond to taxes and do not perfectly reveal earning ability.

## 7. Evidence, measurement and sensitivity

Policy analyses often substitute income or consumption for welfare because reported happiness, capabilities and lifetime opportunities are difficult to observe on a common scale. These choices can miss household production, disability, unpaid care, housing quality, insecurity and environmental risks. A single-period consumption function does not capture how people value future consumption or exposure to catastrophic loss. Using household totals without adjusting for household size can also skew comparisons. The [capability approach](capability-approach.md) offers a broader informational basis but introduces difficult questions of capability selection and weighting.

A credible welfare report should state the population and time horizon, the welfare metric, the social weights, discounting, anticipated behavioral responses, uncertainty, and which rights or constraints are treated as non-negotiable. It should show at least one sensitivity comparison. No research result about an observed elasticity uniquely determines acceptable ethical weights, and no ethical theory removes the need to estimate actual program consequences.

## 8. Exercises and answers

**A. Equal-weight logs.** Two people consume 10 and 30. Is a costless five-unit transfer toward equality welfare-improving under $W=\ln c_1+\ln c_2$? **Solution:** yes, because the product of consumptions rises from 300 to 375, and the log is increasing.

**B. Equity equivalent.** Find $c_{EDE}$ for the initial distribution with log utility. **Solution:** $\sqrt{10\cdot30}=\sqrt{300}\approx17.321$, smaller than the mean of 20.

**C. Pareto comparison.** Is the transfer in A Pareto-improving? **Solution:** no, the donor becomes worse off. Social-welfare improvement and Pareto improvement are different tests.

## 9. Foundational research and limits

[Bergson (1938)](https://doi.org/10.2307/1881737) presents the classic normative welfare-function framework. [Atkinson (1970)](https://doi.org/10.1016/0022-0531(70)90039-6) investigates how inequality measurement depends on explicit social judgments, while [Mirrlees (1971)](https://doi.org/10.2307/2296779) studies redistribution subject to hidden ability and incentives. This entry uses a synthetic two-person distribution, not estimated welfare weights or an application of a particular government's welfare objective. The algebra is independently checked, but validity of interpersonal comparisons and policy-specific incidence requires further work.
