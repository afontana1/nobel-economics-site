---
slug: deadweight-loss
title: "Deadweight loss: quantity distortions, welfare triangles and tax incidence"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 1998, 2010]
---

# Deadweight loss: quantity distortions, welfare triangles and tax incidence

**Definition.** **Deadweight loss** is the reduction in *total achievable surplus* caused by a distortion relative to a specified efficient benchmark, excluding mere transfers between agents. Taxes, subsidies, monopoly pricing, externalities and some regulations can change the quantities traded or produced and create welfare losses. The sign and size depend on what benchmark is appropriate: removing a pollution tax, for instance, can increase environmental harm even if measured market transactions rise. See [negative externalities](negative-externalities.md), [marginal tax rates](marginal-tax-rate.md), [public goods](public-goods-provision.md) and [1996](../chapters/1996.md).

## 1. Deriving a tax wedge in partial equilibrium

Suppose a competitive market has inverse demand $P_D(q)=100-q$ and inverse supply (marginal social production cost) $P_S(q)=20+q$, with no externalities. Equating demand and supply gives $100-q=20+q$, so $q^*=40$ and $p^*=60$. A per-unit tax $t=20$ establishes the wedge $P_D(q)-P_S(q)=20$ at the traded quantity. Therefore $100-q-(20+q)=20$, so $q_t=30$. Buyers pay $P_D(30)=70$ and sellers receive $P_S(30)=50$.

Market surplus before the tax is consumer surplus $\tfrac12(100-60)40=800$ plus producer surplus $\tfrac12(60-20)40=800$, totaling 1600. After the tax, consumer surplus is $\tfrac12(100-70)30=450$, producer surplus is $\tfrac12(50-20)30=450$, and government revenue is $20\times30=600$. Total market surplus including the revenue transfer is 1500. The **deadweight loss is 100**, matching the triangle $\tfrac12t(q^*-q_t)=\tfrac12(20)(10)$.

## 2. Why tax payments are not themselves deadweight loss

If a buyer pays $20$ tax on each of 30 purchased units, the government's 600 revenue is not intrinsically destroyed. It represents a transfer that could fund services or rebates. The efficiency loss in the frictionless partial-equilibrium calculation comes from the *ten mutually beneficial trades that no longer occur*. For traded quantities between 30 and 40, marginal willingness to pay exceeds marginal cost, but not by enough to cover the wedge. The area between the demand and supply schedules over those missing trades is the lost surplus:

$$
DWL=\int_{q_t}^{q^*}\left[P_D(q)-P_S(q)\right]dq
=\int_{30}^{40}(80-2q)dq=100.
$$

The same area can be calculated using a triangle only because the schedules are linear. With curved demand, variable elasticities, multiple tax bases or general equilibrium, the familiar triangle is an approximation rather than a universal exact expression. Administrative costs and tax avoidance can create further resource losses, while government spending may produce benefits that are separately assessed.

## 3. Incidence and elasticities

Who bears the 20-unit tax is determined by supply and demand responsiveness, not simply by the law assigning remittance to buyers or sellers. In the symmetric-linear example, the buyer's price rises by 10 and the seller's net price falls by 10 relative to the untaxed price. If supply were much less elastic than demand, sellers would tend to absorb more of the tax through lower net prices, under standard competitive assumptions. Economic incidence can also be shifted through wages, rents and other markets in a larger model.

The local Harberger-triangle expression $DWL\approx\tfrac12t^2\,|dq/dt|$ highlights why, for small wedges and locally smooth schedules, the welfare loss often rises approximately with the square of the tax. But the expression depends on the tax shifting the quantity along a fixed demand-and-supply environment. It cannot be used naively for a large reform with changes in product quality, firm entry, or government benefits. Nor does a higher measured tax rate always imply larger net social costs when the tax corrects an externality.

## 4. Monopoly and other distortions

A profit-maximizing monopolist can restrict quantity below the competitive benchmark by setting marginal revenue equal to marginal cost, generating a wedge between willingness to pay and production cost. Consider inverse demand $P(q)=100-q$ and constant marginal cost 20. Competitive quantity is 80; monopolist revenue is $(100-q)q$, so marginal revenue is $100-2q$, and the monopoly quantity is 40 at price 60. The lost quantity range 40 to 80 produces deadweight loss $\int_{40}^{80}(80-q)dq=800$. The price markup paid on units actually sold is mainly a transfer from consumers to the firm, while the missing gains from trade are a social loss under the specified benchmark.

