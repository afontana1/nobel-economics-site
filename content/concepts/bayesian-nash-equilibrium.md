---
slug: bayesian-nash-equilibrium
title: "Bayesian Nash equilibrium"
status: deep-revision-unreviewed
related_prize_years: [1994, 1996, 2001, 2020]
last_revised: 2026-11-08
---

# Bayesian Nash equilibrium: strategic choice with private information

## 1. From uncertain facts to strategic types

In ordinary complete-information [Nash equilibrium](nash-equilibrium.md), each player is modeled as knowing the payoff functions and available strategies. Real bidders may know their valuations but not their rivals'; insurers may know customer characteristics only through noisy observations; firms may privately know marginal costs. **Bayesian games** describe this asymmetry by specifying each player's *type*, information and beliefs. A type may encode private costs, preferences, risk, information or feasibility constraints. **Bayesian Nash equilibrium (BNE)** requires the chosen action to be optimal *for each type*, given the distribution of other types and their equilibrium strategies.

Represent a Bayesian game by players $N$, types $T_i$, actions $A_i$, common prior $p(t_1,\dots,t_n)$ where appropriate, information revealed to each player, and payoffs $u_i(a_1,\dots,a_n;t_1,\dots,t_n)$. A strategy $s_i:T_i\to A_i$ is a contingent map. For a finite-type game,

$$
s_i^*(t_i)\in\arg\max_{a_i\in A_i}\sum_{t_{-i}}p(t_{-i}\mid t_i)u_i(a_i,s_{-i}^*(t_{-i});t_i,t_{-i})
$$

for every positive-probability $t_i$. With continuous types, the sum becomes an integral. For mixed strategies, integrate over opponents' randomized actions as well. The condition is *interim* optimality: the agent knows its own type but not everyone else's. This differs from ex ante welfare, before the type draw, and ex post efficiency, after all types are known.

Harsanyi's papers (1967–68) formalized a crucial transformation: one can represent asymmetric information by an initial **Nature** move selecting types, followed by type-contingent strategies. In a common-prior model the player's posterior is derived by Bayes' rule; it is not an arbitrary convenient belief. The [1994 Nobel chapter](../chapters/1994.md) traces Harsanyi's contribution.

## 2. Solved example A: the first-price sealed-bid auction

Two risk-neutral bidders privately observe independent valuations $v_i$ uniformly distributed on $[0,100]$. The highest bidder gets one indivisible object and pays its own bid; the loser pays zero. Values are purely private: my payoff from winning depends on my value, not yours. Suppose the opponent uses a strictly increasing equilibrium bid function $b(v)$. If I with value $v$ bid as if I had value $z$, I win exactly when the rival value is below $z$, with probability $z/100$. My expected payoff is therefore

$$
\Pi(z\mid v)=\big(v-b(z)\big)\frac{z}{100}.
$$

Guess a symmetric linear equilibrium $b(z)=\alpha z$. Differentiating gives $\partial\Pi/\partial z=(v-2\alpha z)/100$. For $z=v$ to be the best response of every interior type, $\alpha=1/2$. Therefore $b(v)=v/2$. A direct alternative derivation lets a bidder submit bid $b$ against the other bidder's candidate $v'/2$: winning probability is $2b/100$ for $0\leq b\leq50$, giving

$$
\Pi(b\mid v)=(v-b)\frac{2b}{100},\qquad \frac{\partial\Pi}{\partial b}=\frac{v-2b}{50}.
$$

Set the derivative to zero: $b=v/2$, with second derivative $-1/25<0$. At the boundaries, bidding above 50 cannot improve the expected payoff, since it wins for sure but increases payment; bids below zero are disallowed. Hence the candidate is a best response, not merely a first-order solution.

For value $v=80$, equilibrium bid 40 wins with probability $0.8$ and expected surplus $(80-40)(0.8)=32$. A deviation to 45 wins with probability $0.9$ but yields $(80-45)(0.9)=31.5$. These are **synthetic** numbers, not auction data. With $n$ symmetric independent uniform risk-neutral bidders the analogous formula is $b(v)=(n-1)v/n$; risk aversion, common values, reserve prices, bidder asymmetry or correlated information can change the equilibrium.

## 3. Solved example B: Bayesian updating changes whether entry is profitable

A potential entrant faces either a **strong** incumbent (probability $0.25$) or **weak** incumbent ($0.75$). Entering yields entrant payoff $-4$ if strong and $+6$ if weak; staying out pays zero. The posterior follows an information structure known to the entrant, and the incumbent's response is already incorporated in these reduced-form payoffs.

Without additional information, entry has expected payoff $0.25(-4)+0.75(6)=3.5>0$; enter is optimal. Suppose the entrant sees a noisy report $R$, with $P(R\mid\text{strong})=0.8$ and $P(R\mid\text{weak})=0.2$. Bayes' rule gives

