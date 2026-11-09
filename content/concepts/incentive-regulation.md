---
slug: incentive-regulation
title: "Incentive regulation, cost sharing and service quality"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2014]
---

# Incentive regulation, cost sharing and service quality

## 1. Why price control is also an incentive problem

A regulated firm providing electricity, water, rail infrastructure or another service often has some market power and privately knows how much effort it takes to reduce costs. **Incentive regulation** designs tariffs, transfers, cost sharing and performance conditions so that the firm has reason to control waste, invest and maintain quality. A cost-plus rule reimburses expenses but may weaken effort incentives; a fixed-price or price-cap rule makes the firm bear more cost risk and benefit more from saving. Neither is universally optimal.

Regulation differs from ordinary procurement because it may govern service continuity, universal access, allowed profits, investment horizons, safety, reliability and distributional prices. Jean Tirole's research with Jean-Jacques Laffont placed private information and hidden effort at the center of contract design. An analyst should not equate a low observed accounting cost with good regulation if the firm cuts maintenance or shifts costs to consumers.

## 2. One-dimensional cost-sharing formula

Let verifiable project cost be $C=\theta-e$, where $\theta$ is baseline cost and $e\geq0$ unobserved cost-cutting effort. The firm incurs effort disutility $\psi(e)=k e^2/2$, with $k>0$. The regulator pays

$$
T=A+(1-s)C,
$$

where $A$ is a fixed transfer and $s\in[0,1]$ is the share of realized cost borne by the firm. The firm's utility from the contract is reimbursement minus cost and effort cost:

$$
\Pi=T-C-\tfrac{k}{2}e^2
=A-s(\theta-e)-\tfrac{k}{2}e^2.
$$

The first-order condition $s-ke=0$ yields

$$
e^*=\frac{s}{k}
$$

provided the interior solution respects effort feasibility and cost cannot become negative. At $s=0$ (full cost reimbursement) this model provides no monetary incentive to reduce cost. At $s=1$ (fixed payment $A$) the firm is the full residual claimant on marginal cost savings, but carries more cost risk if $C$ is stochastic. The fixed payment $A$ can be adjusted to satisfy the participation constraint; it does not affect $e^*$ in this simple separable model.

## 3. Solved example: changing the sharing rate

Suppose $\theta=10$, $k=2$ and $s=.6$. The firm chooses $e=.6/2=.3$, so realized cost is $C=9.7$ and effort disutility is $2(.3)^2/2=.09$. Ignoring $A$, the firm's variable payoff is $-.6(9.7)-.09=-5.91$; the fixed transfer must compensate baseline costs and outside option if the firm is to participate. With $s=0$, effort is 0 and realized cost is 10; with $s=1$, effort is .5 and cost is 9.5, but the firm bears full cost exposure.

The *real resource* cost of production plus effort is $C+\psi(e)$. For $s=0$ it is $10$. For $s=.6$ it is $9.7+.09=9.79$. For $s=1$ it is $9.5+.25=9.75$. Thus stronger cost sharing improves real efficiency in this noiseless one-dimensional model. **These numbers do not determine the optimal contract under risk, hidden type, financial constraints, service quality or taxpayer-financing costs.**

## 4. Regulatory risk sharing

Now let $C=\theta-e+\varepsilon$, where $\varepsilon$ is an exogenous shock with mean zero and variance $\sigma^2$. The firm's random profit is $A-s(\theta-e+\varepsilon)-\psi(e)$. If the firm is risk averse, a mean–variance or CARA–normal analysis adds a risk premium proportional to $s^2\sigma^2$. Thus increasing $s$ both raises marginal effort incentives and raises the firm's exposure to shocks. A policymaker must choose between strong incentives and the cost of insuring a risk-averse supplier.

The regulator may be able to filter common shocks (fuel prices, weather, input inflation), index contracts to exogenous costs or share extreme risks, improving the trade-off. But an index can be manipulated if it relies on information controlled by the firm. Benchmarking multiple firms can help when technological differences and service obligations are measured accurately; otherwise it may penalize firms serving expensive locations.

## 5. Private cost types and information rents