Rent-seeking expenditures, inefficient entry, and dynamic innovation incentives may alter this simple accounting. Monopoly profits can finance investments; some industries have high fixed costs and marginal-cost pricing would not recover their total costs. It is therefore incorrect to infer that forcing all prices to marginal cost is feasible or optimal in every market. A carefully specified welfare model distinguishes static allocation from dynamic and financing effects.

## 5. When a tax can improve welfare

If consumption or production causes an external harm $h(q)$, private supply does not equal marginal *social* cost. For example, if private marginal cost is $20+q$ but emissions add marginal harm 10 per unit, social cost becomes $30+q$. Equating $100-q$ with $30+q$ gives efficient output $q^{social}=35$, below the unregulated competitive output 40. A tax of 10 can align the private decision with social cost in this stylized environment.

From the perspective of the unregulated private market, that tax reduces quantity and creates the usual triangle relative to $q=40$. But it also avoids external damage on the reduced units. Net social welfare **rises** in the properly specified welfare calculation because the benchmark changed to include pollution. Tax revenue remains a transfer; avoided environmental harm is a real benefit. This is why a slogan such as “all taxes create deadweight loss” is false without specifying what distortions and externalities were present initially.

## 6. Optimal taxation and the marginal cost of public funds

Raising public revenue can require distortionary taxes when lump-sum instruments are unavailable. Public-finance analysis sometimes summarizes the additional efficiency cost of marginal revenue using a marginal cost of public funds. Such measures depend on which taxes change, behavioral responses, transfers and existing wedges. A project costing 100 in accounting dollars need not have welfare cost exactly 100 if financing alters labor supply or capital allocation. Conversely, a tax reform that reduces evasion can expand the effective base without equivalent loss of real production.

The fiscal counterfactual matters: should a project be financed by an income-tax increase, a consumption levy, borrowing that requires future taxation, or lower expenditure elsewhere? Evaluating only the project's benefits and not financing assumptions is incomplete. Distribution matters too; a tax can impose a social-welfare loss even if its aggregate deadweight loss is small, because it falls on households with high social marginal welfare weights. These questions connect this entry to [optimal income taxation](optimal-income-taxation.md) and [social welfare functions](social-welfare-function.md).

## 7. Empirical identification and caution

Real demand and supply curves are estimated, not observed directly. A price change could reflect a tax, input-cost shift, demand shift, market power, or anticipation of future policy. Researchers may use tax reforms, regional differences and structural models to distinguish the mechanisms. Static triangle calculations can miss product substitution, informal-market activity, quality degradation, household production and tax compliance costs. Comparisons across jurisdictions must control for differences in baseline external harms and legal enforcement.

Welfare measurement also requires correct units and whether government revenue is valued at face value. If the tax finances an especially valuable public good, the benefits belong in the full social evaluation, not in the triangle calculation alone. A claim of “X dollars wasted by a tax” should state the estimated compensated demand response, substitution possibilities, financing baseline, externalities and uncertainty. The partial-equilibrium model is a diagnostic tool, not a complete fiscal forecast.

## 8. Exercises and solutions

**A. Taxed equilibrium.** With $P_D=100-q$, $P_S=20+q$ and $t=20$, find prices and quantity. **Solution:** $q=30$, buyer price 70, seller net price 50.

**B. Total surplus.** What happens to the initial 1600 surplus? **Solution:** consumer surplus 450, producer surplus 450, revenue 600, total 1500; welfare loss 100.

**C. Corrective tax.** If external marginal damage is a constant 10 in this market, what is efficient quantity? **Solution:** solve $100-q=30+q$, yielding 35. A 10-unit corrective tax supports that output under the static assumptions.

## 9. Research lineage and status

The external-cost distinction traces to [Pigou (1920)](https://oll.libertyfund.org/titles/pigou-the-economics-of-welfare), while [Mirrlees (1971)](https://doi.org/10.2307/2296779) provides a deeper framework for distortionary taxation and redistribution. [Diamond and Saez (2011)](https://doi.org/10.1257/jep.25.4.165) discuss moving from tax theory to policy advice. The demand, supply and monopoly numbers are synthetic instructional cases, not estimates of any industry's demand elasticities. Their arithmetic is release-tested; the conclusions about actual welfare require empirically supported counterfactual demand, supply and environmental costs.
