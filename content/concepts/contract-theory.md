---
slug: contract-theory
title: "Contract theory"
status: deep-revision-unreviewed
related_prize_years: [2001, 2009, 2014, 2016]
last_revised: 2026-11-08
---

# Contract theory: a unified framework for incentives, information and incomplete agreements

## 1. The core problem

**Contract theory** asks how people design feasible agreements when their objectives differ and information, actions or future contingencies are imperfectly observable or enforceable. It encompasses employment compensation, public procurement, insurance, executive pay, supply chains, financial securities and organizational boundaries. A contract is not simply a price: it may specify contingent transfers, rights, obligations, procedures and the legal authority to make decisions when unforeseen states arise.

The field contains several distinct frameworks. In **adverse selection**, the agent knows a private type before contracting and selects a menu item. In **moral hazard**, the agent takes a hidden action after agreeing. In **incomplete contracts**, not all relevant future decisions can be court-enforced, so renegotiation and ownership matter. These categories often coexist, but mathematical proofs should not mix their assumptions casually. Related encyclopedia entries: [principal–agent](principal-agent.md), [screening](screening.md), [incentive compatibility](incentive-compatibility.md), [informativeness](informativeness-principle.md), [incomplete contracts](incomplete-contracts.md), and [hold-up](hold-up-problem.md).

## 2. A common design language

Suppose principal and agent have risk preferences, a privately observed type $\theta$, effort $e$ and stochastic verifiable result $y$. Let a mechanism specify actions $q(\hat\theta)$ and transfers $t(y,\hat\theta)$. The designer maximizes an objective such as expected profit or weighted social surplus subject to constraints:

$$
\max_{q,t}\ E[\Pi(q,t,y)]
\quad\text{subject to}\quad IC,\ IR,\ \text{feasibility},\ \text{enforceability}.
$$

**Incentive compatibility** (IC) requires that each privately informed or action-taking participant choose the intended strategy. **Individual rationality** (IR) requires utility at least as large as the outside option. **Feasibility** requires adequate budget, capacity and rights. **Enforceability** matters because a contract contingent on unverifiable quality may fail even when both parties can observe it.

There are important subcategories: Bayesian IC uses interim expectations over beliefs; dominant-strategy IC imposes pointwise reporting incentives; ex-post participation can be stricter than expected participation; and global hidden-action IC can be more restrictive than a local first-order condition. Contracts maximizing a principal's profit may differ from socially efficient or distributionally acceptable contracts.

## 3. Worked example A: a two-type sales menu

A monopolist offers quality $q$ at transfer $p$ to a consumer privately valued at $\theta\in\{6,10\}$, equally likely. Consumer utility is $\theta q-p$ and quality cost is $q^2/2$. An efficient allocation with observable type gives $q_L=6$, $q_H=10$. But with hidden type, taking away all high-type information rent can induce the high type to imitate the low option. Assume a separating menu, with low-type participation and high-type IC binding.

Low-type payment must be $p_L=6q_L$. High type receives information rent $(10-6)q_L=4q_L$ by imitating low, so its transfer is $p_H=10q_H-4q_L$. Expected seller profit equals

$$
\Pi=\tfrac12\left(6q_L-\frac{q_L^2}{2}\right)
+\tfrac12\left(10q_H-4q_L-\frac{q_H^2}{2}\right).
$$

Its first-order conditions are $1-q_L/2=0$ and $5-q_H/2=0$, giving $q_L=2,q_H=10$. Transfers $p_L=12$, $p_H=92$ yield expected profit $(10+42)/2=26$. The low type obtains zero rent; high obtains 8 and is indifferent to imitating low. Use a small incentive perturbation or specify tie-breaking if a strict choice is needed. The full menu remains individually rational and incentive-compatible; high's incentive to imitate is the central distortion. The model is a **monopoly screening reconstruction**, not a theorem about competitive insurance pricing. For full details and limits, see [screening](screening.md).

## 4. Worked example B: performance pay and unobservable effort

Alternatively, assume output $y=e+\epsilon$, worker effort cost $e^2/2$, normal noise with variance $\sigma^2=4$, worker CARA coefficient $r=.5$, and linear wage $w=a+by$. The worker's certainty equivalent is $a+be-e^2/2-rb^2\sigma^2/2$. Hidden-action IC gives $e=b$; outside utility zero means $a=b^2/2$ under the stated parameters. Substitution into principal profit yields

