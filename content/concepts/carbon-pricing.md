---
slug: carbon-pricing
title: "Carbon pricing: taxes, trading systems and implementation"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Carbon pricing: taxes, trading systems and implementation

**Definition.** Carbon pricing makes the marginal release of greenhouse gases carry an explicit financial opportunity cost, using an emissions tax or tradable emissions allowances. It is a potential instrument for correcting a climate externality, not an assurance that a particular tax rate or cap is socially optimal. Carbon prices are normally quoted in currency per **metric ton of CO2-equivalent** or per metric ton of CO2; mixing these units with tons of elemental carbon creates a factor-of-44/12 error. See the [social cost of carbon](social-cost-of-carbon.md), [marginal abatement costs](marginal-abatement-cost-equalization.md), and [2018 research chapter](../chapters/2018.md).

## 1. The private optimization problem

Let emissions before abatement be $e_0$, let $a\in[0,e_0]$ be abatement and $C(a)$ its real cost. If a price $\tau$ is charged on residual emissions, the facility minimizes $C(a)+\tau(e_0-a)$. At an interior solution, its first-order condition is

$$
C'(a)=\tau,\qquad e=e_0-a.
$$

This condition says the next ton is reduced until its marginal cost matches the tax. It does **not** say the facility's total tax bill is its social abatement cost; tax payments are largely transfers within the jurisdiction. If an allowance market is competitive, the market price $p$ replaces $\tau$ in the same decision, provided allowances are required for emissions and verified reductions reduce the number needed.

In a synthetic facility example $C(a)=a^2$, $e_0=20$, and a tax of $12$ per ton gives $C'(a)=2a=12$, so $a=6$, emissions 14, real abatement cost 36, and tax liability $12\times14=168$. Ignoring any other distortions, government receives 168, while society uses 36 in real abatement resources. Raising the price to 16 induces $a=8$ and reduces emissions to 12; tax receipts need not increase proportionately because the tax base changes.

## 2. Taxes versus tradable caps

A simple emissions tax offers price certainty and uncertain quantity; a fixed cap gives quantity certainty and an uncertain allowance price. If a cap distributes permits for free, a holder still incurs an opportunity cost by emitting rather than selling an allowance. A freely allocated permit may therefore preserve the marginal incentive under competitive trading, even though it transfers scarcity rents to its recipients. Auctions make permit revenue public; both designs can be adjusted with rebates, border measures, banking and price stability provisions.

