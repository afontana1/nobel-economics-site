---
slug: research-appropriability
title: "Research appropriability: private returns, social benefits, and patent design"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Research appropriability: private returns, social benefits, and patent design

## Definition and central tension

**Research appropriability** is the extent to which an innovator or research investor can capture the economic value created by an invention. An idea may benefit consumers, rival firms, future inventors, workers, and suppliers beyond the original investor. Conversely, a successful inventor might capture revenue through patents, first-mover advantage, contracts, secrecy, complementary services, or manufacturing capacity. The ability to capture value helps fund costly and risky discovery, but can conflict with broad access once the idea exists.

The appropriability problem is not identical to the presence of a patent. Effective protection depends on enforceability, scope, litigation cost, ease of imitation, market demand and the speed of technological change. Nor does every spillover imply too little innovation: research races can duplicate effort or displace the profits of existing inventions. The welfare question is the *marginal social value* of an additional research project compared with its marginal resource cost and opportunity costs.

Romer's research-based growth model emphasizes non-rival designs and imperfect competition; Aghion and Howitt add creative destruction. Nordhaus measures the share of innovation returns captured by producers in a particular historical setting, while Bloom, Schankerman and Van Reenen distinguish positive technological spillovers from negative product-market rivalry. See the [2018 chapter](../chapters/2018.md), [2025 chapter](../chapters/2025.md), [non-rival ideas](non-rival-ideas.md), and [quality-step growth](quality-step-growth.md).

## A simple private versus social marginal-return model

Let research effort $r\geq0$ cost $C(r)$, with $C'>0$ and $C''>0$. Suppose a firm expects appropriable value $P(r)$, and other beneficiaries receive an additional $E(r)$. With no other externality, a private interior choice satisfies

$$
 P'(r_p)=C'(r_p),
$$

whereas a utilitarian social benchmark with transferable benefits satisfies

$$
 P'(r_s)+E'(r_s)=C'(r_s).
$$

If $E'>0$ and marginal costs rise, the planner generally prefers more effort than the private firm, subject to regularity and uniqueness. This comparison is not a universal subsidy prescription: the functions may already embody competition, monopoly distortions, business stealing, environmental damages, and subsidies. $E$ can also be negative for rivals whose discoveries are rendered obsolete, although those lost producer rents need not be equal to a loss of total welfare.

In a small local calculation, suppose an additional unit of R&D creates 12 units of appropriable marginal value and 8 units of external marginal benefit. If it costs 15, the private net return is $12-15=-3$, so the firm declines, while the benchmark social net return is $12+8-15=5$, so the activity can be worthwhile. The wedge is evaluated at the margin; adding costs and gains for whole industries requires a richer dynamic model.

## An explicit quadratic research problem

For a transparent comparative-static exercise, set private value $P(r)=20r-r^2$, external value $E(r)=8r$, and real cost $C(r)=4r+r^2$, with $r$ restricted to a nonnegative interval where the expressions are sensible. Then

$$
 \Pi(r)=16r-2r^2,
 \quad \Pi'(r)=16-4r;
 \qquad W(r)=24r-2r^2,
 \quad W'(r)=24-4r.
$$

The private optimum is $r_p=4$, while the social optimum is $r_s=6$. Marginal external benefit is 8 per unit, so a constant per-unit research subsidy of 8 produces a private marginal condition equal to the planner's in this highly simplified environment. The subsidy is financed by someone; a full welfare calculation must include fiscal cost and the marginal cost of public funds. Research budgets may be measured in years, laboratories, or effort units; the toy $r$ is deliberately abstract.

## Solved example 1: measuring missed net benefit

In the quadratic model, total social surplus at the private optimum is $W(4)=24(4)-2(16)=64$. At the social optimum, $W(6)=24(6)-2(36)=72$. The surplus difference is 8 in the model's arbitrary value units. It is **not** equal to the subsidy budget: at $r=6$, a subsidy of 8 per unit would produce gross transfers of 48, but transfers are not themselves social resource costs when financed lump-sum without distortion. Real tax administration and distortions, omitted here, may change the policy result.