Cost is not only an outcome of effort. Suppose the firm knows its baseline technology parameter $\theta$, and the regulator does not. A high-productivity firm can mimic a low-productivity report if a payment scheme does not align incentives. In a direct screening menu with output $q$ and payment $t$, a firm of type $\theta$ has utility $t-\theta q$. For a low-cost type $\theta_L<\theta_H$, truthful separation can require

$$
t_L-\theta_Lq_L\geq t_H-\theta_Lq_H.
$$

If the high-cost participation condition binds and the low-cost IC condition binds, the low-cost information rent equals $(\theta_H-\theta_L)q_H$. This creates a wedge between full-information output and the screening optimum for the high-cost type. A separate article derives the complete two-type problem; one should not infer exact quantities from the inequality without specifying priors and welfare weights.

## 6. Quality and the multitask problem

The cost-only model assumes the same service quality for every $e$. Suppose instead cost savings can come from genuine efficiency or from reducing unobservable maintenance. If a price-cap contract rewards all accounting savings equally, the firm may have an incentive to underinvest in long-run reliability. A well-designed contract can add service-quality standards, penalties, audits, investment requirements or consumer-compensation terms. Each extra rule changes measurement and compliance costs, and some create new opportunities for gaming.

Dynamic regulation matters as well: a regulator that sharply cuts future allowed prices after observing today’s savings may create a **ratchet effect** and weaken innovation incentives. Conversely, a long fixed-price period may let a fortunate firm retain large windfall rents. The optimal renewal rule depends on observability, uncertainty and commitment, not on the label “price cap.”

## 7. Research design and normative trade-offs

Evaluation should record operating expense, capital expenditure, outages, maintenance, consumer prices, service coverage, complaints, productivity and firm financial health. Lower observed expense can result from deferred maintenance or reclassification of spending. An exogenous regulatory change, phased reform or valid instrument can help identify causal effects, but regulatory agencies may target poorly performing firms for stronger rules, biasing naïve comparisons.

Public policy may value equity, resilience and environmental goals as well as static production efficiency. A transfer that is a cost to the regulator can be income to firm owners; total social welfare and regulator fiscal objective should be distinguished explicitly. When the allowed cost of capital is set administratively, investment distortions can be as important as contemporaneous effort incentives.

## 8. Exercises with solutions

**Exercise A.** For $k=4$, what effort follows from sharing rate $s=.8$? **Solution:** $e=s/k=.2$.

**Exercise B.** With $\theta=10$, $k=2$, $s=.6$, calculate firm cost and total real resource cost. **Solution:** $e=.3$, $C=9.7$, effort cost $.09$, total $9.79$.

**Exercise C.** Increase $s$ to 1. What is the incremental real cost saving relative to $s=.6$? **Solution:** real cost changes from $9.79$ to $9.75$, a saving of $.04$ in this noiseless example, before risk or quality changes.

**Exercise D.** Why can a policy that cuts reported utility expense be welfare reducing? **Solution:** if the savings arise from unmonitored quality reduction, deferred maintenance or risk shifting, real service loss can outweigh accounting savings. The simple $C=\theta-e$ model suppresses these channels by assumption.

## 9. Primary sources and related teaching pages

- [Laffont and Tirole (1986), *Using Cost Observation to Regulate Firms*](https://doi.org/10.1086/261392): original paper and abstract checked; private information and cost-reduction incentives.
- [Grossman and Hart (1986), *The Costs and Benefits of Ownership*](https://doi.org/10.1086/261404): property rights and investment incentives in a separate framework.
- [Holmström and Milgrom (1991), *Multitask Principal–Agent Analyses*](https://doi.org/10.1093/jleo/7.special_issue.24): relative effort and performance measurement, important for quality regulation.

See [regulatory information rents](regulatory-information-rent.md), [multitask incentives](multitask-incentives.md), [principal–agent](principal-agent.md), [screening](screening.md), [natural monopoly access](natural-monopoly-access.md), [vertical integration](vertical-integration.md), and the [2014 Tirole chapter](../chapters/2014.md). All numerical cases are synthetic; no utility data or regulatory contracts have been replicated. A full policy recommendation would require explicit welfare weights, risk-sharing costs, service-quality measurement and expert review. **Status: substantial unreviewed teaching revision.**
