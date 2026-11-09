---
slug: mechanism-design
title: "Mechanism design"
status: scholarly-editorial-revision-unreviewed
related_prize_years: [1996, 2007, 2020, 2012]
revision: v5.4
---

# Mechanism design: choosing rules when participants have private information

## The design problem

**Mechanism design** studies which outcomes can be induced by rules of interaction when participants behave strategically, may have private information, and face constraints. Rather than predicting what happens under an existing game, the designer specifies message spaces, an outcome rule and—where feasible—transfers, then analyzes equilibrium behavior. Different goals include efficiency, seller revenue, stable matching, participation, fairness, revenue adequacy and resistance to collusion. A rule need not satisfy them all.

The research lineage includes work by Vickrey on auctions, Hurwicz on the design of institutions, Clarke and Groves on truthful public decisions, Myerson on revelation and optimal auctions, and Maskin on implementation. The [2007 Nobel chapter](../chapters/2007.md) discusses mechanism-design foundations; the [2020 chapter](../chapters/2020.md) concerns auctions and the [2012 chapter](../chapters/2012.md) covers matching without conventional monetary transfers. See [incentive compatibility](incentive-compatibility.md), [revelation principle](revelation-principle.md), [implementation theory](implementation-theory.md), and [VCG mechanism](vcg-mechanism.md).

## Mechanism, types and equilibrium concept

Let participant $i$ have private type $\theta_i\in\Theta_i$ and send a message $m_i\in M_i$. A mechanism is a map $g:M_1\times\cdots\times M_n\rightarrow X$, where $X$ includes feasible allocations and, where allowed, payments. Utility is $u_i(g(m),\theta_i)$. The same game form can have different predictions under dominant-strategy, Bayesian-Nash, ex-post or other equilibrium concepts. An **implementation** result must specify whether the desired outcome arises in *some* equilibrium, *every* relevant equilibrium, or through a unique equilibrium.

A direct mechanism uses a reported type $r_i$ as its message. Dominant-strategy truthful reporting requires that for every true type, every misreport and **every** report profile by other agents,

$$
u_i\bigl(g(\theta_i,r_{-i}),\theta_i\bigr)
\ge u_i\bigl(g(r_i,r_{-i}),\theta_i\bigr).
$$

Bayesian truthfulness instead uses expectations conditional on beliefs. Other feasibility conditions—individual rationality, budget balance, limited liability, legal restrictions, privacy and fairness—must be checked independently. The revelation principle permits a truthful direct representation of an implementable equilibrium outcome under appropriate conditions; it does not eliminate collusion, commitment or multiple-equilibrium concerns.

## Worked example 1: second-price auction and its proof

In a single-item private-value auction, each bidder $i$ has value $v_i\ge0$ for winning and zero value for losing. The highest bid wins and pays the largest losing bid; ties use a prespecified rule. Suppose two bidders' values are 100 and 70. If they bid truthfully, the first bidder wins, pays 70, and gains 30; the second gets zero. This allocation maximizes total value among the two bidders, subject to allocating at most one item.

To establish weak dominance, **hold all rival bids fixed** and denote their maximum by $b_{-i}^{\max}$. If $v_i>b_{-i}^{\max}$, winning at payment $b_{-i}^{\max}$ is better than losing. If $v_i<b_{-i}^{\max}$, losing is better than paying that amount. Reporting $v_i$ generates the appropriate choice in both cases; at equality the bidder is indifferent. The bidder's own report does not determine the price *conditional on winning*. This proves truthful bidding is weakly dominant for individual agents with quasilinear private values, no bidding constraints and no externalities.

The result **does not** say that everyone necessarily bids truthfully in practice, that every equilibrium is efficient, or that the auction maximizes seller revenue. Budget constraints, common values, complementarities, bidder collusion and externalities change the underlying optimization problem. For example, two potential winners coordinating bids may lower the seller's revenue even though unilateral truth-telling against fixed rival bids is weakly dominant under the basic model.

## Groves transfers and the pivot formula

A Groves mechanism selects the allocation $x^*(r)$ maximizing the sum of reported quasilinear values, including any specified nonstrategic social costs. A Clarke pivot payment can charge an agent for the net loss that their presence imposes on others. In a **zero-cost allocation problem**, with all nonagent costs absent, one conventional notation is

$$
p_i=\max_{x\in X}\sum_{j\ne i}v_j(x)
-\sum_{j\ne i}v_j\bigl(x^*\bigr).
$$

For a project with **real resource cost** $C(x)$ paid by an outside public authority, use total welfare $\sum_jv_j(x)-C(x)$ and the **cost-aware** pivot payment:

$$
p_i=\max_{x\in X}\left\{\sum_{j\ne i}v_j(x)-C(x)\right\}
-\left\{\sum_{j\ne i}v_j(x^*)-C(x^*)\right\}.
$$

Including $C$ in the welfare calculation but omitting it from the pivot transfers can give an incorrect public-project payment example. The mechanism makes truthful reporting a weakly dominant strategy when valuations are private and quasilinear, the decision rule maximizes the specified social objective, and the outside cost is fixed and known. It does not automatically raise enough revenue to fund the project. A designer must separately address how the cost is financed, possibly using distortionary taxes not present in this toy model.

