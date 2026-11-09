---
slug: forward-guidance
title: "Forward guidance"
status: deep-concept-revision-unreviewed
related_prize_years: [2026, 2004, 1995]
revision: v2.8
---

# Forward guidance: stabilizing today by communicating tomorrow's policy

**Definition.** Forward guidance is central-bank communication about the possible **future path** of policy, or the conditions under which future policy will change. It influences the economy only insofar as private agents revise beliefs relevant to their decisions. A statement can convey a forecast, a policy commitment, or information about the state of the economy; these are not interchangeable interventions.

## 1. Two distinct types of announcement

**Delphic guidance** is an informative forecast of likely future policy given the authority's outlook. For example, it may predict low rates because policymakers expect weak growth. Recipients could interpret the message as adverse news, reducing investment. **Odyssean guidance**, in the common literature terminology, attempts to commit the authority to particular future behavior conditional on states of the world. A commitment can change the expected real-rate path even if private forecasts of the economy do not initially change. In practice a single statement can combine both functions, making empirical identification difficult.

Guidance may be calendar-based (“we expect a low rate until a date”) or outcome-based (“the rate will remain low until specified inflation and employment conditions are satisfied”). Calendar guidance can become implausible if shocks arrive; conditional guidance is more state contingent but requires clarity about thresholds, exceptions, and what the committee knows. Neither format makes communication legally or economically binding on its own.

## 2. Derivation from intertemporal demand

A representative-consumer New Keynesian model yields $x_t=E_tx_{t+1}-\sigma^{-1}(i_t-E_t\pi_{t+1}-r_t^n)$. Iterating $H$ times produces:

$$
x_t=E_tx_{t+H}-\frac1\sigma\sum_{j=0}^{H-1}E_t(i_{t+j}-\pi_{t+j+1}-r^n_{t+j}).
$$

Conditional on the expected future output gap and other terms, lowering an expected future **real** rate gap raises current demand. But an announced *nominal* rate cut may also lower expected inflation, signal recession, or lead to an offsetting future policy response. The equation predicts a joint equilibrium path, not the standalone effect of saying “rates will be low.” Real-world banks, households and firms face interest rates that include spreads, default risk and balance-sheet constraints not directly reflected in the policy instrument.

## 3. Worked numerical example and the puzzle

Take $\sigma=2$, $E_tx_{t+2}=0$, and expected real-rate gaps of 1% for two periods. The stylized relation implies $x_t=-1\%$. A credible reduction of the *second* gap by one percentage point changes the result to $x_t=-.5\%$. That is a conditional change of +0.5 percentage point, **not** a measured policy effect. To make the experiment meaningful we must specify how future inflation, consumption, policy rules and natural rates adjust in a consistent equilibrium.

In simple representative-agent models, the direct effect of moving a future real-rate gap is not necessarily attenuated by how far away the date is. That can imply outsized responses to very distant guidance—a finding referred to as the **forward-guidance puzzle**. Overlapping generations, borrowing constraints, finite planning horizons, incomplete information, limited attention and belief credibility can attenuate distant effects. There is no reason to assume that all households perceive a distant committee statement as an exact change in their consumption price today.

## 4. Commitment, lower bounds and implementation

At an effective lower bound, a central bank cannot ordinarily deliver a large additional immediate short-rate cut. A promise to keep future policy easier than a purely discretionary forecast can nevertheless affect expectations. But a promise that will be inconvenient to honor later may not be believed. The Kydland–Prescott time-consistency problem therefore appears inside modern New Keynesian stabilization: the private sector prices promised future behavior, while the policymaker may wish to abandon it once the future arrives.

A robust communication plan specifies the objective, policy contingency, empirical thresholds, conditional versus unconditional features, and circumstances under which a changed policy does **not** count as a broken promise. The institutional problem is not solved by an algebraic solution alone. Credibility must be inferred from observed expectations, market reactions, subsequent decisions and alternative explanations for the observed announcements.

## 5. How to study effects without circular inference

A simple comparison of GDP before and after a speech is not causal: policy announcements respond to incoming data, and macroeconomic effects arrive with lags. High-frequency asset-price changes can reveal news about interest-rate expectations, but a bond-yield fall may reflect risk-premium changes or adverse central-bank information. Surveys can identify forecast revisions, though their response rates and belief distributions differ from those of investors and firms. A credible study may combine multiple measures and distinguish policy shocks from information shocks.

**Exercises.** (1) If the expected second-period real gap falls by 50 basis points rather than 100, the two-period exercise with $\sigma=2$ predicts a 25-basis-point improvement in the current log output gap, holding all else fixed. (2) Explain how a central bank announcing “low rates because unemployment will remain high” could be contractionary: the unfavorable news about future income might dominate the rate channel. (3) Explain why a calendar promise can create time inconsistency if inflation accelerates unexpectedly.

**Sources:** Woodford (2012), [*Methods of Policy Accommodation at the Interest-Rate Lower Bound*](https://fedinprint.org/item/fedkpr/21797); Woodford (2003), [*Interest and Prices*](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices); [2026 chapter](../chapters/2026.md). This article teaches mechanisms and counterexamples, not a calibration or empirical evaluation.

**Related concepts:** [Credible commitment](credible-commitment.md) · [Time consistency](time-consistency.md) · [New Keynesian IS](new-keynesian-is.md) · [Taylor principle](taylor-principle.md).


## 6. Commitment versus prediction: an observational identification problem

Suppose a central bank announces an unchanged policy rate for four quarters. Bond yields fall, but the announcement also says economic growth is likely to be weaker than previously anticipated. There are two simultaneous shocks to beliefs: expected policy is lower *conditional on a given outlook*, and the outlook itself has deteriorated. Households may cut current consumption because expected earnings fall, even as lower expected rates encourage substitution toward current spending. Observing a negative market reaction does not prove that guidance has a contractionary interest-rate channel; observing a positive reaction does not prove the authority made a credible commitment. One needs an explicit decomposition of policy news and macroeconomic information.

An empirical design can compare high-frequency movements in expected policy rates, inflation-linked instruments, equity valuations and survey forecasts around communication events. Even within narrow windows, central-bank information effects complicate interpretation. Researchers must account for time-zone timing, simultaneous releases, term and liquidity premia, the composition of announcements and beliefs about whether guidance is conditional. Expectations of households, firms and professional forecasters may react differently to the very same speech.

## 7. Dynamic credibility and the promise to tolerate overshooting

Under an effective lower bound, a central bank may wish to promise a future rate path that is easier than what a purely discretionary policymaker will prefer once the recession ends. If this promise increases expected inflation while the current nominal rate is constrained, today's expected real rate falls, potentially supporting demand. But tomorrow's policymaker then has an incentive to raise rates to reduce inflation, making the original promise time-inconsistent. A strategy can seek credibility through an explicit history-dependent target, published forecasts, accountability, or institutional constraints. None of these devices removes the possibility of shocks that appropriately change future policy.

**Counterexample exercise.** A future nominal-rate cut of 100 basis points is announced. Suppose it lowers expected future inflation by 120 basis points because it signals economic weakness. The expected future real rate actually *rises* by approximately 20 basis points, so the direct intertemporal demand channel points toward contraction, not expansion. This is a conditional scenario with synthetic beliefs; it shows why the nominal rate alone is the wrong policy object.
