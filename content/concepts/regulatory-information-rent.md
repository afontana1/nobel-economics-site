---
slug: regulatory-information-rent
title: "Regulatory information rents and optimal screening"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2014]
---

# Regulatory information rents and optimal screening

## 1. The central regulatory tension

A regulator wants a utility, transport operator or public-service contractor to produce useful output while controlling costs. The firm often knows more about its technology, effort or procurement opportunities. A **regulatory information rent** is the utility a privately informed firm can retain because a contract must make truthful disclosure at least as attractive as mimicking another type. The rent is not necessarily misconduct or waste: it can be an unavoidable feature of incentive compatibility.

Laffont and Tirole (1986) analyze cost observations in regulation and procurement, recognizing both privately known production characteristics and cost-reducing effort. A pedagogical screening model can isolate the information-rent mechanism before adding effort, stochastic cost, political constraints and dynamic investment.

## 2. Two cost types and a menu of output–transfer contracts

Suppose the regulator values public-service output $q\geq0$ according to $V(q)=10q-q^2/2$. A firm has constant privately known marginal cost $\theta\in\{\theta_L,\theta_H\}=\{2,4\}$ with equal prior probabilities. The regulator offers a menu of $(q,t)$ contracts. Firm type $\theta$ receives utility

$$
U_\theta(q,t)=t-\theta q,
$$

where $t$ is the regulator's total payment. The firm's outside option is normalized to zero; output is observable and enforceable; valuations and costs are deterministic; and transfers are not constrained by a public budget in this simplified model.

Incentive compatibility requires

$$
\begin{aligned}
t_L-\theta_Lq_L&\geq t_H-\theta_Lq_H,\\
t_H-\theta_Hq_H&\geq t_L-\theta_Hq_L.
\end{aligned}
$$

Participation additionally requires $t_L-\theta_Lq_L\geq0$ and $t_H-\theta_Hq_H\geq0$. In a standard solution with $q_L\geq q_H$, high-cost participation binds: $t_H=\theta_Hq_H$. Low-cost incentive compatibility binds: $t_L=\theta_Lq_L+(\theta_H-\theta_L)q_H$. Therefore the efficient low-cost type's information rent is

$$
R_L=t_L-\theta_Lq_L=(\theta_H-\theta_L)q_H.
$$

The rent rises with the output promised to the high-cost type: an efficient producer could mimic that type and earn the cost difference on the high-type output. The regulator must account for this hidden cost when choosing the output menu.

## 3. Deriving optimal screening quantities

Ignoring distributional weights and deadweight tax costs for this exercise, the regulator maximizes expected value net of transfers:

$$
\max_{q_L,q_H}\ \tfrac12[V(q_L)-\theta_L q_L
-(\theta_H-\theta_L)q_H]
+\tfrac12[V(q_H)-\theta_Hq_H].
$$

Differentiating yields $V'(q_L)=\theta_L=2$ and $V'(q_H)=\theta_H+(\theta_H-\theta_L)=6$ when probabilities are equal. Since $V'(q)=10-q$,

$$
q_L=8,\qquad q_H=4.
$$

The payment for the high-cost firm is $t_H=4(4)=16$. The low-cost payment is $t_L=2(8)+(4-2)(4)=24$. The low-cost rent is $24-16=8$; high-cost rent is 0. Check mimicking: low cost on the high contract obtains $16-2(4)=8$, exactly its truthful rent. High cost on the low contract obtains $24-4(8)=-8$, below its truthful zero. Both participation and IC inequalities hold.

With fully observed costs, the regulator would choose $q_H^{FB}=10-4=6$ as well as $q_L^{FB}=8$. **The high-cost type is distorted downward from 6 to 4** to reduce the low-cost type's imitation rent. This is an information-screening distortion, not a claim that high-cost production is inherently undesirable.

## 4. Value accounting and second numerical example

At $q_L=8$, public gross value is $V(8)=80-32=48$, transfer is 24, so the regulator's net payoff is 24. At $q_H=4$, $V(4)=40-8=32$, transfer is 16, so net payoff is 16. Expected regulator net payoff is $(24+16)/2=20$. The expected low-type rent is $.5(8)=4$; a social evaluation with alternative welfare weights on consumers, producer profits and tax finance need not rank contracts by regulator net receipts alone.

