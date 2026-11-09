---
slug: vcg-mechanism
title: "Vickrey–Clarke–Groves (VCG) mechanism"
status: deep-revision-unreviewed
related_prize_years: [1996, 2007, 2020]
last_revised: 2026-11-08
---

# VCG mechanism: truthfulness through externality payments

## 1. The design problem and its assumptions

When a public authority or auctioneer must allocate scarce goods, each participant may know its own valuation better than the designer does. A **Vickrey–Clarke–Groves (VCG)** mechanism chooses an allocation maximizing the sum of *reported* quasilinear values and charges transfers chosen so that truthful reporting is a **weakly dominant strategy** under the model's assumptions. Its defining trick is to make an individual's payoff equal to aggregate surplus, apart from a term unaffected by their own report.

Set $N$ of agents, feasible alternatives $x\in X$, and private valuation $v_i(x)$ measured in transferable money units. An agent's quasilinear utility is $v_i(x)-p_i$ if $p_i$ is a payment **by** that agent. Reports are $\hat v_i$. The mechanism selects

$$
x^*(\hat v)\in\arg\max_{x\in X}\sum_{j\in N}\hat v_j(x).
$$

For Clarke **pivot** payments, agent $i$ pays the difference between maximal welfare others could achieve without $i$ and the actual welfare obtained by others in the chosen allocation:

$$
p_i(\hat v)=\max_{x\in X_{-i}}\sum_{j\ne i}\hat v_j(x)-\sum_{j\ne i}\hat v_j(x^*(\hat v)).
$$

The definition of $X_{-i}$ must specify the feasible alternatives when agent $i$ is absent; agents other than $i$, including a government cost account where applicable, must be represented consistently. In a conventional private-goods allocation, it is common to use the same alternatives with agent $i$'s allocation forced to be empty. Public-project calculations below instead explicitly include project cost as a fixed social cost so the accounting is unambiguous.

The broader Groves class permits other payment terms $h_i(\hat v_{-i})$ depending only on other agents' reports. Pivot payments are one useful selection, not the only truthful transfer rule.

## 2. Derivation: why truthful reporting is dominant

Hold the reports of everyone except $i$ fixed, and let the true type of agent $i$ be $v_i$. Under a Groves transfer $p_i=h_i(\hat v_{-i})-\sum_{j\ne i}\hat v_j(x^*)$, the agent's realized utility is

$$
\begin{aligned}
u_i&=v_i(x^*)-p_i\\
&=v_i(x^*)+\sum_{j\ne i}\hat v_j(x^*)-h_i(\hat v_{-i}).
\end{aligned}
$$

The final term cannot be changed by $i$'s report. If it reports $v_i$ truthfully, the allocation rule selects an $x^*$ that maximizes precisely the variable part of this utility, $v_i(x)+\sum_{j\ne i}\hat v_j(x)$, over feasible $x$. Any misreport can only select an alternative with weakly lower true utility. Thus truthfulness is **weakly dominant** regardless of what others report. The argument requires that the designer can maximize the reported objective, that reported types cover actual valuations in the relevant domain, and that utility is quasilinear. It is not a blanket guarantee against collusion, false identities, budget constraints, or externalities omitted from valuations.

## 3. Solved example A: the second-price sealed-bid auction

One item is available to three bidders with private values $v_1=100$, $v_2=80$, $v_3=50$; each bidder wants at most one item, and the item has zero seller cost. The efficient assignment goes to bidder 1. Without bidder 1, the other bidders can obtain maximum welfare 80 by giving the item to bidder 2; with bidder 1 present, the other bidders get zero value. The pivot payment is **80**. Bidder 1's utility is $100-80=20$. Losers pay zero because their presence does not reduce the maximal surplus attainable by others under this allocation.

If bidder 1 reports 120 instead of 100, they still win and pay 80, gaining nothing. If they report 70, bidder 2 wins, so bidder 1 gets zero rather than 20. This illustrates why paying the **second-highest bid**, rather than one's own, eliminates the basic first-price incentive to shade in a conventional private-value single-item setting. Truth-telling is weakly, not strictly, dominant: various false bids may lead to exactly the same outcome and payment.

## 4. Solved example B: a public project and a budget deficit

A project costs the authority $100$ and would generate private benefits $(v_1,v_2,v_3)=(70,50,20)$. The efficient decision is to build because total benefit is $140>100$. Include the project cost in social welfare: $W(x)=x(v_1+v_2+v_3-100)$ with $x\in\{0,1\}$. The pivot charge to each citizen compares the welfare of **other citizens net of the project's cost** with and without that citizen's participation.

