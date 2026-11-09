---
slug: market-power
title: "Market power: markups, entry, conduct and welfare"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2014, 2020, 2025]
---

# Market power: markups, entry, conduct and welfare

## Definition and the identification problem

Market power is the ability to profitably influence price or nonprice trading conditions relative to a credible competitive alternative. Its textbook manifestation is a price above marginal cost, but the broader concept includes output restriction, quality degradation, contractual restrictions, reduced privacy, bargaining leverage and control over access. **Concentration, profit, a zero customer-facing price, and the existence of a patent are not individually sufficient measurements of market power.** A firm may be large because it is efficient; a small supplier may possess bottleneck power in a narrowly defined market.

Lerner's 1934 contribution introduced a price–cost gap as an operational indicator; later industrial organization developed models of strategic interaction and methods for identifying demand, marginal costs and entry. Bresnahan and Reiss (1991) show how variation in market size and entry can inform competitive-conduct questions; Corts (1999) warns that a commonly estimated conduct parameter need not identify actual power under alternative dynamic games. These are different claims: an accounting markup is not a complete causal estimate of conduct or harm.

## A transparent one-product benchmark

Let a firm face inverse demand $P(Q)=a-bQ$, with $a>c\geq0$, $b>0$, and constant marginal cost $c$. It chooses $Q\geq0$ to maximize operating profit $\pi(Q)=(P(Q)-c)Q$, ignoring fixed costs for this decision. Expanding and differentiating gives

$$
\pi(Q)=(a-c)Q-bQ^2,\quad \pi'(Q)=a-c-2bQ.
$$

Since $\pi''(Q)=-2b<0$, the unique unconstrained maximum is

$$
Q_M=\frac{a-c}{2b},\quad P_M=\frac{a+c}{2},\quad \frac{P_M-c}{P_M}=\frac{a-c}{a+c}.
$$

With a price-taking supply benchmark $P=c$ and no other distortions, efficient quantity is $Q_E=(a-c)/b$, twice the monopoly quantity. Lost total surplus is the triangle between willingness to pay and marginal resource cost over $[Q_M,Q_E]$:

$$
DWL=\int_{Q_M}^{Q_E}(a-bq-c)\,dq=\frac{(a-c)^2}{8b}.
$$

The markup formula for a differentiable demand curve can instead be written $L=(P-MC)/P=-1/\varepsilon$, where $\varepsilon=(dQ/dP)(P/Q)<-1$ is the firm's residual demand elasticity at an interior optimum. It is not valid with binding price caps, kinked demand, multi-product ownership without adjustment, or inaccurately measured marginal cost. A negative or anomalous accounting margin should prompt inspection rather than automatic claims of zero power.

## Solved example 1: a monopoly and the efficiency benchmark

All quantities and monetary units here are hypothetical. Suppose $P=100-Q$ and $MC=20$. The first-order condition is $80-2Q=0$, so $Q_M=40$ and $P_M=60$. Operating profit is $(60-20)40=1,600$ before fixed costs. Competitive output would be $80$ at price $20$. The welfare triangle is $\tfrac12(60-20)(80-40)=800$. The Lerner index is $40/60=2/3$. The index describes a particular equilibrium's margin; it does not say whether a particular observed firm broke competition law, nor does it capture an innovation or quality effect.

## Solved example 2: strategic quantity competition

Suppose two identical firms simultaneously choose quantities, the same $P=100-(q_1+q_2)$ holds and each has $MC=20$. Firm $i$'s first-order condition is $80-2q_i-q_j=0$. Setting $q_1=q_2=q$ produces $q=80/3$, total quantity $160/3$, and $P=140/3\approx46.67$. Each earns $(80/3)^2\approx711.11$ in operating profit. The price–cost margin is $(80/3)/(140/3)=4/7$. Price is below the single monopoly benchmark despite positive markups. If one observed a margin but ignored the number of competing products, demand curvature and timing, inferred conduct could be badly misclassified.