## Worked example 2: project provision, pivotal agent and deficit

Three people respectively value a public project at $v_1=12$, $v_2=8$, and $v_3=3$. Building it costs the public authority 15; not building yields zero. With truthful reports, net reported social value of building is $12+8+3-15=8>0$, so the efficient rule builds it.

For agent 1, the others' net welfare *if the project is built* is $8+3-15=-4$. Without agent 1's reported value, the best decision for others is **not** to build and attain zero. Thus the pivot payment is $p_1=0-(-4)=4$. For agent 2, the others' project net benefit is $12+3-15=0$, so $p_2=0$. For agent 3, the other two together value the project at $12+8=20$, exceeding its cost by 5; they would still build without agent 3's report, so $p_3=5-5=0$.

Total pivot payments collected are **4**, far short of the **15** resource cost. If the public authority must fund the project using only these payments, there is an **11-unit shortfall**. The positive social net value 8 and truthful reporting therefore do **not** establish budget balance. This is an explicit example of the tension between efficiency, incentives and revenue adequacy. Under truthful reports, the participants' payoffs net of their pivot payments are 8, 8 and 3, respectively, assuming the authority pays the real project cost and individual utilities exclude other financing taxes. Those utilities add to 19, which does not itself equal social surplus 8 because fiscal resource cost remains outside their transfer accounts.

This calculation is a **synthetic, cost-aware public-project pivot mechanism**, not a claim about VCG implementation of every public infrastructure project. If the government cannot subsidize the project or must assign fixed tax shares to each participant, the mechanism and its incentive analysis change. With restricted communication, legal limits on transfers, and uncertain project benefits, other design trade-offs arise.

## Matching markets and mechanisms without money

In school assignment and medical matching, allocations may be based on ranked preferences and legal priority rules, with monetary transfers prohibited. Strategy-proofness can still matter, but the relevant objectives include stability and avoiding justified envy rather than maximizing dollar-valued surplus. A matching procedure for individual applicants need not be robust to couples' joint preferences or strategic claims about priorities. Institutions must implement the rule, enforce constraints and provide appeals for mistakes; a mathematical equilibrium property is not a full deployment plan.

In spectrum auctions, bidders may value packages of licenses more than the sum of separate licenses. A mechanism designed for single-item independent-private-value bidding cannot simply be applied item by item without considering exposure risk and package complementarities. Further information may be revealed during an ascending process; this changes strategic incentives and potentially the relevant equilibrium analysis.

## Empirical evaluation, fairness and institutional commitment

An implemented mechanism should be evaluated on allocation quality, participation, distributive outcomes, collusion incentives, error rates, running costs and bidder experience. Revenue in an auction can be high even if allocation is inefficient; a stable assignment can be administratively difficult; a theoretically truthful procedure can confuse participants. Differences between theoretical behavior and observed bidding may reflect beliefs, cognitive limitations or coordination, not proof that the underlying mechanism theorem is false.

Mechanism design also requires credible institutions: payment enforcement, information confidentiality, identity checks, dispute resolution and rules for changing the allocation after bidding. If agents expect the designer to alter outcomes ex post, their incentives in the announced game may be irrelevant. Welfare analysis should name the stakeholder whose objective is optimized and who bears the costs or risk.

## Source-to-claim map

- [Nobel Prize 2007 scientific background](https://www.nobelprize.org/prizes/economic-sciences/2007/advanced-information/): contributions of Hurwicz, Maskin and Myerson to mechanism design and implementation.
- [Groves (1973), *Incentives in Teams*](https://doi.org/10.2307/1914085): foundational transferable-utility incentive arrangements; the exact cost-aware pivot calculations in this page are a synthetic textbook example.
- [Myerson (1981), *Optimal Auction Design*](https://doi.org/10.1287/moor.6.1.58): foundational incentive-compatible auction analysis; the private-value examples are teaching constructions.
- [2007 research chapter](../chapters/2007.md), [2020 auctions chapter](../chapters/2020.md) and [2012 matching chapter](../chapters/2012.md): related strands, without asserting that the cost-aware public-project numbers are from an original Nobel paper.

## Exercises and worked solutions

**Exercise 1.** A second-price auction has truthful values 80, 75 and 40. Who wins and at what price? **Solution:** The 80 bidder wins and pays 75, assuming standard no-reserve rules. Their surplus is 5.

**Exercise 2.** In the public-project example, what happens if agent 1's value is 2 instead of 12? **Solution:** Total value is $2+8+3=13<15$; efficient rule does not build. Without agent 1, others' best net welfare is zero. With no project built, others' net welfare is zero, so the pivot payment for agent 1 is zero.

**Exercise 3.** Why does truthfulness not ensure that a government can afford a project? **Solution:** Individual truthful behavior is an incentive property; the government's budget constraint is separate. In the worked project, payments total 4 while cost is 15, leaving a shortfall of 11.

## Editorial status

**Version 5.4 — substantive editorial revision, not independent scholarly certification.** The public-project payment formula, arithmetic and second-price proof have been checked in this teaching environment; foundational publication identities were checked. General implementation theorems, alternative financing rules and empirical effects remain for specialist review.
