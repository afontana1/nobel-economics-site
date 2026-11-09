---
slug: adverse-selection
title: "Adverse selection and hidden types"
status: scholarly-editorial-revision-unreviewed
related_prize_years: [2001, 1996, 2014, 2016]
revision: v5.4
---

# Adverse selection: prices, private types and the composition of trade

## Definition and scope

**Adverse selection** occurs when participants privately know characteristics relevant to a transaction and their decision to participate depends on those characteristics. Consequently, changing prices or contract terms changes *who* trades, which may change the expected value or cost of the trading pool. A buyer's willingness to pay and a seller's participation decision can therefore interact in a feedback loop. Market unraveling is one possible outcome, not the definition or a universal prediction.

This is a **hidden-type** problem: it differs from [moral hazard](moral-hazard.md), where an agent's hidden *action* changes after contracting. The problems may coexist. A high medical-claim rate among insured customers, for example, may reflect higher underlying risk at enrollment, increased use induced by insurance, or both. Neither observation alone establishes adverse selection. See [signaling](signaling.md), [screening](screening.md), [credit rationing](credit-rationing.md), and the [2001 Nobel research chapter](../chapters/2001.md).

## The lemons mechanism: equilibrium rather than one-off arithmetic

Consider a competitive market for indivisible used goods. Sellers know each unit's quality, while buyers observe only an offer and the population distribution. Half are high-quality and half low-quality. Buyers value high quality at 120 and low quality at 40; sellers require at least 100 and 20 respectively. With full information, both types could trade: surplus is 20 for either type. With uninformed buyers, a hypothetical price of 80 based on the original half-and-half mix is **not** a complete equilibrium. High-quality owners refuse because 80 is below 100. If buyers correctly foresee that only low quality is offered, they will pay at most 40. Low-quality owners can trade at, for example, 40, while the high-quality transactions with positive surplus disappear.

The distinction matters: the price 80 was an inconsistent *candidate*, not a market-clearing price. This teaching construction shows a failure of a proposed pooling price. With other valuations, seller distributions, disclosure institutions, or buyer beliefs, equilibrium may sustain more varieties or may have multiple outcomes. Akerlof's 1970 contribution provided a formal way to analyze quality-dependent participation, not a claim that every used-product market is doomed.

**Worked example 1 — continuous selection.** Let the hidden quality type be uniformly distributed, $\theta\sim U[0,1]$. A seller's reservation value is $c(\theta)=20+80\theta$; the buyer's value is $v(\theta)=40+80\theta$. Each match has full-information potential surplus $v-c=20$. At a common price $p\in[20,100]$, sellers with $\theta\le (p-20)/80$ participate. Define $t(p)=(p-20)/80$. Because the original distribution is uniform, the offered quality is uniform on $[0,t(p)]$ and its mean is $t(p)/2$. The expected buyer value of a randomly selected offered good is therefore

$$
V(p)=E[v(\theta)\mid c(\theta)\le p]
=40+80\frac{t(p)}2=40+40\frac{p-20}{80}
=30+\frac p2.
$$

For a simple zero-profit, competitive common-price candidate, impose the consistency condition $p=V(p)$: $p=30+p/2$, hence **$p=60$** and $t=.5$. Only half the goods are offered. Each offered trade still yields total surplus 20; the other half of mutually beneficial trades does not occur in this stylized price-taking outcome. The calculation assumes buyers cannot target individual sellers and quality is neither signaled nor verified. It is not a general theorem about all competitive trading institutions or off-equilibrium beliefs.

A more general expression makes the selection explicit. For hidden type $\theta$ with density $f(\theta)$, reservation cost $c(\theta)$ and buyer value $v(\theta)$, conditional average buyer value is

$$
E[v(\theta)\mid c(\theta)\le p]
=\frac{\int_{\{\theta:c(\theta)\le p\}}v(\theta)f(\theta)\,d\theta}
{\int_{\{\theta:c(\theta)\le p\}}f(\theta)\,d\theta},
$$

provided the denominator is positive. A market model must additionally specify competition, buyer demand, rationing, transaction costs, and what parties infer when an offer is made. Selection alone does not automatically supply a unique equilibrium.

## Insurance: risk pooling, contract choice and equilibrium existence

Suppose low-risk customers face probability $p_L=.10$ of a loss of 100 and high-risk customers face $p_H=.40$. The expected claims for full coverage are 10 and 40. Under a **fixed enrollment mix** of 50% each, the break-even pooled premium is $25$. If instead 80% of insured people were low risk and 20% high risk, expected claims would be $.8(10)+.2(40)=16$; the change comes from composition, not a change in either group's accident probability.

