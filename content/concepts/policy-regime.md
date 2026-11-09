---
slug: policy-regime
title: "Monetary-policy regimes: rules, expectations, and observational equivalence"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [1995, 2004, 2011, 2026]
---

# Monetary-policy regimes: rules, expectations, and observational equivalence

## 1. What constitutes a policy regime?

A **policy regime** is a durable set of institutional objectives, decision rules, credibility assumptions and operational constraints governing how policymakers respond to information. One central-bank interest-rate increase is an *action*; a systematic shift in the response to inflation, or a move from a currency peg to inflation targeting, may be a *regime change*. A rate shock within a rule is not the same experiment as changing the rule itself. This distinction connects Lucas's policy-invariance critique, Kydland–Prescott time inconsistency, and later analysis of monetary-policy rules such as Taylor (1993).

A simple interest-rate feedback equation is

$$
i_t=r_t^*+\pi^*+\phi_\pi(\pi_t-\pi^*)+\phi_x x_t+\nu_t,
$$

where $r_t^*$ is the real neutral rate, $\pi^*$ the inflation target, $x_t$ an output gap and $\nu_t$ an unexpected policy disturbance. Coefficients $\phi_\pi$ and $\phi_x$ represent systematic reactions, not necessarily behavioral constants invariant to institutions. Some policy rules also smooth interest rates, respond to forecasts instead of current variables, or face an effective lower bound. Measuring the unobserved output gap and neutral real rate is difficult. Identifying the policy disturbance $\nu_t$ requires knowing what information the central bank used at decision time.

## 2. A compact New Keynesian equilibrium

For teaching purposes take a forward-looking IS equation and Phillips curve:

$$
x_t=E_tx_{t+1}-\sigma(i_t-E_t\pi_{t+1}-r_t^n),\qquad
\pi_t=\beta E_t\pi_{t+1}+\kappa x_t+u_t.
$$

Here $\sigma>0$ is interest sensitivity, $\beta\in(0,1)$ discounts future inflation, $\kappa>0$ controls inflation's response to real activity, $r_t^n$ is the natural real rate, and $u_t$ a cost-push disturbance. A central bank raising its nominal rate relative to expected inflation increases the real rate, depressing current demand under the IS assumption. The feedback rule determines expectations of future real rates and inflation, not just today's demand effect. A change in $\phi_\pi$ can change the joint equilibrium solution and the mapping between reduced-form innovations and economic shocks.

**Taylor principle, qualified:** in a basic frictionless-policy-rule New Keynesian model, a sufficiently strong response of nominal rates to inflation—often expressed as $\phi_\pi>1$ under simple specifications—supports determinacy. The exact stability region depends on output responses, shock processes, timing, interest smoothing and other structural assumptions. This is not a universal proof that raising $\phi_\pi$ always improves welfare or that all models with $\phi_\pi\le1$ are indeterminate.

## 3. A solved policy-rule example

Assume $r^*=2\%$, $\pi^*=2\%$, current inflation $\pi_t=4\%$ and output gap $x_t=1\%$ (one percentage point). Take $\phi_\pi=1.5$, $\phi_x=0.5$ and $\nu_t=0$. Then

$$
i_t=2+2+1.5(4-2)+0.5(1)=7.5\%.
$$

If inflation-target responsiveness changes to $\phi_\pi=1$ with everything else *mechanically* held fixed, the formula gives $i_t=6.5\%$. But equilibrium inflation and the gap ordinarily react to the expected rule; assuming they stay at 4% and 1% is only a **partial accounting comparison**, not a solved general-equilibrium policy counterfactual.

For a second example, if $\pi_t=1\%$, $x_t=-2\%$ with the same baseline rule, the unconstrained recommendation is $2+2+1.5(-1)+0.5(-2)=1.5\%$. If the neutral real rate is instead $-1\%$, the recommendation falls to $-1.5\%$, potentially below an institutional nominal-rate floor. A constrained rule needs an explicitly different policy instrument or solution method: simply applying the unconstrained Taylor formula through the effective lower bound is incorrect.

## 4. Why estimated historical relationships can fail

Suppose inflation was historically persistent because the central bank accommodated shocks. Under a credible anti-inflation regime private contracts may incorporate lower expected inflation; estimated reduced-form inflation persistence can fall. Reusing the former coefficient to project the new regime would violate the intended policy-invariance requirement. Expectations can shift before the formal policy transition, so tests aligned only with the legal change date may miss anticipation. A regime change may also alter the variance and news content of economic disturbances, not merely the policy slope.

