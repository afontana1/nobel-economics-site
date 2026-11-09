---
slug: hold-up-problem
title: "Hold-up problem"
status: deep-revision-unreviewed
related_prize_years: [2009, 2016]
last_revised: 2026-11-08
---

# The hold-up problem: sunk investments and ex-post bargaining power

## 1. Definition, sequence and intuition

The **hold-up problem** occurs when one party makes a nonrecoverable investment that raises the joint value of an ongoing relationship, but subsequent bargaining allows another party to appropriate part of that return. Anticipating this, the investor chooses less investment than would maximize joint surplus. The key ingredients are **specificity**, **sunk cost**, **incomplete commitment**, and **ex-post bargaining**. A tough negotiation by itself is not hold-up; neither is every low-investment outcome. To establish the distortion, compare the actual private marginal return with the social marginal return.

Examples include supplier-specific tooling, nonportable employee skills, software integrations, specialized infrastructure and local amenities built for a single buyer. Links: [asset specificity](asset-specificity.md), [incomplete contracts](incomplete-contracts.md), [contract theory](contract-theory.md), [credible commitment](credible-commitment.md), [2009 Ostrom–Williamson](../chapters/2009.md), and [2016 Hart–Holmström](../chapters/2016.md).

## 2. Dynamic model: first-best versus bargaining outcome

Let investment $e\ge0$ cost $c(e)$ at date 0. At date 1 it creates joint gross value $V(e)$ only if the parties cooperate; the outside option in the simplest example is zero. A binding date-0 contract specifying investment and associated transfers would select

$$
e^{FB}\in\arg\max_e\{V(e)-c(e)\}.
$$

If effort is neither enforceable nor verifiable and ex-post bargaining assigns the investor fixed share $\alpha$ of realized value, the investor instead solves

$$
e^{H}\in\arg\max_e\{\alpha V(e)-c(e)\}.
$$

With differentiability, concavity of $V$, convex cost and interior solutions, the first-order conditions are $V'(e^{FB})=c'(e^{FB})$ and $\alpha V'(e^H)=c'(e^H)$. If $0<\alpha<1$ and marginal value is positive, $e^H<e^{FB}$. The investor does not internalize the entire incremental joint surplus because renegotiation divides the payoff from the already sunk investment.

The share $\alpha$ is a reduced-form bargaining parameter; a fully specified bargaining game would derive it from outside options, bargaining protocol, threat points and legal rules. Real parties may also bargain over quantity, service quality, timing and postinvestment verification costs.

## 3. Worked example A: a specialized production line

Assume an investment yields gross value $V(e)=12e$ for a particular buyer and costs $c(e)=e^2/2$. With full ex-ante commitment, maximize $12e-e^2/2$, giving $e^{FB}=12$ and surplus $144-72=72$. If the supplier expects to receive half the revenue after the investment becomes sunk, its private objective is $6e-e^2/2$, so $e^H=6$. Joint surplus then is $12(6)-6^2/2=72-18=54$. The **hold-up loss** is 18.

Suppose a better enforceable long-term pricing arrangement raises the supplier's marginal share to $.75$ without changing other incentives. Then $e=9$ and joint surplus is $108-40.5=67.5$. The gain relative to half-share bargaining is 13.5, but first best is still missed by 4.5. It would be incorrect to present the resulting transfers as an efficiency loss in themselves; efficiency loss comes from the **changed investment decision**.

## 4. Worked example B: outside options make investments less specific

Let the joint value remain $12e$, but suppose the supplier can obtain salvage or alternative-buyer value $6e$ after a breakup, and a bargaining arrangement allows the supplier to capture this outside option plus half of the **incremental bilateral surplus**. The supplier's expected gross share is

$$
6e+\tfrac12(12e-6e)=9e.
$$

It therefore chooses $e=9$ at cost $e^2/2$, rather than $e=6$ under the zero-outside-option half-share formulation. Joint surplus is 67.5. The stronger fallback option weakens hold-up in this *particular* specified bargaining arrangement. This example emphasizes the distinction between relationship-specific investment and investment that can be redeployed to many buyers. In reality, salvage value may be costly to realize and may also influence buyers' outside options, so the bargaining formula must be justified, not assumed.

## 5. Renegotiation, property rights and governance

Why not negotiate the correct investment level before making it? Because the action or its quality may not be verifiable, future states may be too costly to specify, or a promised transfer may be unenforceable. An asset owner may possess residual control rights that improve its threat point and hence its investment return. But transferring ownership to the supplier might reduce the buyer's investment incentives or affect control of shared resources. As [incomplete contracts](incomplete-contracts.md) explains, the Grossman–Hart property-rights approach is about comparative ownership arrangements, not a universal recommendation to vertically integrate every specialized supplier.

