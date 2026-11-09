---
slug: signaling
title: "Signaling"
status: deep-revision-unreviewed
related_prize_years: [2001]
last_revised: 2026-11-08
---

# Signaling: credible information from actions rather than declarations

## 1. The information problem

An employer cannot directly observe each applicant's productive ability; a lender may not know a firm's default risk; a buyer may not know product durability. A **signal** is a voluntary observable action chosen by the *informed* side that may reveal something about a privately known type. It differs from **screening**, where the less-informed party proposes a menu designed to induce type separation. The important issue is **incentive compatibility**, not whether the signal is expensive in absolute terms: types must face sufficiently different costs or rewards of signaling for their choices to separate.

A basic signaling game has nature draw a sender type $\theta$, the sender privately observe it and choose signal $s$, and the receiver observe $s$ and take action $a$. Payoffs depend on $\theta$, $s$ and $a$. In a labor-market example, the receiver's action is a wage offer, the signal is a credential, and the sender incurs the credential's cost. With signaling, the sender acts **before** the receiver chooses based on the message, so a static [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md) is often inadequate for analyzing beliefs off the equilibrium path; one typically studies perfect Bayesian or sequential equilibria.

A **separating equilibrium** maps different types to different signals, permitting the receiver to infer type on path. A **pooling equilibrium** gives multiple types the same signal and does not reveal their identity in that way. A **semi-separating** equilibrium has some randomized signaling or incomplete revelation. None of these alone says the signal is socially productive.

## 2. Solved example A: schooling as a costly signal

Suppose workers are either high productivity $H$ with output worth 100 or low productivity $L$ with output worth 60. Employers compete and pay expected productivity conditional on observed education $e$. Assume education has **no direct productivity benefit** in this teaching model, but costs differ:

$$
c_H(e)=e/2,\qquad c_L(e)=e,\qquad e\geq0.
$$

Propose a separating outcome: type $L$ chooses $e=0$ and receives wage 60; type $H$ chooses $e^*=60$ and receives wage 100. To keep the low type from imitating high, we need

$$
60-c_L(0)\geq100-c_L(e^*)\quad\Longleftrightarrow\quad e^*\geq40.
$$

To induce the high type to choose the credential rather than imitate low, require

$$
100-c_H(e^*)\geq60-c_H(0)\quad\Longleftrightarrow\quad e^*\leq80.
$$

Therefore a separating candidate satisfies $40\leq e^*\leq80$. At $e^*=60$, high-type payoff is $100-30=70$, exceeding 60 without signaling; low-type payoff from pretending high would be $100-60=40$, below the 60 available without schooling. The proposed signals are consistent with these two incentive checks. The complete equilibrium also needs receiver beliefs and wages for **every possible off-path education level**, not only 0 and 60. For example, a specified off-path belief that any other $e$ comes from the low type induces wage 60 elsewhere, preventing profitable deviations in this discretely supported construction (provided competition really implements those wages).

Different off-path beliefs can support different separating or pooling outcomes. Refinements may rule out some outcomes, but the simple incentive interval alone does not choose a unique $e^*$. In the example, education 60 is socially costly and does not produce output; a perfect-information assignment could pay types their true productivities without spending resources on the credential. That **wasteful signaling conclusion is specific to the assumed no-human-capital model**. Real schooling also develops skills, provides networks and signals multiple attributes.

## 3. Solved example B: a quality warranty with type-dependent costs

A durable-goods seller privately knows whether its product is high or low quality. Suppose offering a verifiable warranty increases a buyer's willingness to pay by 20. Administering and honoring this warranty costs the high-quality seller 10 and the low-quality seller 30, in expected present value. Relative to not offering a warranty, the high type gains $20-10=10$; the low type loses $20-30=-10$. A warranty can therefore separate these types if buyers believe that only high types choose it and if prices accurately reflect that belief.

Now suppose the low-quality seller's expected warranty cost falls to 15. It also gains 5 from offering the warranty; the proposed separation fails because the low type wants to imitate. This is a counterexample to the claim that *any* costly warranty is informative. Whether a warranty signals quality depends on technology, enforcement, product replacement, consumer attention and the receiver's beliefs. A credible certification mark with independent testing may be **verification**, not simply a costly self-selected signal.

