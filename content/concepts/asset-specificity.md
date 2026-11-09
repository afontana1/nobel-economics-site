---
slug: asset-specificity
title: "Asset specificity, redeployability and governance"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2009]
---

# Asset specificity, redeployability and governance

## 1. Definition and why specificity matters

An asset is **relationship specific** when its value in one designated transaction substantially exceeds its value in its best alternative use. Specificity may arise because equipment fits only one factory, a pipeline links two sites, a worker learns firm-specific procedures, or a seller builds capacity near a single buyer. The central issue is *redeployability*: once the investor commits, the alternative value may be too low to discipline bargaining. This creates a **bilateral-dependence** problem even if there was vigorous competition *before* investment.

Oliver Williamson's transaction-cost economics emphasizes the alignment of governance with transaction attributes, including specificity, uncertainty and frequency. Klein, Crawford and Alchian (1978) analyze appropriable rents and contracting; Grossman and Hart (1986) focus on residual control rights when contracts are incomplete. These approaches overlap but are not interchangeable theorems. Ownership, long-term contracts, reputation, hostages and relational commitments may be alternatives, depending on enforcement and adaptation costs.

## 2. Measuring specificity and quasi-rents

For an installed asset with value $V_R$ in the focal relationship and $V_A$ in the best feasible alternative, define its relationship-specific quasi-rent as

$$
Q=V_R-V_A.
$$

When $V_R=120$ and $V_A=70$, $Q=50$. This is the incremental continuation value at risk if the focal trade breaks down. It is **not** automatically economic profit: the original investment may have cost more than 50, and both $V_R$ and $V_A$ can depend on future conditions. The appropriate units are present values measured at the *same date and with the same feasible asset configuration*.

More generally the supplier's outside option can include sale, repurposing, and redeployment costs. A high accounting price of a machine is not a direct measure of specificity. If alternatives grow—through modular components, interoperability or local competition—$V_A$ can rise and $Q$ can fall even when the machine's physical characteristics remain unchanged.

## 3. A hold-up model with endogenous investment

Suppose a supplier first selects noncontractible relationship-specific effort $e\geq0$ and pays cost $e^2/2$. The resulting gross value in the buyer relationship is $S(e)=40+10e$; the supplier's best alternative is $O(e)=10+2e$. If bargaining takes place *after* investment, and the supplier receives its outside option plus share $\beta$ of the incremental surplus, its expected private payoff is

$$
\Pi_S(e)=O(e)+\beta[S(e)-O(e)]-\tfrac12e^2.
$$

Differentiating yields

$$
\Pi_S'(e)=2+8\beta-e,
\qquad e^{\mathrm{private}}=2+8\beta.
$$

A planner who can fully capture the benefit of the relationship would choose $e$ to maximize $S(e)-e^2/2$, giving $e^{\mathrm{efficient}}=10$. With equal incremental-surplus bargaining shares, $\beta=.5$, the supplier chooses $e=6$, not 10. Then $S(6)=100$, $O(6)=22$, and $Q(6)=78$. Net joint relationship value is $100-18=82$; at the benchmark investment $e=10$, net value is $140-50=90$. The toy underinvestment loss is $90-82=8$.

The model's investment interpretation requires careful accounting: $S$ and $O$ are stylized continuation values and the outside option is available to the investing supplier. The efficient choice uses the relationship value because the planned trade is assumed to occur. If bargaining failures sometimes end the relationship, optimal investment can differ. This algebra illustrates **hold-up**, not the complete Grossman–Hart framework.

## 4. Why integration is neither necessary nor sufficient

Vertical integration can give one party additional control over how assets are used if bargaining breaks down. But changing control rights can improve one person's incentive to invest while reducing the other's. If the buyer is the principal innovator, buyer ownership may help; if a specialist supplier's noncontractible effort is crucial, that same transfer may hurt productivity. Integration also creates administration costs and may weaken high-powered market incentives.

Consider a simple governance budget in annual units: market contracting has expected drafting/monitoring cost 8, renegotiation cost 14 and misalignment loss 9, totaling 31; a hybrid relationship contract has corresponding costs 13, 9 and 4, totaling 26; integrated operation costs 19, 5 and 3, totaling 27. **Hybrid governance is cheapest in this invented comparison**, even though specificity is high. The numbers are designed to show that asset specificity alone never logically determines ownership.

## 5. Dimensions of specificity and real contracts