Relational contracting can replace some formal enforcement with a promise maintained through future business. But its credibility depends on the discount factor, monitoring and available punishments. If the buyer intends a one-time transaction, or the environment changes unexpectedly, relational promises may collapse. Courts, arbitration, reputation, standardization and asset redeployability are potential institutional responses; each has costs.

## 6. Distinguish hold-up from related frictions

**Moral hazard** often involves hidden effort that affects a verifiable outcome but is rewarded through noisy pay. **Adverse selection** involves private information about type or quality before agreement. **Hold-up** focuses on the timing of sunk investment and subsequent renegotiation over jointly created surplus; the parties may perfectly observe the investment after the fact yet remain unable to enforce the date-0 agreement. Asset specificity increases exposure, but merely observing long-term bilateral relationships is insufficient to prove hold-up.

Investment may also be *too high* in models with strategic bargaining, rent seeking or preemption. The familiar underinvestment result is conditional on the stated gross-surplus sharing and cost assumptions. If the invested asset creates negative externalities for others, joint bilateral surplus itself may overstate social welfare. When outside options are endogenous, reallocating bargaining power changes multiple margins simultaneously.

### Relationship-specific versus transferable investment

Specificity is a spectrum. A custom software interface useful only to one buyer may have no resale market; a widely used accounting skill may transfer to many firms. What matters for hold-up is the difference between value **inside** the relationship and the investor's ex-post outside option, not whether the expenditure is called “capital.” In the second worked example, an outside option $6e$ reduces the portion of incremental value that the counterparty can appropriate, and investment rises from 6 to 9. However, this assumes the supplier's fallback is genuinely available, enforceable, and unaffected by the negotiation outcome. If moving to another buyer takes years or destroys knowledge, the apparent fallback may be weak.

A useful design thought experiment compares three contractual instruments. A **milestone payment** reimburses some investment earlier but may increase the buyer's exposure to poor quality. A **termination fee** raises the supplier's breakup payoff but can make inefficient continuation attractive. A **license or portability right** improves reuse value but may compromise proprietary information. Each changes different incentives. A good contract chooses among them after modeling entry, verification, quality and legal enforcement rather than seeking only to maximize the supplier's initial bargaining share.

## 7. Evidence and practical contracting

A convincing empirical test would document which investments are sunk and specific, whether ex-post bargaining terms change, and how investment responds to credible changes in enforceability, ownership, outside options or relationship duration. Firm-level acquisition data alone confound governance with selection, technology and market concentration. Researchers might use changes in procurement rules, contract enforcement or supplier exclusivity with careful counterfactual checks, or study within-firm changes in relationship-specific capital.

A practical contract review asks: Which tasks are verifiable? What is enforceable before the sunk expenditure? Who can walk away, and with what salvage value? Are milestones auditable? Does renegotiation protect legitimate flexibility or simply reallocate gains? The best governance design may combine partial prepayment, staged investment, quality certification, termination rights, access to alternative customers, and a credible dispute mechanism.

## 8. Exercises with full solutions

**Exercise 1.** If $V(e)=20e$ and $c(e)=2e^2$, compute first-best and half-share investment. **Solution:** first-best $20-4e=0\to e=5$; with share $.5$, $10-4e=0\to e=2.5$. Joint surpluses are $20(5)-2(25)=50$ and $20(2.5)-2(6.25)=37.5$.

**Exercise 2.** In example A, if the share increases from $.5$ to $.75$, what is the change in gross value and cost? **Solution:** gross value increases from 72 to 108 (change +36); investment cost from 18 to 40.5 (change +22.5); net joint surplus increases 13.5.

**Exercise 3.** Does a party receiving a small bargaining share necessarily prove hold-up? **Solution:** no. The investment must be relationship-specific and the ex-post share must causally distort the ex-ante decision relative to an appropriate feasible benchmark.

## 9. Sources and limitations

- [Grossman and Hart (1986)](https://doi.org/10.1086/261404): ownership as residual control in incomplete contracting.
- [Hart and Moore (1990)](https://doi.org/10.1086/261729): property rights and firm boundaries, including employee incentives.
- [2016 Nobel research background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2016.pdf): contract-theory historical synthesis.

The numerical examples are deliberately simple to isolate marginal incentives, not replications of empirical supplier relationships or exact structural equations of the cited papers. The distinction between verifiability, commitment and renegotiation needs case-specific treatment and independent expert review.
