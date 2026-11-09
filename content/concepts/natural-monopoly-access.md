---
slug: natural-monopoly-access
title: "Natural-monopoly access: fixed costs, tariffs and competition"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2014]
---

# Natural-monopoly access: fixed costs, tariffs and competition

## Definition and the economic dilemma

An infrastructure network may be least costly to supply through one system over a relevant range of demand, even while retail services operating on top of it could sustain competition. This is the access-pricing problem for telecommunications, electricity transmission, rail, water and some digital interfaces. Natural monopoly means *cost subadditivity over a specified range*, not simply that the observed industry currently has one provider. An access tariff must trade off efficient use of the bottleneck, fixed-cost recovery, investment incentives, and rivals' ability to compete on fair terms.

Laffont and Tirole (1994) study access pricing with incomplete information, regulation and the difficulty of separating network costs from competitive-service costs. Tirole's 2014 prize research also illustrates why rules that would be optimal with perfectly known costs need not be feasible when firms have private cost information and political or informational constraints. The simple calculations here do not purport to reproduce their optimal formula.

## Technology, marginal cost and the need to finance the network

Let network total cost for positive volume be $C(q)=F+cq$, with fixed cost $F>0$ and marginal cost $c>0$. Average cost is $AC(q)=F/q+c$, which falls as $q$ expands. For two positive sub-networks with total traffic $q_1+q_2$, their combined fixed costs are $2F$ rather than $F$. In this stylized range a single network has a cost advantage of $F$. This does not establish that one owner should provide all retail services, nor that a single system is efficient at every possible demand level.

Suppose consumer inverse demand is $P(q)=a-bq$, with $a>c$ and $b>0$. A usage tariff $p=c$ yields quantity $q=(a-c)/b$, the allocatively efficient short-run level if there are no congestion, quality or information externalities. But network operating profit is $(p-c)q-F=-F$. An unrestricted uniform profit-maximizing monopoly instead chooses $q=(a-c)/(2b)$, raising price to finance the network and perhaps earning excessive monopoly rents.

The break-even uniform tariff must solve

$$
(p-c)\frac{a-p}{b}=F.
$$

This equation can have two roots, one root or no feasible real root depending on the maximum gross contribution obtainable from the demand curve. If users have heterogeneous willingness to pay and fixed charges are practical, a two-part tariff can often perform better than a high usage markup: set a marginal usage price close to marginal cost and recover network fixed costs through a subscription fee. But such fixed fees may exclude low-income or occasional users, and participation depends on the distribution of individual surplus.

## Solved example 1: the two break-even prices

Take hypothetical $P=100-q$, $c=20$, and $F=100$. Marginal-cost pricing gives $p=20$, $q=80$, and a shortfall of $100$. Write $x=p-20$, so $q=80-x$. Break-even requires $x(80-x)=100$, or $x^2-80x+100=0$. The roots are $x=40\pm\sqrt{1500}$, so the low-price root is about $p=21.2702$ with $q=78.7298$; the high-price root is about $p=98.7298$ with $q=1.2702$. Both technically recover costs in the model, but the high-price solution excludes almost all users. A regulator cannot infer welfare from accounting break-even alone.

## Solved example 2: fixed-cost recovery via traffic fees

Suppose a wholesale network has fixed cost $F=400$, incremental cost $c=2$ per usage unit and a contractually expected $100$ units. A usage price of $2+400/100=6$ covers cost *if* usage stays at 100 units and there are no other transfers. If the price increase leads traffic to fall to 50, revenue at six is $300$, while cost is $400+2(50)=500$, leaving a deficit of $200$. The mechanical tariff is not self-financing when quantity adjusts. The break-even price is endogenous to demand; treating initial volume as fixed makes a common regulatory arithmetic error.

## Access to downstream competitors

A network owner may also sell retail services. It then has two roles: sell bottleneck access to rivals and compete against those rivals downstream. A nondiscriminatory access fee close to incremental network cost can encourage downstream competition but may need separate funding of common fixed cost. A high fee can protect a retail affiliate, and a very low fee can reduce investment or induce overuse if capacity is congested. Designing an access charge requires examining downstream diversion, investment payback and the costs of monitoring service quality as well as posted price.

A pure cost-plus rule creates incentives to overstate the cost base. Price-cap regulation limits price growth but may encourage quality degradation unless quality is measured. Franchise bidding and public ownership have their own commitment and information problems. None is a single universal solution. The relevant choice depends on asset life, regulator commitment, technology, ability to target subsidies, and whether independent retailers can compete using interfaces that remain genuinely open.

## Failure cases and empirical tests

If electricity transmission is congested, an extra unit of flow can impose external system costs; setting usage price equal to engineering marginal maintenance cost alone would be inefficient. If demand is too small relative to $F$, no tariff on actual usage can finance the network without subsidy. If a regulator cannot credibly promise future cost recovery, private investment may be deterred even though low short-run tariffs benefit present consumers. A public subsidy requires an explicit fiscal cost and may need safeguards against padding costs.

Data should include verified fixed and incremental expenditures, traffic by time and location, service quality, unmet demand, rival retail prices, consumer switching, and capital replacement schedules. Analysts must distinguish physical network costs from transfer prices and shared corporate overhead. A difference in prices across regulated territories may reflect demand, terrain, historic investment or service obligations rather than the tariff formula alone. Cost audits and quasi-experimental policy changes help, but each identifies a limited counterfactual.

## Research references and relationships

- [Laffont and Tirole (1994), *Access Pricing and Competition*](https://doi.org/10.1016/0014-2921(94)90046-9): foundational access-pricing analysis with incomplete information.
- [Tirole's 2014 Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/2014/tirole/lecture/): background on regulation, incentives and information.

Read alongside [market power](market-power.md), [vertical integration](vertical-integration.md), [vertical foreclosure](vertical-foreclosure.md), and [incentive regulation](incentive-regulation.md). The [2014 research chapter](../chapters/2014.md) provides wider prize context; a publisher link gives a citation route but not necessarily unrestricted paper access.

## Assessment and solutions

**Exercise 1.** For $F=300$, $c=4$ and $q=100$, what is average cost? **Solution:** $AC=300/100+4=7$. This is not necessarily the equilibrium market price because traffic may respond.

**Exercise 2.** With the same costs, what is profit at $p=4$ and $q=100$? **Solution:** $(4-4)100-300=-300$; marginal-cost pricing alone fails to recover the fixed cost.

**Exercise 3.** If consumers can avoid a fixed fee by disconnecting, does a two-part tariff guarantee efficient usage and efficient participation? **Solution:** it can set efficient *conditional* usage at $p=c$ but exclude consumers whose expected surplus is below the fee. Welfare and distribution depend on participation and the feasibility of targeted subsidies.

## Editorial status

All numbers and regulatory choices are synthetic teaching illustrations. The manuscript is **not peer-reviewed**, and the exact access-pricing results of the cited papers, jurisdictional obligations and empirical results still require independent checking. Low average cost, fixed-cost recovery and efficient access must not be conflated.
