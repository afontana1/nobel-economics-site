---
slug: incomplete-contracts
title: "Incomplete contracts"
status: deep-revision-unreviewed
related_prize_years: [2009, 2016]
last_revised: 2026-11-08
---

# Incomplete contracts: investment, renegotiation and residual control

## 1. A contract cannot specify everything

A contract is **incomplete** when relevant future states, actions, qualities or contingencies are not fully specified and enforceable before investments are made. This may happen because unforeseen states cannot be described, performance is nonverifiable to a court, writing comprehensive terms is prohibitively costly, or parties expect renegotiation. Incomplete contracting is distinct from a contract that is simply badly written: even sophisticated parties may face genuine limits of enforceability.

The property-rights approach pioneered by Grossman and Hart (1986), then extended by Hart and Moore (1990), asks how **ownership and residual control rights** affect investment incentives when some ex-post decisions cannot be contracted on. Related: [hold-up problem](hold-up-problem.md), [contract theory](contract-theory.md), [principal–agent](principal-agent.md), [asset specificity](asset-specificity.md), and [2016 Hart–Holmström](../chapters/2016.md).

## 2. Timeline and first-best investment

In a minimal bilateral model, a supplier chooses noncontractible, relationship-specific investment $e\ge0$ before the buyer and seller bargain over its output. The investment creates gross joint value $V(e)$ and costs $c(e)$, with $V'>0$, $V''\le0$, $c'>0$, $c''>0$. If effort were contractible or parties could fully commit to efficient transfers, the **first best** maximizes

$$
W(e)=V(e)-c(e),\qquad V'(e^{FB})=c'(e^{FB}).
$$

Under incomplete contracting, the investment affects the size of the future surplus, but investment cost is sunk before bargaining. Suppose the investor expects to capture a fixed marginal share $\alpha\in[0,1]$ of resulting surplus, while outside options remain zero. Its private choice maximizes $\alpha V(e)-c(e)$, giving

$$
\alpha V'(e^{IC})=c'(e^{IC}).
$$

When $\alpha<1$ and standard concavity conditions hold, $e^{IC}$ is below $e^{FB}$. This is a **teaching hold-up model**, not a universal theorem for every property-rights setting: ownership may change outside options, bargaining shares, threats, human-capital incentives and several parties' investments simultaneously.

## 3. Worked example A: a supplier investing under renegotiation

Let $V(e)=8e$ and $c(e)=e^2/2$. The full-surplus optimum is $8-e=0$, so $e^{FB}=8$ and total surplus is $8(8)-8^2/2=32$. Suppose the supplier expects bargaining share $\alpha=.5$. It maximizes $4e-e^2/2$, invests $e^{IC}=4$, and generates total surplus $8(4)-4^2/2=24$. The lost surplus is 8.

If credible ownership or better bargaining leverage raises the supplier's share to $.8$ without other changes, it chooses $e=6.4$ and joint surplus becomes $8(6.4)-6.4^2/2=30.72$. The gain over the half-share case is 6.72. These values follow from the **stipulated bargaining shares**; no empirical claim is being made that legal ownership mechanically sets $\alpha$ to a given number.

Even if an agent receives most of the expected surplus, it may have other actions that damage future surplus, making the optimal contract multidimensional. A renegotiation bargain is also subject to liquidity constraints, holdout behavior, legal fees and the possibility that negotiations fail rather than dividing surplus efficiently.

## 4. Worked example B: control can hurt the other investor

Suppose two parties make noncontractible investments $e_A$ and $e_B$, which create gross value $8e_A+6e_B$ at costs $(e_A^2+e_B^2)/2$. First-best efforts are $e_A=8$ and $e_B=6$; joint first-best surplus is $32+18=50$.

Assume a bargaining arrangement awards fraction $\alpha$ of the *marginal* value to A and $1-\alpha$ to B. Their separate incentives yield

$$
e_A=8\alpha,\qquad e_B=6(1-\alpha).
$$

For $\alpha=.5$, choices $(4,3)$ generate gross value $32+18=50$, costs $8+4.5=12.5$, and **joint surplus 37.5**. For $\alpha=.8$, choices $(6.4,1.2)$ yield gross value $51.2+7.2=58.4$, costs $20.48+.72=21.2$, and **joint surplus 37.2**. Giving A more bargaining strength raises its investment but depresses B's; aggregate performance *falls slightly* in these chosen parameters. This counters the tempting statement that concentrating control always eliminates hold-up. When multiple investments are complementary, ownership choice becomes even less mechanical.

## 5. Property rights versus mere revenue shares