**Worked example 2 — why the original pool might not survive.** An insurer quotes 25 based on a presumed 50/50 mix. Assume, for illustration, low-risk applicants choose not to purchase at 25, while high-risk applicants buy. Conditional expected claims then rise to 40; the 25 premium creates a loss of 15 per remaining contract before expenses. The insurer cannot treat 25 as actuarially sustainable if the assumed participation decisions actually occur. But those decisions must be *modeled*: risk aversion, wealth, loss probability and the outside option determine willingness to pay. One cannot simply assume low-risk customers exit without explaining why.

In Rothschild–Stiglitz competitive insurance, insurers may offer **coverage-premium pairs**, not just one pooled price. A separating menu may give lower-risk people partial insurance at a lower premium and high-risk people greater coverage at a higher premium. Contracts must satisfy self-selection constraints for both types and expected-profit conditions for insurers. Importantly, depending on parameters and the equilibrium definition, a pure-strategy competitive equilibrium **may fail to exist**. A theoretical possibility is not evidence that all private insurance markets lack an equilibrium.

Risk preferences can complicate empirical interpretation. People who are more risk averse may both purchase more insurance and adopt more precautions. A zero or negative empirical correlation between coverage and claims does not, by itself, disprove private information. Distinguishing selection from behavior requires data on predetermined risk, contract choice, post-contract outcomes, and plausible behavioral responses.

## Information remedies and limits

A warranty, credible certification or third-party inspection can sometimes recover high-quality trades. In the two-type lemons example, suppose inspection perfectly reveals high quality at a cost of 5 **paid by the buyer**, and a high-quality good sells for 110. The seller gains $110-100=10$ relative to keeping the item; the buyer gains $120-110-5=5$. Total gain is 15 after verification cost, versus the full-information gain of 20 without that cost. If verification is inaccurate, or a seller can counterfeit the certificate, these numbers no longer apply. Another institution might instead use reputation or repeated purchasing, with its own setup and exclusion costs.

Interventions may also introduce distributional and behavioral trade-offs. Compulsory pooling can stabilize enrollment but creates cross-subsidies. Risk-adjusted transfers can reduce insurer incentives to avoid vulnerable applicants but depend on data quality and gaming resistance. Transparency rules may improve consumer information while exposing private medical information. A useful policy evaluation distinguishes efficiency from access, redistribution and privacy.

## Identification and falsification

To empirically assess adverse selection, ask: what do traders know before contracting? Is the characteristic measured *before* price or insurance can affect it? Do customers face genuinely different offers? Can contract demand be separated from supply-side screening? Is the distribution of claims conditional on coverage confounded by preferences, geography, regulation or provider behavior? A regression of claims on insurance coverage alone rarely answers all of these questions. Natural experiments in plan pricing or eligibility can be helpful but need an explicit exclusion or parallel-trends argument as appropriate.

A counterexample to simplistic reasoning is a market with costless, perfectly credible quality certification: buyers observe the relevant private quality before trading, so the original informational wedge disappears. Another is a market where each quality is worth less to buyers than to its seller; even perfect information cannot create gains from trade. Neither is evidence against Akerlof's mechanism; each changes its assumptions.

## Source-to-claim map

- [Akerlof (1970), *The Market for “Lemons”*](https://doi.org/10.2307/1879431): quality uncertainty, average-quality inference and possible reduction in market size; the numerical and continuous examples above are original teaching constructions, not calculations attributed to Akerlof.
- [Rothschild and Stiglitz (1976), *Equilibrium in Competitive Insurance Markets*](https://doi.org/10.2307/1885326): screening contracts and possible competitive nonexistence; the 10/40 claim-cost example is synthetic.
- [2001 Nobel chapter](../chapters/2001.md): context for the economics of markets with asymmetric information. This cross-link is an interpretive guide, not a substitute for the journal papers.

## Exercises with solutions

**Exercise 1.** In the continuous example, what share of goods is offered at $p=60$ and what is the expected buyer value? **Solution:** $t=(60-20)/80=.5$, mean type $.25$, so average value is $40+80(.25)=60$. Full-information surplus remains 20 per unit, including units left out of the pooled market.

**Exercise 2.** If the insurance pool has 70% low-risk and 30% high-risk types, what is the full-coverage break-even claims premium? **Solution:** $.7(10)+.3(40)=19$, before loadings, administrative costs or risk capital. This is conditional on that actual insured composition.

**Exercise 3.** In the two-type used-good example, what surplus remains if quality inspection for the high type costs 25? **Solution:** The original high-quality surplus is $120-100=20$, so inspecting solely to complete the trade would consume more than the gain and produce $20-25=-5$ total surplus. A quality signal is not worth purchasing at every cost.

## Editorial status

**Version 5.4 — substantive editorial revision, not expert-certified.** Source identities and relevant publisher abstracts were checked; numerical examples were independently recalculated. This entry does not reproduce the original equilibrium proofs or identify causal empirical effects. The wider scholarly review remains open.