To see the allocation mechanism, consider two firms with $C_1=a_1^2$ and $C_2=2a_2^2$ and a cap requiring 12 tons total abatement. A competitive allowance price of 16 supports $a_1=8,a_2=4$, with total real cost 96. This is the same result as a uniform tax of 16 in the deterministic static model. Uncertain costs break the equivalence of price and quantity commitment; no rule establishes that one instrument universally dominates. The key [prices-versus-quantities](https://doi.org/10.2307/2296698) argument depends on slopes, shock structures and adjustment margins.

## 3. Intertemporal efficiency and the damage benchmark

The efficient *current* carbon price need not equal today's observed climate damages, since an additional ton persists and changes future concentrations. In a well-specified optimal policy problem, the marginal external harm of a ton emitted today is the discounted stream of resulting damages—the [social cost of carbon](social-cost-of-carbon.md). With dynamics, policy stringency can rise over time even if contemporaneous emissions intensity falls. The optimal path depends on discounting, carbon-cycle persistence, damages, technology, and future information, not just an administrative escalation formula.

A carbon tax set below a credible marginal-damage estimate may still reduce harm, but its adoption should not be called optimal. Conversely, using a higher climate price to satisfy a stringent political temperature goal can be rationalized as meeting an externally specified constraint; it should not be mislabeled as a revealed welfare optimum. In a setting with innovation spillovers, the best policy mix may include separate support for clean R&D and infrastructure because a carbon price alone does not fully correct knowledge externalities.

## 4. Incidence and the revenue-recycling problem

Carbon pricing can increase electricity, heating and transport prices. Distributional incidence depends on energy expenditure shares, ownership of fossil assets, factor-market adjustments and availability of cleaner substitutes. Lower-income households may spend a greater fraction of income on necessities, but the net incidence of a carbon-fee-and-dividend program depends on who receives revenue and which prices respond. A fixed per-person transfer is often progressive in an accounting sense; general-equilibrium wages, rents and capital returns can change that pattern.

Revenue can finance transfers, environmental investment or reductions in other taxes. These choices alter incentives and politics. Output-based rebates to emission-intensive firms may lessen leakage but also subsidize production, diluting efficient output contraction. Carbon-border adjustments raise questions about embedded emissions accounting, administrative complexity and international trade rules. A border charge can reduce leakage under some assumptions and introduce new distortions under others; it should not be treated as a free efficiency gain.

## 5. Credibility, coverage and evaluation

Real systems must define included gases, sectors, installations, offsets, monitoring, reporting and verification. Methane and other gases have distinct lifetimes and equivalence metrics, so a common CO2-equivalent number embeds a time-horizon choice. Carbon-price announcements can accelerate investment when credible, yet future policy reversals create option value in delaying irrecoverable investments. Regulators should report actual effective marginal prices after exemptions and rebates, not only statutory rates.

Evaluation requires at least an emissions counterfactual, cost and incidence estimates, and careful treatment of relocation and emissions leakage. A country can reduce its territorial emissions through imports even when global emissions do not decline commensurately. Difference-in-differences or synthetic controls may help estimate effects, but policy adoption is endogenous and firms anticipate the change. External validity is not automatic across countries with different power systems, institutions or public revenue capacity.

## 6. Assessment with answers

**A.** Under $C(a)=2a^2$, what abatement follows a price of 20? **Solution:** $C'=4a=20$, so $a=5$, provided baseline emissions exceed five.

**B.** A regulator awards permits for free and a covered firm can sell them at 30 per ton. Does free allocation make the marginal cost of emitting zero? **Solution:** no; consuming a permit forgoes its 30 sale value, absent trade barriers or other restrictions.

**C.** A government charges a uniform tax of 20 to all sources, but urban local pollutants have different marginal health damages. Is the tax necessarily efficient for those pollutants? **Solution:** no. Location-specific co-pollutants require separate consideration even if globally mixed CO2 faces a common carbon price.

## 7. Sources and verification boundary

[Weitzman (1974)](https://doi.org/10.2307/2296698) studies price versus quantity instruments under uncertainty; [Golosov and coauthors (2014)](https://www.nber.org/papers/w17348) derive optimal fossil-energy taxes in a restricted general-equilibrium climate setting; [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) estimates a social cost of carbon in a specific DICE calibration. These are distinct claims. The numerical facility and two-firm cases above are synthetic, not observed policy effects or replications. Their first-order conditions and arithmetic are checked in the release script; full welfare and administrative conclusions require policy-specific evidence.

## 8. Dynamically changing emissions baselines

A firm's static abatement decision is not the full investment decision. A permanent clean asset may require an up-front payment and deliver reduced emissions for decades. If future tax rates are uncertain, firms compare expected discounted compliance savings with irreversible capital costs and an option value of waiting. The correct decision may therefore depend on a *credible expected path* of prices rather than today's price alone. A temporary tax can yield less clean-capital investment than a lower but predictable long-run price, depending on the sector and future technology costs.

$$
NPV_{clean}=-I+\sum_{t=1}^{H}\frac{\mathbb E_t[\tau_t\Delta e_t-\Delta c_t]}{(1+r)^t},
$$

where the expectation notation is schematic, and risk adjustment may require more than discounting at one fixed $r$. The avoided emissions $\Delta e_t$ must be defined against a credible counterfactual, while $\Delta c_t$ is the change in operating cost. A positive NPV is not conclusive if investment is mutually exclusive with alternative projects or requires constrained financing. National policy evaluation must also distinguish emissions within its territory from changes in emissions embodied in imports and exports.
