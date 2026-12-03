---
slug: behavioral-welfare
title: "Behavioral welfare economics: evaluating policy with inconsistent choice"
related_years: [2002, 2017, 1998]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Behavioral welfare economics: evaluating policy with inconsistent choice

**Definition.** Behavioral welfare economics asks how to evaluate economic outcomes and policy interventions when observed choices may be inconsistent across contexts, affected by mistaken beliefs, or shaped by attention and self-control. Standard revealed preference uses choices as evidence of welfare rankings. Once the same decision maker chooses $x$ over $y$ in one context but $y$ over $x$ in another, choices alone may not identify a unique ranking. This creates a **normative identification problem**, not merely a missing control variable.

## Intellectual lineage and the normative question

Behavioral research on reference dependence and time inconsistency, associated with [Kahneman and Tversky](https://doi.org/10.2307/1914185) and later work on commitment, generated a need for welfare tools that did not assume every observed choice expresses an unambiguous stable preference. Bernheim and Rangel's [2009 paper](https://doi.org/10.1162/qjec.2009.124.1.51) developed an unambiguous-choice approach that respects coherent parts of observed behavior. Other approaches use informed or 'purified' preferences, experienced utility, or normative constraints. No method universally resolves disagreement over which observations to privilege. The [2002](../chapters/2002.md), [2017](../chapters/2017.md) and [1998](../chapters/1998.md) chapters provide different contexts for choice, behavioral responses and social welfare.

## A formal reason revealed preference can fail

Let a person choose from menus $B$ in contexts $d$ (possibly different defaults or frames). A simple revealed-preference relation would define $x\succeq y$ whenever $x$ is chosen while $y$ is feasible. If a consumer chooses $A$ over $B$ under one default and $B$ over $A$ under another, the observations generate both directions. Treating both as strict stable welfare judgments generates a contradiction, but arbitrarily erasing one also imposes an assumption.

One conservative approach restricts welfare claims to **unambiguous comparisons**. Write

$$
 A\succ^* B\quad\text{if A is selected over B in every relevant observed context in which both are feasible,}
$$

subject to precisely defined context and selection rules. This is an intuitive teaching simplification of the underlying revealed-welfare framework, not a complete statement of Bernheim–Rangel's axioms. If two options trade wins across contexts, they may remain **unranked** rather than being forced into one ordering. That incompleteness can be ethically honest but can make policy comparisons harder.

Suppose in three comparable contexts a person selects $A$ over $B$ all three times, $B$ over $C$ twice and $C$ over $B$ once. There is robust evidence of $A\succ^* B$, but no unambiguous inference between $B$ and $C$. We cannot therefore state a complete ordering $A\succ B\succ C$. The absence of a rank is informative: stronger claims require extra assumptions or evidence.

## Mistaken beliefs versus unstable values

A consumer choosing an overpriced loan may have consistent preferences but incorrect beliefs about repayment obligations. Providing clear total-cost information can change the choice while leaving underlying goals unchanged. Alternatively, the consumer may understand the costs but prioritize immediate liquidity in a way observers dislike. These are different mechanisms and suggest different interventions. Welfare analysis should elicit beliefs, constraints, opportunity sets and the consequences of the contract rather than infer error from the analyst's preferred choice.

A common approach specifies a 'normative' utility $u^N$ and a separate decision utility $u^D$. With an attention cost or immediate-temptation term $a_d$, observed decisions might solve

$$
 x_d\in\arg\max_{x\in B_d}\{u^N(x)+a_d(x)\}.
$$

The equation is convenient but does not identify $u^N$ from behavior without restrictions on $a_d$ and sufficient variation in context. Policy analysis must say which welfare weights are assumed, why, and how outcomes change under plausible alternatives.

## Numerical policy example: a savings default

Consider 100 users. A default persuades 30 additional people to join a savings scheme. Under an analyst's explicit welfare assumptions, 20 of these gain $40$ in present-value benefits after fees and liquidity costs, while 10 lose $25$. The net welfare change among switchers is $20(40)-10(25)=\$550$. If administration costs $200$, the net is $350$. Yet enrollment data alone do not reveal the 20/10 split or the $40/-$25 valuations. The net figure therefore depends on assumptions or independently measured outcomes, not an effect of the default itself. If the losers are low-income households, an inequality-sensitive social welfare function could rank the policy differently even with positive aggregate benefits.

Under an alternative scenario in which 20 gain only $10$ and the same 10 lose $25$, the net among switchers becomes $-50$, and after $200$ of admin expense it is $-250$. This sensitivity demonstrates why welfare conclusions cannot be read from enrollment effects. The [cost–benefit analysis](cost-benefit-analysis.md) article develops economic accounting; [social welfare functions](social-welfare-function.md) formalize distributional weighting.

## Evidence and institutional safeguards

Useful research includes informed active-choice arms, pre-intervention elicitation of goals, follow-up outcomes, comprehension measures and stable preference checks after experience. These may help but can still be distorted by social desirability or changing preferences. A preference elicited under deliberation is not automatically the uniquely 'correct' one. Ethically relevant constraints—privacy, informed consent, autonomy and distributive fairness—may bind even when a monetized aggregate calculation is positive.

Welfare evaluation also depends on counterfactual institutions. A default with high opt-out friction should be compared not only with the status quo but perhaps with a low-friction active-choice design. It can be cheaper to remove costly information barriers than to steer people toward one plan. External validity across demographics, product fees and trust settings is especially important.

## Failure cases and genuine uncertainty

A paternalistic program that uses behavioral findings to justify coercion exceeds what a descriptive model establishes. A narrowly estimated preference parameter may not apply to households facing debt shocks or disabilities. Choice reversals may reflect new information, not unstable preference. Some behavioral rules are themselves valued instruments of self-control, so removing them may destroy a welfare-enhancing commitment device. Not every social outcome should be monetized; rights can constrain permissible policy independently of measured utility.

## Exercises with solutions

**1. Welfare sensitivity.** Recompute the savings example if 15 switchers gain $40$, 15 lose $25$, and program cost stays $200$. **Solution:** $15(40)-15(25)-200=\$25$; small model changes nearly reverse the conclusion.

**2. Incompleteness.** Across two otherwise comparable menus, a chooser selects $A$ then $B$ when both are feasible. **Solution:** an unambiguous strict preference is not established; a complete welfare ranking needs further justification.

**3. Policy diagnosis.** A customer misunderstands a finance charge. **Solution:** information provision is a plausible corrective; estimating the choice effect does not itself quantify the value of corrected decisions.

## Source-by-claim map

- Bernheim and Rangel, [*Beyond Revealed Preference* (2009)](https://doi.org/10.1162/qjec.2009.124.1.51): coherent parts of nonstandard choice and welfare criteria.
- [Behavioral economics](behavioral-economics.md), [prospect theory](prospect-theory.md), [present bias](present-bias.md), [choice architecture](choice-architecture.md), [capability approach](capability-approach.md); [1998](../chapters/1998.md) and [2017](../chapters/2017.md).

**Editorial note:** All policy payoffs and preference patterns are synthetic. Exact welfare orderings, elicitation reliability and social objectives need independent review.