## Counterexample: low prices and profitable exclusion

A digital intermediary may collect no subscription payment from users but charge advertisers or merchants, use information to improve targeting, or limit interoperability. A zero price on one side cannot be inserted into a Lerner ratio as proof that the whole platform lacks power. Conversely, below-cost customer acquisition may be rational for a new firm with subsequent repeat business and need not imply predation. Relevant counterfactuals examine feasible switching, access to customers, quality, market entry and cross-side payments. See [two-sided markets](two-sided-markets.md) and [platform price structure](platform-price-structure.md).

## Empirical research design and measurement

A credible empirical claim requires defining the relevant product and geography, distinguishing marginal from average costs, estimating how buyers substitute following a price or quality change, and stating assumptions about endogenous pricing. Firms adjust prices when demand changes; a simple correlation of price and units sold does not identify the demand slope. Researchers may exploit cost shifters excluded from demand, quasi-experimental entry, geographic market boundaries or experiments, but each design needs explicit exclusion and stability assumptions. Fixed costs, common ownership, product bundles and capacity constraints require richer models.

An entry event can coincide with rising income, new product quality or strategic responses by incumbents. The before–after price difference therefore mixes causes unless suitable comparison markets or variation are available. Accounting profitability may also reflect sunk investment, risk or intellectual-property rents; it cannot directly substitute for estimated variable-cost margins. Corts's critique is especially important for methods that infer static conduct from changes in equilibrium quantities when firms may repeatedly interact.

## Regulation, distribution and dynamic incentives

Competition policy asks whether conduct changes outcomes relative to a plausible lawful and technologically feasible world, not whether a positive markup exists. Lower margins can increase short-run consumer surplus but may affect contributions to fixed costs or risky discovery; higher margins can also reflect poor contestability rather than productive investment. Distribution matters: large corporate customers may bargain down fees while smaller buyers face worse terms, and workers may face localized buying power. Tirole's [2014 chapter](../chapters/2014.md) explains how information and strategic responses complicate oversight; [competition and innovation](competition-and-innovation.md) examines dynamic effects. The [2020 chapter](../chapters/2020.md) adds auction settings where strategic bidding and rules alter market outcomes.

## Sources linked to claims

- [Lerner (1934), *The Concept of Monopoly and the Measurement of Monopoly Power*](https://doi.org/10.2307/2967480): original historical attribution for price–cost measurement; the demand derivation here is a new teaching construction.
- [Bresnahan and Reiss (1991), *Entry and Competition in Concentrated Markets*](https://doi.org/10.1086/261786): empirical entry framework; not a general proof that a particular firm has power.
- [Corts (1999), *Conduct Parameters and the Measurement of Market Power*](https://doi.org/10.1016/S0304-4076(98)00028-1): limitations of interpreting conduct parameters.

## Assessment with complete solutions

**Exercise 1.** Replace $MC=20$ by $MC=40$ in the first example. **Solution:** $Q_M=30$, $P_M=70$, $Q_E=60$ and $DWL=\tfrac12(70-40)(60-30)=450$.

**Exercise 2.** What happens if there are three identical simultaneous Cournot firms with $a-c=80$ and $b=1$? **Solution:** each chooses $q=80/(3+1)=20$; aggregate $Q=60$, $P=40$, and the industry price–cost index is $20/40=1/2$.

**Exercise 3.** Does a 70% market share establish a Lerner index of 0.7? **Solution:** no. Share is a sales fraction; the Lerner index requires price and economically relevant marginal cost, and potentially adjusts for multi-product ownership. Market definition and available substitutes also require examination.

## Editorial boundary

The examples are original synthetic exercises with constant costs and no entry responses; their arithmetic is independently testable but their parameters are not estimates. This manuscript is **not peer-reviewed** and does not reproduce any author's empirical results. Before publication, a specialist should check original proofs, demand identification, nonprice measures, and legal definitions by jurisdiction.