A simpler fixed-menu example illustrates the constraints. If $q_L=3$ and $q_H=1$, choose $t_H=4$ and $t_L=8$. Low-cost truthful utility is $8-2(3)=2$ and low-cost imitation utility is $4-2(1)=2$. High-cost truthful utility is $4-4(1)=0$, and high-cost imitation utility is $8-4(3)=-4$. The 2-unit rent is necessary to prevent this efficient type from preferring the high-cost contract, given the specified menu. **An equilibrium rent is not the same as a bribe, regulatory capture or an illegal subsidy.**

## 5. Extending the model: hidden effort and cost sharing

In Laffont–Tirole-style cost regulation, reported cost may be $C=\theta-e+\varepsilon$, where $e$ is unobserved cost-reducing effort and $\varepsilon$ a shock. An observed cost decline could arise from better technology, more effort, a favorable shock or quality deterioration. The regulator must trade off risk sharing, truthful type selection and incentives to cut cost. A fixed-price contract forces the firm to internalize more cost overruns, while cost-plus reimbursement softens the marginal payoff to effort.

A contract that reimburses a fraction of realized costs and adds a fixed transfer can induce intermediate effort. Yet if output quality is difficult to measure, high-powered cost reduction may create another multitask problem: a firm might save money by skimping on maintenance. Dynamic regulation also affects future investment and knowledge revelation; a regulator that confiscates all realized productivity gains may discourage innovation or truthful reports.

## 6. Policy evidence and inference limits

To test incentive-regulation theories, gather contracts, observed cost and quality, input mix, demand shocks, managerial changes, capital investment and renegotiations. Firms selecting fixed-price contracts may differ systematically from those selecting cost-plus arrangements. A raw cost comparison is not causal. One might exploit contract renewals, exogenous procurement rules, a competitive reform or plausibly random variation in bidding terms; assess how the change affects both prices and service quality.

Information rent is particularly sensitive to what the regulator knows about cost distributions. Wrong priors can produce a poorly targeted menu; political risk and financing constraints can change the optimum. Public distributional and environmental objectives may legitimately alter the welfare weights in the textbook objective.

## 7. Worked exercises

**Exercise A.** Derive low-cost rent for $\theta_L=2$, $\theta_H=4$, $q_H=3$. **Solution:** $R_L=(4-2)3=6$ when high participation and low incentive constraints bind.

**Exercise B.** In Section 3, how much is high-cost output reduced relative to first best? **Solution:** $q_H^{FB}=6$, screening output 4, a reduction of 2 units.

**Exercise C.** Verify low-cost participation in the screening menu. **Solution:** $t_L-\theta_Lq_L=24-16=8\geq0$; high-cost participation is $16-16=0$.

**Exercise D.** If the low-cost type occurs with probability $.75$ instead of $.5$, keeping $\theta_L=2$, $\theta_H=4$ and $V'(q)=10-q$, what is the unconstrained optimal $q_H$? **Solution:** $V'(q_H)=4+(.75/.25)(2)=10$, so $q_H=0$. The solution hits the nonnegative-output boundary; no positive-output high-cost contract is required under this objective, and the standard interior calculation no longer applies.

## 8. Sources, related pages and limits

- [Laffont and Tirole (1986), *Using Cost Observation to Regulate Firms*](https://doi.org/10.1086/261392), *Journal of Political Economy* 94(3): 614–641. Publisher metadata and abstract verified; combines cost information and investment in cost reduction.
- [Tirole (1988), *The Theory of Industrial Organization*](https://mitpress.mit.edu/9780262200714/the-theory-of-industrial-organization/): broader textbook context; not the primary source for the 1986 result.
- [2014 Nobel scientific background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2014.pdf): award context and review; not a substitute for verifying individual model derivations.

See [incentive regulation](incentive-regulation.md), [screening](screening.md), [principal–agent](principal-agent.md), [incentive compatibility](incentive-compatibility.md), [multitask incentives](multitask-incentives.md), and the [2014 Nobel chapter](../chapters/2014.md). The equations are synthetic direct-screening reconstructions and **must not be attributed verbatim to Laffont and Tirole**. No administrative dataset or specialist review has been performed. **Status: substantial unreviewed teaching revision.**
