---
slug: congestion-pricing
title: "Congestion pricing: external delay, Pigouvian tolls and peak-load travel"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [1996, 2018]
---

# Congestion pricing: external delay, Pigouvian tolls and peak-load travel

## The coordination problem on crowded roads

**Congestion pricing** is the use of charges that vary with the social costs created by travel, particularly delays imposed on other travelers. It follows the general logic of correcting a negative externality: a driver considers fuel, personal travel time and tolls, but not necessarily the time added to everyone else's journey. The result can be excessive trips, departures concentrated in a peak period, or inefficient route choices. William Vickrey's transportation work clarified the importance of time-sensitive prices; subsequent bottleneck models developed explicit departure-time and queuing equilibria. See [externalities](negative-externalities.md), [carbon pricing](carbon-pricing.md), [social cost of carbon](social-cost-of-carbon.md), and the [1996 chapter](../chapters/1996.md).

The policy target is not traffic for its own sake. Travel provides benefits, and some congestion may be worth tolerating when reducing it further costs more than the saved delay. Optimal taxes under uncertainty, imperfect alternative transport and distributional objectives need not equal a single textbook toll everywhere. A charge may also be justified for local emissions or crash risks, but those components must be separately modeled to avoid counting the same harm twice.

## Deriving the static marginal social cost

Let $q$ be the number of trips per period and $c(q)$ the average generalized resource cost per trip, measured in currency including monetized travel time. Suppose $c'(q)>0$. The total cost incurred by travelers is $TC(q)=q c(q)$, so

$$
MSC(q)=\frac{d\,TC(q)}{dq}=c(q)+qc'(q).
$$

The traveler perceives $c(q)$, while the extra $qc'(q)$ is the delay cost imposed on others. Let inverse travel demand $B(q)$ measure marginal willingness to pay for a trip. Without tolls, decentralized choice in the simple static model satisfies $B(q^u)=c(q^u)$. The resource-efficient allocation satisfies $B(q^*)=MSC(q^*)$. A Pigouvian toll $t^*=q^*c'(q^*)$ added to private generalized cost aligns decisions at $q^*$ when trips, costs and responses match the assumptions.

This is a **first-best local result**. It assumes users face the same generalized cost and marginal benefits are properly represented, no other distortions require adjustment, and the charge can vary with the correct period and location. In a road network, one trip can affect links at different times, and toll setting becomes a network optimization problem. A dynamic bottleneck has queuing and schedule-delay externalities that are not fully represented by a smooth static $c(q)$ curve.

## Worked example 1: the efficient traffic count

Invent a one-period inverse demand $B(q)=50-.2q$ and private trip cost $c(q)=10+.1q$. Without tolls, $50-.2q=10+.1q$, giving $q^u=40/.3=133\tfrac13$. With external delay, $MSC(q)=10+.2q$, so $q^*=40/.4=100$. At the efficient volume the corrective toll is $t^*=100(.1)=10$. Private cost at this volume is 20, and the toll-inclusive cost is 30; marginal benefit $B(100)=30$, so the decision condition is satisfied.

The total net benefit before the monetary toll transfer is $\int_0^q[B(z)-MSC(z)]dz=40q-.2q^2$. At the efficient allocation this equals $2000$; at the unpriced equilibrium it equals $1777\tfrac79$ approximately. The constructed welfare gain is therefore $222\tfrac29$. Toll revenue equals $100\times10=1000$, but **revenue is a transfer**, not the welfare gain. A welfare analysis must specify which agents receive that revenue and account for implementation cost and distribution.

## Worked example 2: route substitution and second-best boundaries

Suppose exactly ten travelers must choose one of two links. Link A's generalized travel cost per traveler is $c_A(q_A)=10+q_A$; uncongested link B costs 20, and $q_B=10-q_A$. With no toll and all ten travelers on A, each pays time cost 20, exactly B's cost. Total resource cost is 200. A planner minimizes