Policy analysts should separate **within-regime shocks** from **rule changes** and **changes in private learning**. An SVAR structural shock identified using pre-change timing assumptions may not retain its economic interpretation after policymakers adopt a new announcement calendar. Forecast comparisons should incorporate parameter uncertainty and possible structural breaks rather than assume one eternally stable rule.

## 5. Credibility, institutions, and welfare limits

A formal inflation target need not create credibility overnight. Legislative independence, fiscal backing, communication and an observable response to shocks all influence expectations. Commitment can improve allocations relative to discretionary inflation bias in canonical settings, but there are exceptions involving uncertainty, political constraints and stabilization tradeoffs. Rules can be deliberately state contingent, not mechanically constant-rate formulas. Distributional consequences—interest-sensitive households, credit constraints, unemployment risk—are absent from the representative-agent equations above and require further models and measurement.

One must not identify a regime by ex post good outcomes alone. A central bank may appear aggressive because exogenous inflation shocks were severe, or passive because inflation remained stable. Distinguishing decision-rule changes from shock changes requires central-bank information sets, high-frequency announcements, policy documents and econometric structure. Recognize real-time revisions to output gaps and neutral-rate estimates.

### Why rules and shocks answer different counterfactual questions

Imagine the central bank makes an unexpected one-quarter rate increase of 1 percentage point but credibly promises to revert to its unchanged feedback rule thereafter. Households may spread the associated demand effect over expected future rates. Contrast a credible permanent increase in the inflation-response coefficient $\phi_\pi$: agents revise the future rate path **conditional on future inflation**, even in periods with no current policy innovation. These experiments need not share the same inflation–output dynamics. A VAR policy shock can describe the first under identification assumptions; modeling the second needs expectations and systematic policy feedback.

A regime can also be **state contingent**. During a financial disruption the policymaker may use credit facilities and balance-sheet instruments rather than a negative short-rate target. One can represent the lower bound as $i_t=\max\{i_{\min},i_t^{\text{rule}}\}$, but solving the equilibrium with this nonlinearity requires methods that handle the expectation of future constraint episodes. Replacing the negative policy recommendation mechanically with zero while keeping previous inflation forecasts unchanged is not a correct equilibrium calculation.

Credibility is not merely a parameter set to one. A private sector that assigns probability $p$ to continuation of a regime forms expectations over both future rule paths. A reform expected to last only one year has different present-value effects from the same written rule expected to persist indefinitely. Estimating $p$ from announced policy texts alone is difficult; market forecasts, surveys and observed repeated behavior provide complementary evidence.

## 6. Exercises with answers

**A.** For $r^*=1\%$, $\pi^*=2\%$, $\pi_t=3\%$, $x_t=-1\%$, $\phi_\pi=1.5$, $\phi_x=.5$, compute the rule recommendation. **Answer:** $1+2+1.5(1)+.5(-1)=4\%$.

**B.** Why can't one interpret a permanent change in $\phi_\pi$ as a sequence of unanticipated one-off $\nu_t$ shocks? **Answer:** systematic future responses are anticipated and affect expectation formation; the rule-change equilibrium differs.

**C.** Inflation volatility falls in the second half of a sample. Does that prove the monetary rule changed? **Answer:** no; shock variances, data construction, pricing behavior or institutions could also explain it, requiring further tests.

## 7. Sources and connections

[John Taylor (1993), *Discretion versus Policy Rules in Practice*](https://doi.org/10.1016/0167-2231(93)90009-L); [Sims (1980)](https://doi.org/10.2307/1912017); [Kydland and Prescott (1977), source discussion in 2004 chapter](../chapters/2004.md). See [Lucas critique](lucas-critique.md), [policy invariance](policy-invariance.md), [inflation bias](inflation-bias.md), [Taylor principle](taylor-principle.md), [New Keynesian IS](new-keynesian-is.md), [New Keynesian Phillips curve](new-keynesian-phillips.md), [2026 chapter](../chapters/2026.md).

**Editorial status:** all rule calculations are synthetic, not historical recommendations. The simplified equations do not determine real-world policy welfare; expert review and original empirical replication remain outstanding.
