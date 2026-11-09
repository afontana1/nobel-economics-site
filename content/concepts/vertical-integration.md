---
slug: vertical-integration
title: "Vertical integration: double markups, ownership and investment incentives"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2009, 2014, 2016]
---

# Vertical integration: double markups, ownership and investment incentives

## Definition, organization and economic mechanisms

Vertical integration places successive stages of production or distribution under common ownership. It differs from horizontal integration, which combines suppliers at the same stage, and from an exclusive contract, which can coordinate independent owners without transferring residual control. Integration sometimes removes two successive markups, coordinates timing, improves quality, protects specialized investments or prevents contract hold-up. It can also reduce rival access, undermine a trading partner's investment incentives and introduce internal bureaucracy. **Ownership, efficiency and foreclosure are three different questions.**

Coase's theory of the firm and Williamson's transaction-cost scholarship examine why some transactions occur inside firms rather than through markets. Grossman and Hart (1986) formalize incomplete contracts: ownership determines who holds residual control over uses of assets that cannot be specified exhaustively in an enforceable contract. Hart and Tirole (1990) instead emphasize strategic implications for upstream and downstream rivalry. No single framework implies that all mergers of adjacent stages help or hurt consumers.

## Model A: eliminating successive monopoly markups

Assume inverse final demand $P(Q)=a-bQ$, $a>c_u+c_d$, an upstream supplier with constant resource cost $c_u$ and a downstream manufacturer with additional marginal cost $c_d$. The supplier chooses wholesale price $w$, then a downstream monopolist chooses quantity. For any $w$, the retailer solves

$$
\max_Q (a-bQ-w-c_d)Q,\qquad Q(w)=\frac{a-w-c_d}{2b}.
$$

The supplier's profit is $(w-c_u)Q(w)$, giving the upstream optimal price $w=(a-c_d+c_u)/2$ under the stated interior and zero-fixed-cost assumptions. Substitution yields final output

$$
Q_{separate}=\frac{a-c_u-c_d}{4b},\qquad Q_{integrated}=\frac{a-c_u-c_d}{2b}.
$$

Integration eliminates the wholesale markup for internal transfers, allowing a unified firm to maximize $(a-bQ-c_u-c_d)Q$. In this narrow case quantity doubles and final price falls. This is the *double marginalization* mechanism, not a universal theorem about observed integration. Upstream price may already be disciplined by alternatives, sophisticated two-part tariffs, bargaining and retail competition; under those conditions the baseline mechanism can disappear.

## Solved example 1: separate versus unified prices

Take $a=100$, $b=1$, $c_u=10$ and $c_d=10$, all hypothetical. The upstream supplier chooses $w=(100-10+10)/2=50$. A downstream monopolist then chooses $Q=(100-50-10)/2=20$, selling at $P=80$. Retail profit is $(80-50-10)20=400$ and supplier profit is $(50-10)20=800$, for a combined 1,200. The unified owner sets $Q=(100-20)/2=40$ and $P=60$, earning $(60-20)40=1,600$. Consumers face a lower final price. This comparison omits merger costs, information, competitor response and the allocation of the merger gain between owners.

## Model B: investment and residual rights

Suppose one party makes an unverifiable investment $e$ that increases joint value by $ve$, at private cost $ke^2/2$ with $v,k>0$. Ex post bargaining gives that investor a fraction $\beta\in[0,1]$ of the marginal incremental benefit. The investor chooses

$$
\max_{e\geq0}\ \beta ve-\frac{k e^2}{2},\quad e_{private}=\frac{\beta v}{k},\quad e_{joint}=\frac{v}{k}.
$$

When $\beta<1$ the investor underinvests relative to a world in which all incremental joint surplus is internalized. Ownership may alter $\beta$ by changing outside options and asset control; it does **not** mechanically set $\beta=1$. If integration reallocates bargaining power away from an essential other investor, that investor may invest less. This is precisely why a complete organizational analysis must include all noncontractible contributors rather than one focal firm.

## Solved example 2: hold-up in numbers