$$
TC(q_A)=q_A(10+q_A)+(10-q_A)20=200-10q_A+q_A^2.
$$

Differentiating gives $-10+2q_A=0$, so $q_A^*=5$, $q_B^*=5$ and total cost 175. At $q_A=5$, the marginal congestion externality on A is $q_A c'_A=5$. A toll of 5 makes perceived cost on A equal $10+5+5=20$, matching B's 20 and supporting the optimum. The resource saving is 25, equal numerically to toll revenue here only by coincidence of the parameters; these are different conceptual quantities.

If link B has a bottleneck or the city can toll only A, the best feasible charge may differ from a naive application of the two-link result. If some travelers cannot switch time or routes and have low incomes, the burden can be regressive even where aggregate time savings are positive. Policy design needs explicit distributional analysis, not just a claim that congestion fell.

## Dynamic pricing, queues and time of day

Vickrey's bottleneck problem considers a constrained arrival rate at an employment destination. Travelers value not only time in a queue but also arriving too early or too late. Without a time-varying toll, departures cluster because people seek a preferred arrival time; equilibrium equalizes generalized cost across the departure times actually used. An appropriately scheduled toll can spread arrivals and replace queuing with monetary payments. A flat daily entry charge need not reproduce the time-varying optimum.

Real systems add uncertain incidents, heterogeneous values of time, buses and freight, taxi services, and land-use feedback. If a city reduces peak demand, drivers might travel more at other hours, relocate, switch transit modes or make fewer trips. These effects are policy outcomes to estimate, not self-evident reasons for or against pricing. Congestion itself is partly endogenous to infrastructure investment; building additional capacity can induce new traffic and alter the optimal toll. Pricing and capacity planning should therefore be evaluated jointly.

## Evidence, measurement and justice

A credible evaluation specifies the treated cordon or corridor, untreated comparison routes, timing, seasonal controls, changes in public transport, and exposure of disadvantaged users. Before-and-after travel times alone can be distorted by fuel prices, weather, remote-work patterns or simultaneous road projects. Measure both speeds and quantities, diversion to adjacent neighborhoods, emissions, road safety and accessibility. Report heterogeneity: travelers with flexible schedules may benefit differently from essential workers with fixed shifts.

Revenue recycling can finance transit and improve equity, but the distribution depends on actual expenditures, service reliability, and who bears the toll. Pricing is a tool, not proof that every city or every traveler benefits. The first-order efficiency result is a conditional benchmark for evaluating competing practical designs.

## Source-to-claim map

- [Vickrey (1969), *Congestion Theory and Transport Investment*](https://www.jstor.org/stable/1823678): foundational bottleneck and pricing contributions; the simple static linear demand example here is not a numerical reproduction.
- [Arnott, de Palma and Lindsey (1990), *Economics of a Bottleneck*](https://doi.org/10.1016/0094-1190(90)90028-L): endogenous departure times, queues and congestion tolls.
- [Arnott, de Palma and Lindsey (1993), *A Structural Model of Peak-Period Congestion*](https://ideas.repec.org/a/aea/aecrev/v83y1993i1p161-79.html): elastic-demand bottleneck extension and structural interpretation.

## Exercises and worked solutions

**Exercise 1.** If $c(q)=6+.02q$ and efficient $q=200$, find the marginal delay externality. **Solution:** $qc'(q)=200(.02)=4$ per trip; this assumes the static representation is appropriate.

**Exercise 2.** In example 1, how much toll revenue is collected at the efficient count? **Solution:** $100\times10=1000$; it does not measure the 222.22 resource welfare gain.

**Exercise 3.** Why can a uniform toll fail at a peak-time bottleneck? **Solution:** The time and schedule-delay externalities vary by departure time; a time-invariant charge cannot generally equal the marginal external cost for every departure.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** Both numerical models are synthetic; neither estimates effects in an actual city. The externality derivation and historical citations were checked at an educational level; independent expert review, network simulation and empirical policy evaluation remain outstanding.
