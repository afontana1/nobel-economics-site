---
slug: climate-public-goods-game
title: "Climate cooperation: public goods, free riding and coalition design"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Climate cooperation: public goods, free riding and coalition design

**Definition.** Emissions reductions supply a partly nonexcludable global benefit: people in one jurisdiction benefit from reductions undertaken elsewhere. National governments, however, pay much of their own short-run mitigation cost, creating incentives to free ride on others. A cooperative global optimum is therefore generally different from a Nash equilibrium of unilateral policies. The argument complements—not replaces—domestic carbon-price analysis. See [carbon pricing](carbon-pricing.md), [common-pool resources](common-pool-resources.md), and the [2018 chapter](../chapters/2018.md).

## 1. Derive a simple public-good underprovision result

Suppose $n$ symmetric countries choose nonnegative abatement $a_i$; total abatement is $A=\sum_i a_i$. Each obtains benefit $bA$ and pays private cost $c a_i^2/2$, giving

$$
u_i=b\sum_{j=1}^{n}a_j-\frac{c}{2}a_i^2,\qquad b,c>0.
$$

The unilateral first-order condition is $b-ca_i=0$, so a Nash equilibrium has $a_i^N=b/c$. A global planner maximizes $\sum_i u_i=n bA-c\sum_i a_i^2/2$ and therefore sets $a_i^G=nb/c$ at an interior solution. Each country accounts only for its private benefit $b$ from an extra unit, whereas globally the benefit equals $nb$. With $n=3$, $b=4$, $c=2$, Nash abatement is 2 units per country, total 6; the cooperative solution is 6 per country, total 18.

At Nash, each country's payoff equals $4(6)-2^2=20$; under cooperation, it equals $4(18)-6^2=36$. The cooperative allocation is better for everyone in this symmetric toy case, but unilateral deviation from a cooperative profile can still be profitable if others' abatement is fixed. At $a_i=6$ while the other two maintain 6, a country can reduce its own $a_i$ toward its best response 2; this is exactly the incentive that makes enforcement important. These are invented payoff units, not estimates of any country's climate treaty preferences.

## 2. Asymmetry and negotiated burdens

Real countries differ in historic emissions, vulnerability, income, mitigation technology and energy security. With country-specific benefits $b_i$ and costs $c_i a_i^2/2$, private optimum is $a_i^N=b_i/c_i$, while a planner values the sum of all countries' marginal benefits and chooses $a_i^G=(\sum_j b_j)/c_i$ in this linear benefit setup. More abatement by an inexpensive country can minimize global cost, but who funds it raises equity and incentive questions. Transfers can make agreements acceptable without requiring identical national abatement levels.

There may be strategic complementarities rather than pure free-riding when clean-technology learning lowers global costs or policy leadership changes other countries' political feasibility. Border adjustments, trade sanctions and technology sharing can reshape the payoff game. Their effectiveness depends on information, verification and institutional credibility, not just on announcing a target. Retaliation and leakage are plausible costs; a club should be evaluated against the full counterfactual, including nonmembers' responses.

## 3. Repeated interaction and coalition stability

If governments interact repeatedly, future losses from breaking an agreement can support greater cooperation when commitments are observable and penalties credible. Consider a one-shot temptation to save 8 from cheating and a resulting loss of 3 per future period if cooperation collapses. With common discount factor $\delta$, the no-cheating condition in a simple trigger strategy is $8\le\delta 3/(1-\delta)$, or $\delta\ge8/11\approx.7273$. This calculation illustrates how continuation value can discipline defection; it requires punishment strategies that are themselves credible and verifiable. International agreements face uncertainty over political turnover, future technology and reporting quality, which can destabilize repeated-game incentives.

Coalition stability is separate from globally optimal policy. A treaty may be self-enforcing but have weak ambition, or ambitious but lack sufficient participation. Climate clubs can link membership benefits or penalties to verifiable commitments, but their institutional design must consider distributive fairness, trade-law constraints and whether monitoring distinguishes policy effort from emissions outcomes. More stringent obligations can sometimes shrink membership and reduce total abatement.

## 4. Monitoring, leakage and equity

Territorial emissions inventories can fall as carbon-intensive production relocates, while global emissions remain unchanged. A robust evaluation measures emissions embodied in trade and distinguishes causal effects of agreements from changes in global energy prices or economic cycles. Carbon offsets can reduce measured national obligations without equivalent additional reductions if baselines are inflated or storage is not permanent. Credible monitoring, reporting and verification are necessary for incentives to work.

Equity questions shape participation: countries responsible for past emissions or with greater fiscal capacity may accept different duties from poorer countries seeking development. An agreement imposing identical absolute reductions may be politically infeasible and economically wasteful. Technology transfers, climate finance and differentiated contributions can address some constraints but also introduce moral hazard if contingent payments are difficult to verify. Cooperative surplus calculations alone do not settle questions of historical responsibility or procedural justice.

## 5. Exercises and counterexamples

**A.** With $n=2$, $b=3$, $c=3$, compute symmetric choices. **Solution:** Nash $a_i=1$, global cooperative $a_i=2$, so totals are 2 and 4, respectively.

**B.** In the repeated-game incentive expression above, check $\delta=.5$. **Solution:** future punishment value is $.5\times3/(1-.5)=3$, below the 8 temptation, so the proposed cooperation is not sustainable by that punishment.

**C.** A treaty sets identical carbon prices but countries differ in fossil-fuel subsidies and emissions monitoring. Does it ensure identical marginal incentives? **Solution:** no. Net effective marginal prices and enforcement depend on subsidies, exemptions and reliability of emissions measures.

## 6. Primary research and limits

[Nordhaus (2015)](https://doi.org/10.1257/aer.15000001) develops a climate-club analysis with potential participation incentives; the simplified linear-benefit game above is not its calibrated model. [Ostrom (1990), *Governing the Commons*](https://www.cambridge.org/core/books/governing-the-commons/7AB7AE11BADA84409C34815CC288CD79) documents diverse institutional solutions in smaller-scale common-pool-resource systems and cannot be mechanically generalized to global climate cooperation. No real emissions treaty, membership rule or welfare estimate has been replicated here. Related: [negative externalities](negative-externalities.md), [intergenerational discounting](intergenerational-discounting.md), and [common-pool resources](common-pool-resources.md).

## 7. Strategic complements, learning and club incentives

The linear-benefit model delivers strict free riding, but a technological-learning externality can create additional cross-country spillovers. Suppose clean deployment in one country lowers technology costs for others through production experience or open research. Then a government's abatement choice changes not only current global carbon damages but also future mitigation costs abroad. In a richer game, domestic clean investment can become a strategic complement: commitments by one large market induce investment and political support elsewhere. This does not guarantee cooperation; it means the net reaction function can change sign depending on innovation, trade and domestic political constraints.

Another issue is coalition punishment. A club can threaten a tariff on nonmembers, but if imposing it is costly to members or violates existing agreements, the threat may not be credible. Trade sanctions can also affect poor countries disproportionately. An actual coalition model needs outside options, policy heterogeneity and an explicit stage game for sanctions. Without those conditions, the repeated-game discount-factor inequality proves only a stylized incentive constraint, not the stability of a real international climate treaty.

A government that announces a target but fails to monitor methane and land-use changes may induce accounting rather than physical abatement. Equating certified policy effort with verified reductions requires trustworthy inventories, additionality rules and enforcement institutions. These governance issues link global climate politics to [common-pool resource institutions](common-pool-resources.md).