Ownership in the Grossman–Hart analysis refers to **residual rights of control over nonhuman assets**: the ability to decide uses not already specified by enforceable contracts. Buying an asset can improve the owner's bargaining position and investment incentives while worsening the nonowner's incentives. This is not identical to a mechanical share $\alpha$ of output; the examples above abstract from complex outside options so the incentive mechanism is visible.

Hart and Moore add detailed analysis of asset ownership, relationships among multiple parties and the ability to exclude others from assets. When human capital is crucial, a legal owner cannot literally own another person's knowledge or effort. Integration also has managerial costs, authority limits and organizational frictions that can reverse simple predictions. Property rights are one dimension of governance, alongside relational contracting, reputation, arbitration, procurement rules and monitoring.

## 6. Boundary cases: when the problem disappears or changes

If all important actions are **fully contractible and enforceable**, parties can often specify efficient investment and transfers up front, removing this particular hold-up distortion. If bargaining is competitive or external markets provide strong outside options, shares may approach the full marginal return for one party; if relationships repeat indefinitely, reputational sanctions can sustain investment even when spot contracts are incomplete. If investments are reversible or valuable to many potential partners, relationship specificity is weaker and hold-up pressures may fall.

Court verifiability must be distinguished from whether agents themselves observe effort. Both parties may know that software quality is low yet be unable to produce verifiable evidence to enforce a payment term. Conversely, some quality is objectively measurable but very expensive to write into a contract. The model's conclusions depend on the specific reason contracting fails.

### Formal counterexample: a property-rights change is not a Pareto improvement

The two-investor numerical case illustrates that a contractual or ownership change that increases one participant's marginal claim can reduce the other participant's effort. At $\alpha=.5$, the first-order conditions are $e_A=8(.5)=4$ and $e_B=6(.5)=3$; at $\alpha=.8$, they become $e_A=6.4$ and $e_B=1.2$. Their **individual investment costs** change nonlinearly, so it is not enough to compare gross output. The sum of surplus after both costs is $37.5$ in the first arrangement and $37.2$ in the second. This is why ownership analysis must specify *whose* investment is relationship-specific and how the outside options and bargaining positions of every party change.

This stylized result does not assert that the equal split is universally optimal. If party A's technology were far more important than B's, shifting bargaining weight toward A might improve total surplus; if investments were strongly complementary, unilateral underinvestment could undermine the value of both. A legal property-rights assignment may also determine what happens after bargaining breaks down, not merely divide value in a fixed ratio. The practical research question is which formal and informal rights shift actual **marginal investment returns**, not whether integrated organizations always have stronger control.

## 7. Evidence and policy questions

Empirical tests of property-rights theory must confront **selection**: firms that integrate may differ in technology, uncertainty, asset specificity and preexisting bargaining power. Observed higher investment after acquisition is not proof that residual control caused it. Research can exploit plausibly exogenous changes in ownership rules, contract enforceability or asset-specific investment opportunities, but identifying separate mechanisms remains hard. Policy evaluations should track prices, innovation, supplier entry, worker welfare and market power—not just measured within-firm efficiency.

An acquisition motivated by reducing hold-up may simultaneously foreclose competitors or create labor-market monopsony. Therefore an efficiency argument from the property-rights theory does not immunize mergers from competition-policy scrutiny. The normative question is whether the whole arrangement improves expected welfare given every affected party and feasible alternative governance mechanisms.

## 8. Exercises and solutions

**Exercise 1.** In example A, find efficient investment and surplus when $V(e)=10e$ and $c(e)=e^2/2$. **Solution:** $e^{FB}=10$, surplus $100-50=50$. Under $\alpha=.4$, privately chosen investment is 4 and total surplus is $40-8=32$.

**Exercise 2.** In example B, compute joint surplus under $\alpha=.5$ and $.8$. **Solution:** $.5\to(4,3)$ gives $37.5$; $.8\to(6.4,1.2)$ gives $37.2$. A's increased incentive does not compensate for B's reduced investment.

**Exercise 3.** Why is the share parameter not itself an ownership right? **Solution:** shares represent a reduced-form marginal incentive. Ownership is control over uses of assets when formal contracts are silent; its effect on bargaining shares and outside options requires a separate mechanism.

## 9. Attribution and what remains untested

- [Grossman and Hart (1986), *The Costs and Benefits of Ownership*](https://doi.org/10.1086/261404): residual control and trade-offs of integration; publisher abstract and Harvard institutional record checked.
- [Hart and Moore (1990), *Property Rights and the Nature of the Firm*](https://doi.org/10.1086/261729): extension to firm boundaries and control; publisher abstract and institutional record checked.
- [2016 Nobel scientific background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2016.pdf): research interpretation and context.

The investment exercises are constructed illustrations, **not** quantitative calibrations of the original papers. The normative conclusions depend on enforcement and legal institutions and require expert verification before policy use.