## Solved example 2: a business-stealing counterweight

Now assume each extra unit of research creates technological spillovers worth 8 but also causes a social loss of 5 through duplication, congestion or genuinely wasted displacement effort. The net external effect is only 3. Using the same private marginal schedules, the social derivative becomes $W'(r)=16+3-4r=19-4r$, giving $r_s=4.75$, not 6. If the negative effect exceeded 8, the sign could reverse. Private profits lost by an incumbent alone should not automatically be classified as lost social surplus; consumer gains from lower prices and improved quality matter.

## Institutional failure cases

A long, broad patent can protect expensive inventions that would otherwise never be developed. It can also obstruct cumulative innovation if subsequent researchers must license numerous complementary claims. A short, narrow patent may foster rapid adoption yet fail to fund an especially costly clinical trial. Trade secrets might hide safety-relevant information, whereas disclosure requirements can allow eventual learning. The choice depends on research fixed costs, imitation speed, sequential innovation, demand elasticity, and administrative capacity.

A subsidy based purely on recorded spending can reward relabeling, consultant fees, or research projects firms would have undertaken anyway. In a sector with scarce researchers, a uniform subsidy can raise wages without proportionally increasing useful discoveries. Innovation may also create unequal labor-market impacts even when aggregate surplus is positive; productivity gains can coincide with displacement of specific skills.

## Identification and empirical evidence

Private research returns are often estimated from firm valuation, revenue and profits; social returns require observing benefits to other firms and consumers, which is much harder. Patent citations and technological proximity are imperfect measures of knowledge spillovers. Innovators often select locations with productive peers and receive tax relief when their growth prospects are already strong, complicating causal inference. Bloom, Schankerman and Van Reenen develop measures to distinguish technology spillovers from product-market competition, but their estimates must be interpreted for their data and identification design, not transported mechanically across industries.

Comparisons of different patent regimes, R&D tax credits, grants, or research prizes should account for anticipation, spillovers to untreated firms, and changes in product prices and quality. A strong evaluation combines research inputs with innovation outputs and downstream adoption. There is no single policy lever that turns measured private profit into a universally known social return.

## Source-by-claim ledger

- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): economic incentives to create non-rival designs and research spillovers.
- [Aghion and Howitt (1992), *Creative Destruction*](https://www.nber.org/papers/w3223): obsolescence and countervailing welfare effects in sequential innovation.
- [Bloom, Schankerman and Van Reenen (2013), *Technology Spillovers and Product Market Rivalry*](https://doi.org/10.3982/ECTA9466): empirical distinction between beneficial spillovers and rival effects.
- [Nordhaus (2004), *Schumpeterian Profits*](https://www.nber.org/papers/w10433): a historical measurement approach to appropriated innovation benefits.

## Exercises with explained answers

**Exercise 1.** Suppose $P'(r)=14-2r$, $C'(r)=2+2r$, and $E'(r)=4$. Find private and social effort. **Solution:** private $14-2r=2+2r$ gives $r=3$; social $18-2r=2+2r$ gives $r=4$.

**Exercise 2.** Why is $E'=5$ not automatically proof that an R&D subsidy must be exactly 5? **Solution:** omitted tax distortions, displacement, uncertainty, intellectual property and preexisting market failures can change the optimal marginal instrument.

**Exercise 3.** When can patents reduce the rate of follow-on invention? **Solution:** when rights are sufficiently broad or costly to license that later inventors cannot profitably combine earlier ideas; the result depends on institutional details.

## Editorial provenance

This is an **unreviewed teaching manuscript**. The quadratic exercises are invented and not calibrated research; claims about optimal patent law or actual subsidy effects require independent scholarly and empirical review.