$$
\Pi(b)=b-\frac32b^2,
\qquad b^*=\frac13,\quad e^*=\frac13,\quad a^*=\frac1{18}.
$$

Expected principal profit is $1/6$. Unlike the screening example, the problem does not require type reports. It requires the actual hidden effort to maximize worker utility; a wage rule balancing motivation and exposure to noise is the control variable. This model is valid for its chosen CARA–normal linear-contract class, not for arbitrary output distributions or limited-liability policies. See [principal–agent](principal-agent.md).

## 5. Worked example C: contract incompleteness after investment

Suppose a software supplier invests $e$ before delivery, creating value $8e$ at cost $e^2/2$. When the parties can enforce the quality/investment obligation, the efficient investment is 8. If effort cannot be verified and the parties renegotiate after the supplier has sunk its costs, assume the supplier expects a fixed half-share of the eventual gross value. It chooses $e$ to maximize $4e-e^2/2$, hence invests 4. Total ex-post surplus falls from $32$ to $24$. The underinvestment is not due to measurement *noise* in an output bonus; it comes from ex-post bargaining and the inability to commit to the efficient marginal return. These are separate economic frictions.

The example shows why an ownership arrangement or dispute-resolution process can matter without changing observable salary. But a larger supplier share might reduce incentives for the buyer or other partners; integration is not necessarily first best. See [incomplete contracts](incomplete-contracts.md) and [hold-up problem](hold-up-problem.md).

## 6. Commitment, limited liability and the revelation principle

Contract design is feasible only within the institutional rules: a negative fixed wage, for example, could make a theoretical linear incentive optimum legally infeasible. The principal may also lack credible commitment; after the employee invests in firm-specific knowledge, renegotiation is tempting. A fully specified state-contingent agreement might be impossible to enforce when parties or courts cannot verify the trigger.

The [revelation principle](revelation-principle.md) reduces mechanism search in many private-information models by constructing a truthful direct mechanism that implements the equilibrium allocation. It does not magically overcome limited commitment, unverified states, collusion or exclusion restrictions. In a multidimensional contract, stronger incentives on one metric can undermine effort on another. A real contract must be examined against the entire available action set, not a chosen single equation.

## 7. Economic evidence and political economy

Applied contract evaluation needs original contractual terms, agent outside options, information available at each stage, verified performance, renegotiation outcomes, and exogenous changes in incentives or rights where possible. Without them, one cannot distinguish bad luck from shirking, or private information from selection into better contracts. Evidence on organizational performance may suffer from omitted managerial quality and firm-level technological shocks. A contract that increases firm profit can shift risk to employees, disadvantage excluded applicants or change market power.

Public contracts introduce further objectives: transparency, procurement integrity, access and fiscal risk. A benefit-cost assessment should model payment transfers, service quality and the distribution of rents to bidders, citizens and workers. The same analytical conditions can help compare alternative rules without asserting that a unique universally optimal contract exists.

## 8. Exercises with full solutions

**Exercise 1.** In the screening example, verify high-type IC and low-type IR. **Solution:** high assigned utility $10(10)-92=8$; high's utility from low menu $10(2)-12=8$, so IC binds. Low assigned utility $6(2)-12=0$, so IR binds.

**Exercise 2.** In the incentive-pay example, show the best response to slope $b$. **Solution:** maximize $a+be-e^2/2$ minus an effort-independent risk premium; derivative is $b-e$, giving $e=b$ for $b\ge0$.

**Exercise 3.** If the supplier in example C expects 100% of the marginal value, what is investment? **Solution:** it chooses $e=8$, reaching first best **in this reduced model**. If buyer investment or renegotiation frictions matter, the conclusion need not generalize.

## 9. Sources and status

- [Holmström (1979)](https://ideas.repec.org/a/rje/bellje/v10y1979ispringp74-91.html): hidden-action and information foundations.
- [Rothschild and Stiglitz (1976)](https://doi.org/10.2307/1885326): adverse selection and insurance, a different competitive structure from worked example A.
- [Grossman and Hart (1986)](https://doi.org/10.1086/261404) and [Hart and Moore (1990)](https://doi.org/10.1086/261729): residual control and incomplete contracts.
- [2016 Nobel materials](https://www.nobelprize.org/prizes/economic-sciences/2016/summary/): Hart–Holmström research motivation.

This article is a map of **separate textbook models**. All numbers are invented, source records are verified at bibliographic/abstract level, and the material has not undergone independent theorem-level review or empirical replication.
