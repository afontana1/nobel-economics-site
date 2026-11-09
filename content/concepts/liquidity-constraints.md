---
slug: liquidity-constraints
title: "Liquidity constraints: borrowing limits, consumption and welfare"
related_years: [1978, 1992, 2026]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Liquidity constraints: borrowing limits, consumption and welfare

**Core question.** Binding credit limit, Euler wedge, marginal spending and identification. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Why future earnings are not liquid wealth

A household can be solvent in present-value terms yet unable to finance an expense today because it cannot borrow against future labor income. A liquidity constraint is a restriction on borrowing or the convertibility of assets into immediate spending power. It is distinct from low lifetime wealth, though the two often overlap. Limits may arise from default risk, collateral, legal restrictions, incomplete records, market power or lenders’ inability to enforce future repayments. When binding, a household’s optimal consumption path differs from the familiar permanent-income annuity. A high response to temporary income may be rational rather than evidence of impatience.


## Constrained two-period program

Let initial and future incomes be $y_0,y_1$, gross interest $R$, and net borrowing today $b$ with $0\leq b\leq\bar b$. Then $c_0=y_0+b$ and $c_1=y_1-Rb$. With log preferences $\log c_0+\beta\log c_1$, an unconstrained interior solution satisfies $1/(y_0+b)=\beta R/(y_1-Rb)$. Solving,

$$
 b^*=\frac{y_1-\beta R y_0}{R(1+\beta)}.
$$

The feasible borrowing choice is $b=\min\{b^*,\bar b\}$ if $b^*\geq0$, with additional conditions if saving is permitted. At an upper borrowing cap the household would prefer to increase current spending, making the Euler equality a one-sided marginal inequality. The cap itself may depend on income, collateral and current credit conditions.


## Numerical counterexample to unconstrained smoothing

Take $y_0=40$, $y_1=120$, $R=1.05$, $\beta=1/1.05$. Without the limit, equal consumption is $(1.05(40)+120)/(2.05)\approx79.0244$ and desired borrowing is about $39.0244$. If the household may borrow at most $10$, actual consumption is $c_0=50$ and $c_1=109.50$. The period-zero scarcity is not an algebraic mistake; consumption cannot be transferred backward freely. At this binding constraint, one additional unit of current income may increase current consumption by one unit if the cap remains fixed and preferences still favor higher immediate spending. This is a locally high marginal propensity to consume, not a universal rule.


## Credit constraints versus precautionary buffers

A constraint need not bind in every state to influence behavior. If future job loss could reduce income, households may deliberately accumulate liquid reserves before a bad shock arrives. This is the buffer-stock saving mechanism, whose optimal policy can be nonlinear in cash-on-hand. Savings may rise after greater uncertainty even without an immediate restriction on borrowing. Some households simultaneously hold illiquid pension accounts and costly revolving debt, because account rules, commitment motives or transaction frictions matter. An interest-rate cut can improve affordability for debtors but reduce returns for savers; a single representative-agent response will hide these competing channels.


## Identification in administrative and survey data

Credit denials, collateral changes, bank-policy shifts, credit limits, liquid assets, expense timing and surprise payments can help identify constraints. Yet reported debt is not identical to available credit, and not borrowing can reflect low desired spending. A sudden lending-policy change may correlate with a local recession, confounding causal estimation. Researchers must distinguish *capacity to borrow* from *desire to borrow*, and identify whether liquidity constraints, financial literacy, income risk or heterogeneous tastes explain the pattern. The [permanent-income](permanent-income-hypothesis.md) and [consumption Euler](consumption-euler-equation.md) concepts spell out the distinct null hypotheses.


## Welfare and policy tradeoffs

Increasing a credit limit can raise consumption when the limit binds but can also raise default risk if the product is expensive or lending is predatory. Cash transfers may be more valuable to some liquidity-constrained households than to otherwise identical households with high liquid savings; the social objective still requires accounting for taxes, financing, future repayments and possible spillovers. Emergency savings programs and insurance can relax different constraints. A loan with a high APR is not equivalent to a free liquidity transfer. Empirical policy evaluation should measure consumption smoothing, indebtedness, health, credit distress and long-run welfare rather than take a short-run spending increase as the only outcome.


## Exercises and stress tests

**Exercise 1.** Verify the constrained budget: $50+(109.5/1.05)=154.2857$, equal to $40+120/1.05$. **Exercise 2.** What is the short-run effect of raising the borrowing cap from $10$ to $15$? **Solution:** provided the constraint still binds, $c_0$ increases from $50$ to $55$ and $c_1$ declines by $5.25$ to $104.25$. **Exercise 3.** Does every debtor face a binding constraint? **Solution:** no; some voluntarily choose their borrowing level while retaining unused credit. **Exercise 4.** Name a selection problem in comparing credit denials with approvals. **Solution:** repayment risk and underlying desired credit differ.


## Original research and limitations

[Carroll (1997)](https://doi.org/10.1162/003355397555109) develops a buffer-stock interpretation of consumption when income risk matters. The simple constrained two-date example is constructed for instruction and is not claimed to reproduce Carroll’s numerical solution. Connections appear in [2026](../chapters/2026.md) and [1992](../chapters/1992.md), along with [household risk sharing](household-risk-sharing.md) and [present bias](present-bias.md). The illustrative borrowing limit cannot substitute for data on interest spreads, default probabilities, and access to actual lending products.

## Further applications and identification safeguards

### Extension: shadow values and financial contracts

The difference between the constrained and unconstrained Euler marginal valuations can be expressed as a shadow price on the borrowing limit. It rises as current consumption scarcity becomes severe, but its magnitude depends on utility curvature and future resources. The shadow value is not directly observable from whether a person has debt: someone with positive debt may still have unused borrowing capacity, and someone holding savings may face a short-run constraint because those assets are contractually locked. Credit-limit increases are informative only when eligibility and take-up are modeled. If the offered interest rate rises along with the credit ceiling, the experiment shifts two parameters at once. Distinguish collateral constraints, underwriting rationing, and voluntary aversion to debt.

### Extension: robustness and risk adjustment

Suppose the borrowing ceiling is $10$, but repayment could be due in an unemployment state with much lower income than the deterministic example assumes. The household may choose not to use the limit fully because of repayment risk, even though future *expected* income is high. A researcher observing current consumption of $45$ cannot infer that the cap was $5$ without knowing precautionary motives. Structural estimation should model both the distribution of income and access to credit. Cash-transfer experiments may identify average spending responses but not a unique borrowing shadow price. Welfare evaluations must include the possibility of high-cost rollover debt and defaults as well as the relaxation of current cash constraints. Short-run consumption smoothing and long-run solvency are separate dimensions of the policy objective.

## Related concepts and study path

[permanent income hypothesis](permanent-income-hypothesis.md) · [consumption euler equation](consumption-euler-equation.md) · [household risk sharing](household-risk-sharing.md) · [present bias](present-bias.md) · [cost benefit analysis](cost-benefit-analysis.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
