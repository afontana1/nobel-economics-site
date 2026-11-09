---
slug: present-bias
title: "Present bias, dynamic inconsistency and commitment"
related_years: [2002, 2017]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Present bias, dynamic inconsistency and commitment

**Definition.** Present bias is a preference pattern in which an immediate outcome receives disproportionately high weight relative to delayed outcomes compared with the same trade-off viewed entirely from an earlier date. It should not be confused with ordinary impatience: exponential discounting can value the present more than the future while remaining dynamically consistent. Neither observed procrastination nor high borrowing alone establishes present bias; uncertainty, constraints and fluctuating income can produce similar behavior.

## Time preferences as a precise intertemporal model

Exponential discounting uses $U_t=\sum_{k=0}^T\delta^k u(c_{t+k})$, with $0<\delta\le1$. A common quasi-hyperbolic or $\beta$–$\delta$ representation instead assigns special weight to all future periods:

$$
 U_t=u(c_t)+\beta\sum_{k=1}^T\delta^k u(c_{t+k}),\qquad0<\beta\le1.
$$

The $\beta$ factor lowers the weight on every future period from the perspective of the present self; when the future period becomes current, that factor disappears for its instantaneous payoff. With $\beta<1$, plans can reverse even if information and opportunities remain unchanged. The representation is an analytically tractable *approximation* to behavior, not a physiological law about time perception. [Laibson's 1997 model](https://doi.org/10.1162/003355397555253) developed consequences for liquidity and commitment; see also [quasi-hyperbolic discounting](quasi-hyperbolic-discounting.md) and the [2017 prize chapter](../chapters/2017.md).

## Worked reversal: why the same person plans differently

At date 0 an agent chooses between receiving $90 at date 1 or $110 at date 2; take $\beta=0.6$, $\delta=0.95$ and linear utility. The date-0 evaluations are $0.6(0.95)(90)=51.30$ and $0.6(0.95^2)(110)=59.565$. Planning at date 0 favors waiting until date 2. At date 1 the first payment is immediate and valued at $90$; the later $110$ is evaluated as $0.6(0.95)(110)=62.70$. Thus the date-1 self takes $90$. No price or preference parameter changed: the reference date moved, generating *dynamic inconsistency*.

An exponential discounter with the same $\delta$ would compare $90$ with $0.95(110)=104.5$ at date 1 and would still wait. The example demonstrates a mathematical mechanism, not an inference that all real choices follow this calibration. The values are synthetic, and linear utility suppresses wealth effects and risk aversion.

## Sophistication, naivety and commitment

A **sophisticated** present-biased agent anticipates future reversals and may voluntarily accept a penalty, automatic transfer or illiquid savings vehicle. A **naive** agent mispredicts future patience, so may repeatedly postpone action without purchasing commitment. These types can behave differently in a contract market even with identical $\beta$ and $\delta$. The strength of commitment demand depends on perceived benefit, future shocks, option value of liquidity and the credibility of penalties.

To illustrate the economics of commitment, suppose the date-0 self values eventual waiting $8.265$ more than early receipt in date-0 discounted utility ($59.565-51.30$). A precommitment device that irrevocably removes the date-1 $90$ option may preserve the planned outcome, but a fee above $8.265$ paid in *date-0 utility units* could eliminate that gain. The dollar threshold cannot be transplanted mechanically to a real contract because fee timing and utility curvature matter. Commitment may harm people who face unpredictable emergencies; an optimal product trades off temptation control with insurance against liquidity shocks.

## Empirical identification and alternative explanations

Researchers can elicit date-0 plans and observe actual date-1 decisions, vary how long people must wait, and offer costly commitment opportunities. However, a failure to follow plans may reflect new information, unanticipated income shocks, changes in health or changing opportunity costs. Experiments should minimize these explanations, record states and expectations, and distinguish payments that are genuinely immediate from payments subject to identical administrative processing. An observed near-term discount rate greater than a long-term rate is not sufficient if outcomes differ in credibility or transaction costs.

Structural estimates based on repeated choice tasks must specify utility curvature and expectations; otherwise inferred $\beta$ can absorb unrelated risk or uncertainty. Market behavior is also selected: people who choose commitment are unlikely to represent every consumer. Credible estimates require appropriate controls, follow-up and measurement of unintended restrictions. A policy that increases automatic saving may simultaneously reduce liquid balances and increase expensive credit use.

## Welfare and public policy

Whose preferences determine welfare: the long-run planner, the date-1 chooser, or the sequence of selves? There is no automatic answer supplied by the positive model. Some applications privilege an informed long-run objective; others seek choices robust to disagreement among selves. Reversible defaults can help with small administrative barriers but also lock individuals into inappropriate fees or investment risks if opting out is difficult. [Behavioral welfare](behavioral-welfare.md) asks which choices are normatively relevant, and [choice architecture](choice-architecture.md) evaluates how institutions shape opportunities.

Present bias can be mitigated by reminders, deadlines, automatic enrollment, precommitment contracts or changing choice timing. Each intervention has a different mechanism and therefore needs a different evaluation. A reminder may address forgetfulness, not temptation. Making an option irreversible raises ethical concerns even when the average savings rate rises. Equity matters: people with unstable employment may rationally value flexibility more than those with predictable cash flows.

## Identification under risk and changing circumstances

A calendar-based experiment can create apparent reversals even for an exponential discounter when payments due 'now' are delivered in cash but later payments require a risky bank transfer. Equalizing transaction costs, delivery mechanisms, trust and information across dates is essential. Researchers should separately measure choices about effort, consumption and money: receiving cash later, taking leisure later and postponing medical treatment may not share one discount parameter. Hyperbolic-looking patterns in aggregate data can also arise from heterogeneous exponential discounters, uncertain mortality or unanticipated liquidity constraints.

The formal prediction makes a useful falsification exercise. An agent choosing a larger delayed payoff from date 0 but reversing at date 1 should not be classified as present-biased if the interest rate, delivery guarantee or expected income changed between those dates. A policy experiment could elicit a binding date-0 plan with and without an opt-in commitment account, then measure both take-up and realized utility-relevant outcomes. Sophisticated agents may refuse commitment rationally when shocks are frequent; a low commitment take-up rate does not refute present bias. Report the fraction who could make an informed choice, whether the device was reversible, and the costs of locking up liquidity.

## Exercises and solutions

**1. Reversal condition.** With date-1 amount $A$ and date-2 amount $B$, derive conditions for a date-0 plan to wait but date-1 temptation to take $A$. **Solution:** date 0 chooses $B$ if $\delta B>A$, since $\beta\delta$ cancels; date 1 chooses $A$ if $A>\beta\delta B$. Therefore $\beta\delta B<A<\delta B$ is the reversal range.

**2. Check the example.** For $\beta=0.6$, $\delta=0.95$, $B=110$, calculate the range. **Solution:** $62.70<A<104.50$; $A=90$ satisfies both inequalities.

**3. Competing interpretation.** A worker delays a course registration after losing income. **Solution:** the delay could be optimal adjustment to a new budget constraint, not evidence of inconsistent discounting. Reconstruct expected resources before assigning a psychological mechanism.

## Source-by-claim map and further reading

- Laibson, [*Golden Eggs and Hyperbolic Discounting* (1997)](https://doi.org/10.1162/003355397555253): liquid versus illiquid assets and time inconsistency.
- [2017 Thaler](../chapters/2017.md); [mental accounting](mental-accounting.md), [prospect theory](prospect-theory.md), [behavioral economics](behavioral-economics.md), [consumer welfare](consumer-welfare.md).

**Editorial status:** The model and transfer amounts are teaching constructions. Source metadata checked at publisher level; full behavioral estimation and welfare judgments remain open to specialist review.