With $v=8$, $k=2$ and $\beta=1/2$, privately chosen effort is $e=2$ instead of efficient $e=4$. Net joint value at $e=2$ is $8(2)-(2)(2^2)/2=12$; at $e=4$ it is $32-16=16$. The gap of four units is the investment inefficiency in this teaching example, conditional on bargaining share remaining fixed. A redesigned contract, reputational commitment or arbitration system might improve incentives without integration. Nothing in this calculation predicts a firm's actual productivity after a merger.

## Counterexample and adverse effects

Suppose an integrated network supplier also competes with independent retail firms. It may gain by raising rivals' costs, degrading service quality or delaying access even when the supplier loses wholesale sales. Foreclosure incentive depends on how many customers divert to the integrated retailer and the margin on those sales. A merger can therefore reduce double markups *and* weaken competition. The two mechanisms must be calculated jointly, not invoked selectively. See [vertical foreclosure](vertical-foreclosure.md), [market power](market-power.md), [asset specificity](asset-specificity.md) and [residual control rights](residual-control-rights.md).

## Evidence and causal identification

Evaluating a merger requires counterfactual price, quality, throughput, investment and rival exit. Integrated firms may self-select into difficult supply chains, while regulators may scrutinize unusually powerful transactions; a cross-sectional correlation between ownership and performance is therefore not causal. Useful designs compare similar markets or products exposed differently to integration, estimate downstream demand substitution, calculate upstream diversion and audit contracts. Efficiency claims need evidence that claimed savings are verifiable, merger-specific and likely to reach customers, not merely an accounting transfer between entities. Detailed institutional constraints also matter: common ownership may change transfer-pricing incentives and the observability of internal costs.

The original ownership literature concerns *noncontractible investments*; a wholly contractible supply problem belongs to a different model. The foreclosure literature concerns strategic exclusion under particular commitment and contracting possibilities. Empirical predictions therefore depend on which friction has been established in the actual market.

## Policy and distribution

Competition policy should test anticompetitive ability and incentive while crediting efficiencies supported by evidence. Vertical integration can help consumers through lower final prices yet harm independent merchants if vital inputs become costly. Employment and investment effects can differ across the stages. One cannot presume that an integrated firm will pass all marginal-cost savings through, nor that every price increase reflects abuse. Related Nobel teaching chapters: [2009](../chapters/2009.md) on economic governance, [2014](../chapters/2014.md) on market power and regulation, and [2016](../chapters/2016.md) on incomplete contracts.

## Source-to-claim map

- [Grossman and Hart (1986), *The Costs and Benefits of Ownership*](https://doi.org/10.1086/261404): residual rights and investment incentives, rather than the exact quadratic example shown here.
- [Hart and Tirole (1990), *Vertical Integration and Market Foreclosure*](https://www.brookings.edu/articles/vertical-intergration-and-market-foreclosure/): strategic foreclosure mechanisms and contractual qualifications.
- [Tirole's 2014 Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/2014/tirole/lecture/): regulatory and industrial-organization context, not a merger-specific verdict.

## Assessment and worked solutions

**Exercise 1.** In Model A, if $a-c_u-c_d=60$ and $b=2$, compute both output levels. **Solution:** separate firms choose $60/(4\cdot2)=7.5$ units; the unified owner chooses $60/(2\cdot2)=15$ units.

**Exercise 2.** With $v=6$, $k=3$, $\beta=1/3$, find private and efficient investment. **Solution:** $e_{private}=(1/3)6/3=2/3$, compared with $e_{joint}=6/3=2$.

**Exercise 3.** Does a merger necessarily eliminate double marginalization when the wholesaler charged a cost-based price and a fixed franchise fee beforehand? **Solution:** no. A two-part tariff may already coordinate the marginal price while using the fixed fee to divide surplus; one must compare actual contracts rather than assume linear pricing.

## Editorial boundary

Both worked models are intentionally simplified and use constructed parameters. They are **not peer-reviewed** and neither replicates Grossman–Hart or Hart–Tirole results. Contractual enforceability, legal foreclosure tests, empirical pass-through and investment elasticities require specialist review before publication.
