---
slug: budget-balance
title: "Budget balance in mechanisms: transfers, public projects and incentive trade-offs"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 2007, 2020]
---

# Budget balance in mechanisms: transfers, public projects and incentive trade-offs

**Definition.** A mechanism is **ex post budget balanced** if the transfers collected from its participants exactly cover the transfers or expenses it must pay for every realized type profile, with the definition of eligible financing made explicit. **Weak** budget balance commonly means no deficit; depending on convention, a surplus may be retained or redistributed. Budget balance is a distinct requirement from allocative efficiency, individual rationality and incentive compatibility. The tension is central to [VCG mechanisms](vcg-mechanism.md), [public-goods provision](public-goods-provision.md), [Lindahl pricing](lindahl-pricing.md), and [2007 mechanism design](../chapters/2007.md).

## 1. Exact versus weak balance

Let $t_i(v)$ be the monetary transfer *paid by* agent $i$ when the vector of reported types is $v$, and let $K(q(v))$ be the monetary production expense of the chosen allocation $q(v)$. With this sign convention, exact ex post budget balance requires $\sum_i t_i(v)=K(q(v))$ for every admissible $v$. Weak no-deficit balance requires $\sum_i t_i(v)\ge K(q(v))$. Some auction settings set $K=0$ and compare revenue with payouts; in public projects, omitting the real project cost from the identity would give a misleading appearance of balance.

Ex ante budget balance is weaker: it requires equality of *expected* receipts and expenses under an assumed distribution of values. It may allow deficits for some realizations, so the institution needs financing or reserves. Interim balance conditions are defined conditional on a participant's information. Which notion is appropriate depends on the law, credit access and whether government can use external taxation.

## 2. A transparent public-project example

Suppose a single project costs $K=9$ and two citizens have private values $v_1=7$ and $v_2=6$. Social surplus if built is $7+6-9=4>0$, so efficiency says to build. A Clarke pivot mechanism may choose the efficient project and charge each person the external harm that their presence imposes on everyone else. In the public-project normalization, the pivotal tax on agent $i$ at a built outcome can be written

$$
t_i=\max\{0,\sum_{j\ne i}v_j-K\}-\left(\sum_{j\ne i}v_j-K\right),
$$

provided that without agent $i$ the project would not be built and zero is the alternative. Here person 1's payment is $0-(6-9)=3$; person 2's is $0-(7-9)=2$. Both have incentives to reveal values truthfully under standard quasi-linear private-value assumptions, but **total revenue is only 5 while cost is 9**, a deficit of 4. This is not an arithmetic error: truthful pivotal payments are tied to externalities, not to cost recovery.

## 3. Why this is an incentive problem, not just an accounting error

If the government tries to close the deficit by adding a flat 2-unit fee to each participant irrespective of their report, the marginal truthfulness incentives may remain unchanged *conditional on mandatory participation*. But it may cause an agent to refuse participation if opting out is allowed, and the allocation chosen without that participant can change. If the extra charge varies with the person's own report, it can distort reporting incentives. Thus a balancing adjustment must be examined under the full mechanism's message, allocation, transfer and participation rules.

Likewise, distributing all surplus in a VCG auction to participants based on their own reported bids can change dominant-strategy incentives. Some rebates can be designed to preserve certain incentives, but that does not mean every efficient truthful mechanism can be made exactly budget balanced in every environment. The classic design trade-offs are sharper when private information, unrestricted type domains and voluntary participation are all imposed.

## 4. Public projects versus private allocation

A private-goods auction normally transfers an existing object from seller to buyer. If the seller is among the modeled agents, the transfer paid to the seller must be included to assess the entire economy's budget, not just the auctioneer's revenue. A public project differs because constructing it consumes real resources even if no person receives a payment equal to the cost. Mechanism designers distinguish budget balance among participants from financing an external production technology.