## 4. Deriving a generalized single-crossing condition

Let $w_H>w_L$ be the wages associated with high and low signals, and assume signal cost is $c_\theta(s)$ with $s_H>s_L$. The low type must not prefer the high signal:

$$
w_L-c_L(s_L)\geq w_H-c_L(s_H),
$$

or $w_H-w_L\leq c_L(s_H)-c_L(s_L)$. The high type must not prefer the low signal:

$$
w_H-c_H(s_H)\geq w_L-c_H(s_L),
$$

or $w_H-w_L\geq c_H(s_H)-c_H(s_L)$. Together,

$$
c_H(s_H)-c_H(s_L)\leq w_H-w_L\leq c_L(s_H)-c_L(s_L).
$$

Thus separation is possible when the high type has the smaller **incremental** cost of sending the stronger signal. The single-crossing property makes the inequalities consistent. High signal expense by itself is insufficient: if both types pay identical costs, the employer's high wage generally attracts both. A binding participation option and the receiver's equilibrium response must also be included in a full game.

## 5. Evidence and identification questions

Spence's influential 1973 analysis provided a framework for job-market signaling. It did **not** establish that all educational wage premiums are pure signaling. Empirically, education raises productivity through skill formation and may signal ability; these mechanisms can coexist. A study of the return to an additional credential must separate certification effects from knowledge gains, selection, experience and institutional hiring screens. Regression discontinuities at credential thresholds, random variation in certification access, and information experiments can isolate some channels, but each design has assumptions and limited populations.

A **sheepskin effect**—a wage jump when a degree is completed—can be consistent with certification signaling, but need not prove it: degree completion may also track discrete skill gains or employer eligibility rules. A product warranty can raise demand through **actual insurance and service quality**, even if it conveys no hidden information. Signals can also exclude disadvantaged groups when their costs differ for reasons unrelated to productive type, so welfare and distributional evaluation must ask who bears signaling costs.

## 6. Exercises and complete solutions

**Exercise 1.** In the schooling model let $c_H(e)=e/4$, $c_L(e)=e$, with the same wage gap 40. Find the separating interval. **Solution:** low IC requires $e\geq40$; high IC requires $e/4\leq40$, or $e\leq160$. Hence $e\in[40,160]$ can satisfy the two on-path constraints, subject to receiver beliefs and off-path deviations.

**Exercise 2.** A warranty raises price by 15, costs high types 8 and low types 20. Can the high type signal through warranties? **Solution:** high incremental return $15-8=7>0$; low incremental return $15-20=-5<0$. Yes as an incentive-compatible separating candidate, assuming buyers pay the premium only when the warranty conveys the hypothesized information and all other strategies are checked.

**Exercise 3.** Is a certificate a signal if an independent test perfectly reveals product quality? **Solution:** the action can transmit information, but the mechanism is closer to verifiable disclosure/testing than type-dependent **costly signaling**. The distinction matters for how a low-quality seller might imitate or manipulate the result.

## Sources, interpretation and provenance

| Claim | Research source | Limit of verification |
|---|---|---|
| Education as a market signal under asymmetric information | [Spence (1973), *Job Market Signaling*, QJE 87:355–374](https://doi.org/10.2307/1882010) | Publisher metadata, abstract and research lineage checked; full empirical validation not implied |
| 2001 prize connection to asymmetric-information economics | [2001 Nobel Prize](https://www.nobelprize.org/prizes/economic-sciences/2001/summary/) | Institutional attribution |
| Wage intervals and warranty examples | Explicit pedagogical models constructed above | Arithmetic independently checkable; figures are **not** wage or warranty observations |

**Status:** substantial, unreviewed concept manuscript (8 November 2026). Related: [screening](screening.md) · [adverse selection](adverse-selection.md) · [education signaling and human capital](education-signaling-and-human-capital.md) · [incentive compatibility](incentive-compatibility.md) · [2001 chapter](../chapters/2001.md).