Physical specificity includes customized machinery or molds. **Site specificity** arises when facilities are co-located, avoiding transport costs but limiting redeployment. **Human specificity** occurs when skills are valuable chiefly in a continuing team. **Dedicated capacity** exists when a supplier invests for a particular customer's promised demand. Temporal specificity occurs when delays destroy much of a perishable service's value. These dimensions differ in observability and measurement. A contract may address one with guaranteed minimum quantities, another with quality standards, and another through shared ownership.

Safeguards can include take-or-pay clauses, staged payments, warranty terms, noncompete or exclusivity rules where lawful, joint investment, performance bonds and arbitration. Whether such safeguards are efficient depends on enforcement, market competition and their impact on entry. Specificity also may be mutual: a large purchaser can depend on a unique supplier as much as the supplier depends on the purchaser.

## 6. Evidence and methodological cautions

An empirical study needs a credible measure of redeployability and variation in governance that is not just a response to unobserved transaction complexity. For instance, compare otherwise similar parts with different interface standards while controlling for product sophistication and buyer bargaining power. Correlation between integration and specificity is predicted by transaction-cost hypotheses but is not automatically causal evidence that integration improves efficiency.

Adaptation and renegotiation are often unrecorded; firms with strong teams may choose governance that both anticipates specificity and improves production. Policy applications should also distinguish efficiency from antitrust harms: vertical integration might improve investment incentives but foreclose rivals. A regulatory evaluation requires both perspectives.

## 6a. Bargaining power versus technological specificity

It is essential to separate the **physical relationship surplus** from the parties' **bargaining shares**. In Section 3, the technology fixes $S(e)-O(e)=30+8e$, whereas $\beta$ governs how the supplier expects that surplus to be divided. Giving the supplier a larger bargaining share raises its investment incentive in this example without automatically making the asset more or less specific. Conversely, a technological standard that raises $O(e)$ can reduce specificity even if the buyer retains strong bargaining power for other reasons. These two comparative statics should not be conflated.

Suppose an investment yields relationship value 90 and outside value 80, with a fixed supplier bargaining fraction $.5$. Its quasi-rent is 10 and its negotiated receipt is 85. An alternative design yields relationship value 100 but outside value 20, with the same bargaining fraction: the quasi-rent is 80 and the supplier's receipt is 60. A higher relationship value can therefore coexist with a **lower private incentive to choose that design**, since the outside option has deteriorated. The discrepancy motivates safeguards or redesign without proving that ownership transfer is universally desirable.

## 7. Exercises and complete solutions

**Problem A: quasi-rent.** An asset has buyer-specific continuation value 95 and resale value 35. What is the quasi-rent? **Solution:** $Q=95-35=60$; this is not necessarily its accounting profit.

**Problem B: bargaining share.** In the investment model, if $\beta=.75$, what effort is chosen? **Solution:** $e=2+8(.75)=8$. The efficient benchmark is 10, so investment still falls short by 2.

**Problem C: improving the outside option.** Replace $O(e)=10+2e$ with $10+6e$ while keeping $S(e)=40+10e$ and $\beta=.5$. Find private effort. **Solution:** marginal private return is $6+.5(10-6)=8$, so $e=8$, closer to efficient $10$. Increasing redeployability can mitigate hold-up.

**Problem D: governance comparison.** Which mode minimizes the made-up cost totals 31, 26 and 27? **Solution:** the hybrid contract, at 26. The result is a budget illustration, not an empirical industry recommendation.

## 8. Sources, limits and cross-references

- [Klein, Crawford and Alchian (1978), *Vertical Integration, Appropriable Rents, and the Competitive Contracting Process*](https://doi.org/10.1086/466922): original *Journal of Law and Economics* publication record checked.
- [Williamson (1979), *Transaction-Cost Economics: The Governance of Contractual Relations*](https://doi.org/10.1086/466942): original publication metadata checked.
- [Grossman and Hart (1986), *The Costs and Benefits of Ownership*](https://doi.org/10.1086/261404): property-rights approach and publisher abstract checked.

Read [quasi-rents](quasi-rents.md), [hold-up problem](hold-up-problem.md), [transaction costs](transaction-costs.md), [residual control rights](residual-control-rights.md), [vertical integration](vertical-integration.md), and the [2009 Nobel chapter](../chapters/2009.md). Numerical functions and governance accounts are invented; no plant-level data have been replicated. Specialist review of attribution, choice timing and empirical claims is outstanding. **Status: substantial teaching revision, unreviewed.**