In a simple bilateral trade, a buyer values an object at $v$ and a seller has opportunity cost $c$. Efficient trade occurs if $v\ge c$. Asking both agents to reveal their private values creates competing demands for truthful reporting, voluntary trade and zero-deficit transfers. With rich overlapping type distributions, there are fundamental impossibility results under familiar assumptions. Yet those conclusions do not cover every institutional detail: repeated trade, third-party subsidies, asymmetric information and restricted domains can change feasibility.

## 5. Lindahl prices and why they do not settle revelation

The [Lindahl model](lindahl-pricing.md) computes personalized public-good prices that add to marginal cost. In the linked logarithmic example, prices $2.4$ and $1.6$ sum to unit cost 4 at efficient provision $G=4$, and payments $9.6+6.4=16$ finance the total linear cost exactly. This makes Lindahl prices attractive as a joint *allocation and cost-sharing benchmark*.

However, each person's personalized price requires knowledge of their marginal benefit. When people report their benefit functions strategically, the final price and quantity can depend on the reports. Price-taking optimization after prices are assigned is not proof that true reporting is optimal during price formation. The Lindahl and VCG examples therefore illustrate **different institutional strengths and weaknesses**: one is naturally aligned with marginal-cost financing given known valuations, and the other elicits values under particular incentive assumptions without automatically financing the project.

## 6. Surpluses, subsidies and implementation

A surplus does not disappear simply because it is labeled “mechanism revenue.” The institution must decide whether to retain it, spend it on public services, distribute it as rebates or return it to taxpayers. Those uses can affect incentives and distribution. A subsidy may be justified where providing the mechanism creates additional external benefits, but it needs a fiscal source. A mechanism balanced only after a contingent central-government bailout is not strictly balanced within the participants' accounts.

Public organizations also have administrative, verification and enforcement costs. Strong ex post balance may be required for financial sustainability, while ex ante balance might be acceptable for an agency with reserves and predictable large-scale pooling. A useful institutional proposal explicitly reports allocation efficiency, incentive properties, budget balance, individual participation, equity and robustness to collusion. It should not quietly swap the definition of balance when moving from theory to a policy recommendation.

## 7. Empirical and strategic limitations

The pivot-payment example assumes values are privately known, quasi-linear in money and do not exhibit interdependent valuations. Participants might coordinate reports, be liquidity constrained or have preferences about the fairness of contributions. Collective valuation of nonmarket benefits is difficult to measure. Administrative choices such as compulsory participation or external public financing can alter conclusions without changing the algebra of the pivot tax.

The project example contains only two citizens and one yes/no decision; large school, procurement or spectrum mechanisms may require different payment and budget rules. A claim that a mechanism is “truthful, efficient and self-financing” must specify the equilibrium concept, domain, transfer convention, participation rule and financing boundary. Without these details, the property is neither demonstrated nor easily falsified.

## 8. Exercises and solutions

**A. Pivotal charges.** A project costs 9 and two agents value it at 7 and 6. Compute the pivotal charges. **Solution:** agent 1 pays 3 and agent 2 pays 2, for total 5; the funding shortfall is 4.

**B. Cost recovery.** Why not automatically label the mechanism balanced because both agents make positive payments? **Solution:** positive collections are not sufficient; they must be compared to the actual project expense of 9.

**C. Mandatory flat fee.** Can a report-independent participation fee change whether a truthful mechanism is attractive to join? **Solution:** yes; even if truthfulness conditional on entry remains intact, participation constraints can fail when fees rise.

## 9. Original research and review boundary

[Clarke (1971)](https://doi.org/10.1007/BF01726210) develops pivotal pricing for public goods; [Green and Laffont (1979)](https://green.scholars.harvard.edu/publications/incentives-public-decision-making) provide a classic treatment of public preference revelation and constraints; [Samuelson (1954)](https://doi.org/10.2307/1925895) identifies the allocative efficiency condition. The two-agent example here is synthetic and the deficit is independently computed. This is not a full impossibility proof; stronger claims depend on the precise environment and should be checked against the original formal theorems before use in research or policy design.