$$
P(\text{strong}\mid R)=\frac{0.8(0.25)}{0.8(0.25)+0.2(0.75)}=\frac47\approx0.5714.
$$

The conditional expected payoff from entry is $(4/7)(-4)+(3/7)(6)=2/7>0$, so the entrant *still enters*. A common error is to treat signal accuracy $0.8$ as the posterior probability that the incumbent is strong; prior odds matter. If instead the report were more diagnostic, with $P(R\mid\text{strong})=0.96$ and $P(R\mid\text{weak})=0.04$, the posterior would be $0.24/(0.24+0.03)=8/9$, and entry payoff would be $(8/9)(-4)+(1/9)(6)=-26/9<0$: stay out after that report.

This simple illustration is a **Bayesian decision problem** given reduced-form opponent behavior, not a full two-player BNE. To model a genuine BNE one must also specify incumbent types' strategic responses and check *their* interim incentives; not every posterior decision calculation is a strategic equilibrium.

## 4. Incentive constraints and a general equilibrium construction

In a direct mechanism, a type $t$ may send a report $r$, receive outcome $x(r)$ and pay $p(r)$. If other agents' behavior is already incorporated, truth telling requires

$$
\mathbb E[u(x(t),p(t);t)\mid t]\geq\mathbb E[u(x(r),p(r);t)\mid t]\quad\forall r.
$$

These are Bayesian incentive-compatibility constraints, the foundations of [mechanism design](mechanism-design.md), [screening](screening.md) and revenue theory. They can be weaker than dominant-strategy constraints because the optimality comparison holds *in expectation* over others' types rather than pointwise at every realization of their reports.

BNE may be multiple. A bidder may use a mixed or discontinuous strategy if valuation atoms, reserve prices or information structures create ties. Continuous-type equilibrium arguments require care over supports, boundary conditions, and probabilities of tie events. A formula that is correct for uniformly distributed private values does **not** become a general formula for auctions.

## 5. Empirical interpretation and critical cases

Estimating auction values from bids requires identifying or assuming bidders' risk preferences, information, participation rules and the equilibrium mapping. Bid shading is compatible with many combinations of private values and beliefs. In procurement, bids can reflect uncertain common costs rather than purely private values, inducing [winner's curse](winners-curse.md) concerns. In insurance, selection of buyers into policies affects the distribution of privately observed types; a cross-section of premiums cannot reveal those types without further design.

Field experiments that randomize the information bidders receive can help test informational responses, but their interpretation depends on whether signals are truly exogenous and whether rival strategies adapt. Posteriors can be estimated only with sufficient data and a defensible signal-generation model. Common priors are analytical discipline, not a declaration that real people have identical or correct beliefs. Behavioral departures from Bayesian updating matter, particularly in complex high-stakes settings.

A related but different concept, **perfect Bayesian equilibrium**, imposes sequential optimality and restrictions on beliefs following histories, useful for [signaling](signaling.md) and dynamic bargaining. Bayesian Nash equilibrium by itself is a static type-contingent best-response condition. See [subgame-perfect equilibrium](subgame-perfect-equilibrium.md) for the different issue of credible contingent plans in dynamic games.

## 6. Assessment with worked solutions

**Exercise 1.** Under the two-bidder uniform model, find the expected payoff of value $v=50$ in equilibrium. **Solution:** bid 25, win probability $0.5$, conditional surplus 25; expected payoff $12.5$. A bidder reporting $v=70$ through bid 35 obtains $(50-35)(0.7)=10.5$, below $12.5$.

**Exercise 2.** With $P(S)=0.2$, signal $R$ has likelihoods $P(R\mid S)=0.9$, $P(R\mid W)=0.3$. Compute $P(S\mid R)$. **Solution:** numerator $0.18$ and denominator $0.18+0.24=0.42$, so posterior is $3/7\approx0.4286$; neither 0.9 nor 0.2 is correct after conditioning.

**Exercise 3.** Does the first-price shading formula $b(v)=v/2$ hold for a second-price sealed-bid auction? **Solution:** no. With independent private values and quasilinear payoffs, bidding one's valuation is weakly dominant in a conventional second-price auction; the winner pays the rival's bid, not its own. Mechanism and payment rules are essential.

## Source-by-claim map and provenance

| Statement | Reading route | Status |
|---|---|---|
| Bayesian transformation and common-prior formulation | [Harsanyi (1967), *Management Science* 14, 159–182](https://doi.org/10.1287/mnsc.14.3.159); related Parts II–III (1968) | Publisher metadata and abstract checked; full text not independently audited |
| Theoretical information-economics context | [1994 Nobel Prize](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) | Institutional source |
| First-price shading and updating exercises | Synthetic risk-neutral uniform-value model; elementary Bayes calculations | Derived here and independently testable; no empirical replication implied |

**Editorial status:** substantial unreviewed teaching revision, 8 November 2026; numerical script verifies selected cases, while field identification and theorem completeness require additional review.
