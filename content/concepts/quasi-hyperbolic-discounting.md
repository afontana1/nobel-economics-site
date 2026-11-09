---
slug: quasi-hyperbolic-discounting
title: "Quasi-hyperbolic discounting: present selves, reversals and commitment"
related_years: [2002, 2017, 2026]
status: v4.5-substantive-first-pass-unreviewed
revision: v4.5
---

# Quasi-hyperbolic discounting: present selves, reversals and commitment

**Core question.** Beta-delta model, reversal and commitment/liquidity tradeoff. This page presents a teaching reconstruction, not an empirical replication or an independently verified theorem.

## Exponential versus present-biased preferences

Exponential discounting attaches a constant proportional weight to delaying a payoff by one more period. Quasi-hyperbolic discounting, often called beta–delta discounting, applies an additional one-time discount to all future periods relative to the decision maker’s present. A person can therefore prefer to wait when both alternatives are future but switch to an immediate temptation when one becomes present. This is dynamic inconsistency, not simply high impatience. Laibson’s research also emphasizes commitment technology and illiquid assets, which can help a present-biased individual implement an earlier plan.


## Formal sequence of selves

At date $t$ define the current self’s valuation of a dated payoff stream as

$$
 U_t=u(c_t)+\beta\sum_{k=1}^{T-t}\delta^k u(c_{t+k}),\quad0<\beta\leq1,\quad0<\delta\leq1.
$$

The factor $\beta$ applies once to all payoffs beyond today, while $\delta$ compounds with each extra period. If $\beta=1$, exponential discounting is restored. To predict behavior one must specify whether future selves anticipate their later reversals: *naive* decision makers forecast future adherence to current plans; *sophisticated* ones anticipate future temptation and may seek commitment. A planner’s welfare criterion is a separate normative assumption.


## A complete preference reversal

Suppose the choice is $80$ at date 1 or $100$ at date 2, with linear utility, $\beta=.6$ and $\delta=.95$. From date zero, the discounted values are $0.6(0.95)(80)=45.6$ and $0.6(0.95)^2(100)=54.15$, so the person plans to take the later $100$. At date one, the former option is immediate and worth $80$ while the later alternative is worth $0.6(0.95)(100)=57$. The date-one self reverses and takes $80$. These calculations establish a reversal in the stated model; they do not tell us whether the earlier or later preference deserves normative priority.


## Commitment and asset liquidity

Suppose a commitment savings product blocks withdrawals until date two. A sophisticated present-biased person can use it to defend the date-zero plan, but whether a fee is worthwhile depends on the expected welfare gain and lost flexibility. If there is any chance of a genuine emergency at date one, a lock-up imposes an insurance cost. The optimal plan can therefore feature both liquid emergency funds and more illiquid retirement holdings. Laibson’s model highlighted how the availability of liquidity may change saving behavior. More liquidity is not automatically worse, especially for credit-constrained or medically vulnerable households.


## Identifying beta and delta empirically

A pair of hypothetical choices is rarely enough to identify both discount parameters, because utility curvature, payment credibility, transaction costs, uncertainty and the perceived timing of money can mimic present bias. Research designs compare front-end delay choices with delayed rewards, actual incentive payments, commitment take-up and behavior over time. But commitment take-up may also be driven by social pressure or limited bank access. Field experiments must measure both choices and consequences. The [random utility](random-utility.md) and [behavioral field experiments](behavioral-field-experiments.md) pages explain why stochastic responses and selection must be modeled rather than ignored.


## Welfare and distributional concerns

A policy that forces every person to save can improve outcomes for some present-biased consumers but harm households facing liquidity shocks or different priorities. The empirically observed choice of a savings default does not establish a universal planner objective. Some people prefer flexibility despite acknowledging future temptation. Evaluating a commitment device therefore requires follow-up consumption, arrears, health, liquidity, and self-reported goals, in addition to immediate sign-up. A theoretical time-consistency failure can coexist with rational adaptation to uncertain needs. See [behavioral welfare](behavioral-welfare.md) for competing welfare criteria.


## Solved exercises and counterexamples

**Exercise 1.** Recalculate the date-one value of the later $100$ when $\beta=1$. **Solution:** $95$, exceeding the immediate $80$; there is no reversal for this comparison. **Exercise 2.** How much must a lock-up cost before the date-zero self prefers $80$ at date 1? **Solution:** any date-zero present-value cost above $54.15-45.6=8.55$ can reverse the date-zero ranking in this linear toy model. **Exercise 3.** Can a person with exponential discounting still make an unexpected early withdrawal? **Solution:** yes, new information or unexpected expenses can make a withdrawal optimal without inconsistent preferences.


## Foundational source boundaries

[Laibson (1997), *Golden Eggs and Hyperbolic Discounting*](https://doi.org/10.1162/003355397555253) is the primary source. The constructed two-option illustration is simpler than Laibson’s asset-allocation model. See the [2017](../chapters/2017.md) and [2002](../chapters/2002.md) chapters. A formal replication would require specifying future-self equilibrium, asset constraints, and shocks; this page states the simple sequence explicitly but does not attempt the full dynamic program.

## Further applications and identification safeguards

### Extension: sophisticated and naive agents

A naive consumer expects future behavior to follow the date-zero plan and so may under-save when opportunities to withdraw appear. A sophisticated consumer forecasts the date-one reversal and can instead make date-zero decisions that are optimal given the future self's anticipated actions. Sophistication does not eliminate present bias; it changes the equilibrium strategy. An analyst computing a consumption path therefore needs to state whether the model is a game among temporal selves, a planner problem or a commitment-choice problem. The same $(\beta,\delta)$ preferences can generate different observed portfolios when agents have different awareness of future temptation. Apparent inconsistency in surveyed preferences can also arise from unexpectedly changing cash needs rather than the assumed temporal game.

### Extension: research design and alternative models

Immediate-versus-delayed choice experiments can be affected by experimenter trust, early-payment convenience, liquidity and transaction fees. A more revealing design uses real payments, common front-end delays and measures unexpected income risk. Yet no single task establishes a universal present-bias parameter. Habit formation, reference points or nonstationary utility can mimic a preference reversal. To compare interventions, calculate both the gain from avoiding the future temptation and the cost of restricting access to funds after a genuine shock. A commitment device that works well for stable salaried workers may be unsuitable for households with medical expenses or irregular work. Theoretical models should make those state-dependent needs explicit before offering normative prescriptions.

### Additional diagnostic check

The payoff example also shows a useful distinction between **preference reversal** and mere late payment. A person may receive $80 rather than $100 because the second payment is uncertain or because a bill is due; neither observation alone identifies beta–delta discounting. A proper test should minimize other sources of change and verify that the same person actually had the earlier preference. Commitment demand is suggestive but can similarly reflect a taste for budgeting or secure saving. Behavioral welfare arguments must specify which self’s evaluation counts and what contingencies a commitment rule prevents.

## Related concepts and study path

[present bias](present-bias.md) · [behavioral welfare](behavioral-welfare.md) · [choice architecture](choice-architecture.md) · [liquidity constraints](liquidity-constraints.md) · [behavioral field experiments](behavioral-field-experiments.md)

See also the linked Nobel chapter manuscripts in the source discussion. Read the theoretical assumptions before applying a worked numerical result to policy.