Without citizen 1, benefits from citizens 2 and 3 total 70, less than cost 100; the optimal decision is not to build, giving others welfare zero. When the project is built in citizen 1's presence, those others plus the project-cost account have welfare $50+20-100=-30$. Thus $p_1=0-(-30)=30$.

Without citizen 2, total remaining benefits equal 90 and project welfare is negative, so optimal other-agent welfare is zero. Under the chosen build outcome, others plus cost account have $70+20-100=-10$, hence $p_2=10$. Without citizen 3, the two remaining values sum to 120, already enough to build; other welfare is 20 with or without citizen 3, so $p_3=0$. The authority collects **$40$**, only part of the $100$ construction cost; **$60$ of external finance is needed** if the authority must pay the contractor. The pivot calculation does not demonstrate fiscal self-financing.

Citizen 1's net utility is $70-30=40$, citizen 2's is $50-10=40$, and citizen 3's is 20. All are nonnegative here. The aggregate fiscal deficit is a property of this teaching instance, not proof that every VCG mechanism has a deficit. Payment balance depends on the domain, outside options and feasible transfers.

## 5. Conditions and limitations that matter in practice

**Efficiency versus budget balance:** VCG implements welfare maximization among the modeled alternatives under truthful reports, but the payment rule generally does not ensure revenues equal costs or seller requirements. Some settings have surplus revenue; others create deficits. Mechanism design seeks tradeoffs across efficiency, incentives, participation and financial feasibility.

**Collusion and false names:** The dominant-strategy proof compares *one agent's unilateral misreport* holding others' reports fixed. It does not rule out coordinated deviations by groups or bidding through multiple identities. In auctions with complementarities, VCG payments can be vulnerable to manipulation and can create outcomes outside the core; [combinatorial auctions](combinatorial-auctions.md) compares alternative payment designs.

**Externalities and distribution:** If an allocation affects unreported third parties, optimizing summed submitted valuations does not necessarily maximize *social* welfare. If a bidder has a binding budget, can default on payments, or values losing rivals' allocations, quasilinearity and private-value assumptions may fail. Implementing exact welfare maximization can be computationally difficult with many packages.

**Empirical evaluation:** Researchers can measure allocation, revenue, bidding costs, participant entry, bid shading and outcomes under alternative payment rules. Observed truthfulness is hard to identify from bids alone because true valuations are private. Laboratory experiments can vary rules while keeping assigned values known, but real auctions include learning, common values, financing constraints and legal restrictions. Robustness and distribution matter as much as formal incentive claims.

## 6. Exercises and verified solutions

**Exercise 1.** In the one-item auction, replace the losing values 80 and 50 with 95 and 60. What does bidder 1 pay when their value remains 100? **Solution:** 95, the value of the best alternative bidder. Their utility is 5. If their actual value were 90, the highest-valued bidder would instead be the bidder with value 95, and truthful bidding makes the 90-valued bidder lose and pay zero.

**Exercise 2.** In the public project example, remove citizen 3 before deciding, but keep citizens 1 and 2. Does the efficient project proceed? **Solution:** yes: $70+50-100=20>0$. That is why citizen 3's pivot charge is zero in the original example; this answer does not imply citizen 3 places no value on the project.

**Exercise 3.** Explain in one equation why a bidder cannot profit from a unilateral misreport under the Groves rule. **Solution:** their payoff equals $v_i(x^*)+\sum_{j\ne i}\hat v_j(x^*)-h_i(\hat v_{-i})$, and truthful reporting causes $x^*$ to maximize the first two terms. $h_i$ does not depend on their report, so no misreport produces a strict improvement.

## Attribution and source-by-claim map

| Claim | Foundational reading | Evidence scope |
|---|---|---|
| Second-price single-item incentive idea | [Vickrey (1961), *The Journal of Finance* 16:8–37](https://doi.org/10.1111/j.1540-6261.1961.tb02789.x) | Publisher bibliographic record verified |
| Public-goods incentive transfers | [Clarke (1971), *Public Choice* 11:17–33](https://doi.org/10.1007/BF01726210) | Publisher record verified |
| General Groves-family transfers | Groves (1973), *Incentives in Teams*, *Econometrica* 41:617–631 | Bibliographic attribution; full article proof not independently audited |
| Single-item and public-project pivot numerics | Synthetic models in this article | Recalculated by release checker; not historical auction statistics |
| Broader mechanism-design context | [2007 Nobel Prize](https://www.nobelprize.org/prizes/economic-sciences/2007/summary/) | Institutional context |

**Editorial status:** substantial unreviewed teaching revision, 8 November 2026. Related: [mechanism design](mechanism-design.md) · [revelation principle](revelation-principle.md) · [incentive compatibility](incentive-compatibility.md) · [combinatorial auctions](combinatorial-auctions.md) · [2007 chapter](../chapters/2007.md).
