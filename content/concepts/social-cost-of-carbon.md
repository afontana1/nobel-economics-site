---
slug: social-cost-of-carbon
title: "Social cost of carbon: pulse damages and policy shadow values"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Social cost of carbon: pulse damages and policy shadow values

**Definition.** The social cost of carbon (SCC) is the monetized present-value marginal damage of emitting an additional metric ton of **CO2** at a particular date, under a specified economic and climate trajectory. It is not the annual damage of the ton, not necessarily the observed carbon tax, and not a constant physical property of the atmosphere. Its value depends on the reference emissions path, climate-response model, welfare weights, damage functions, discounting, uncertainty and adaptation. See [integrated assessment models](integrated-assessment-models.md) and [carbon stock dynamics](carbon-stock-dynamics.md).

## 1. Marginal pulse experiment

Let $E_t$ denote emissions in tons CO2, $D_s$ monetary climate damages in year $s$, and $\beta_{t,s}$ an appropriate discount factor for damages in $s$ evaluated in money at $t$. An elementary consumption-numeraire measure is

$$
SCC_t=\sum_{s=t}^{\infty}\beta_{t,s}\frac{\partial D_s}{\partial E_t}.
$$

This is a local derivative along a stated baseline, including the causal propagation of $E_t$ through carbon stocks, temperature, damage and endogenous economic responses. It does not follow that the SCC is simply $D'_t(E_t)$. If a model maximizes utility rather than discounted money and consumption marginal utility differs over time, the monetary SCC is the ratio of an emission perturbation's welfare effect to the marginal welfare value of one unit of current consumption, converted to dollars per ton.

For a **synthetic three-year toy model**, suppose one extra ton emitted now adds $1$, $0.8$ and $0.64$ units to a normalized exposure measure in years 1–3; monetary damages per exposure unit are $10$ each year; and the annual discount rate is 5%. The truncated shadow cost is

$$
SCC_0^{(3)}=\frac{10}{1.05}+\frac{8}{1.05^2}+\frac{6.4}{1.05^3}\approx22.31.
$$

The result has invented currency-per-ton units, is not a dollar estimate of actual climate damages, and excludes all damages after year 3. The calculation isolates why persistence and discounting matter. If the pulse persists for many centuries, a short horizon can severely understate its effect. Atmospheric persistence is richer than one geometric coefficient because distinct carbon reservoirs exchange mass over different timescales.

## 2. Connect the SCC to optimal emissions

Suppose an emitters' aggregate marginal benefit of emitting $MB(E)$ falls with emissions and global damage has marginal cost $SCC(E)$ in the current-value objective. At an interior optimum $MB(E^*)=SCC(E^*)$. A decentralizing emissions tax equals this marginal external cost only under the model's competitive and fiscal assumptions; otherwise other distortions matter. A carbon tax observed in a country can be above or below the calculated SCC for reasons unrelated to model error, including political constraints, a temperature cap, overlapping regulations or a broader policy package.

When future baseline emissions are altered, temperature, damage, and the pulse response can all change. Thus SCC is not universally transferable between policy trajectories or jurisdictions. A marginal global benefit from a ton reduced abroad can exceed the marginal domestic benefit to the emitter country; national taxes may reflect domestic preferences unless international cooperation internalizes global harms.

## 3. Risks, equity and the modeler's value judgments

Discounting is central. A lower consumption discount rate places greater present weight on future impacts, but simply asserting one fixed rate for centuries can mask disagreement about growth, uncertainty and intergenerational equity. For constant elasticity preferences, the Ramsey expression $r\approx\rho+\eta g$ is a conditional benchmark, not a universally dictated ethical rate. If regions differ in income and vulnerability, aggregating damages at market exchange rates or willingness-to-pay measures can give richer populations higher dollar weights. Equity weights and nonmarket valuations need transparent disclosure.

Deep uncertainty about tipping points, climate sensitivity, migration, food systems and conflict matters more than a neat confidence interval around one calibration. A single damage function that fits observed moderate temperature variation may extrapolate poorly to unprecedented warming. Probabilistic SCC estimates require distributions on uncertain parameters and coherent risk treatment; simply changing the discount rate and calling resulting point estimates confidence bounds is invalid.

## 4. Empirical and computational identification

A published SCC combines economic damage evidence, physical carbon-cycle response, temperature dynamics, baseline income and emissions projections, valuation, and normative parameters. Some physical parameters can be constrained by observations, while severe damages and future adaptation are less directly identified. Recent panel estimates of weather–income responses are informative but converting local short-term weather shocks into global long-run temperature damages requires strong external-validity assumptions. Damage functions can also fail to represent nonmarket health, ecosystem collapse, irreversibility, and unequal exposure.

Finite-difference calculations in an IAM should perturb emissions by a sufficiently small pulse and compare welfare paths under the same scenario and optimized responses. If the perturbation is too large, the exercise becomes an average cost, not a marginal derivative; if it is too small, numerical solver noise can dominate. Analysts must identify the unit of CO2 versus carbon and the price-year deflator. A number reported as 2010 dollars per ton cannot be compared directly to a tax reported in 2026 dollars without inflation adjustment.

## 5. Solved problems and failure case

**A.** Change the toy annual discount rate from 5% to zero while holding the same three damage flows. **Solution:** SCC becomes $10+8+6.4=24.4$, versus about $22.31$. That illustrates arithmetic discounting, not a claim about the social optimum.

**B.** If a policy avoids 100 tons of emissions and a locally constant SCC is 40 currency units per ton, what is the first-order benefit? **Solution:** approximately 4,000 units, provided the pulse is small enough for a linear approximation and the policy does not change the baseline. This is not a cost-benefit result until abatement costs and other effects are assessed.

**C.** An analyst estimates that a one-ton pulse causes no measurable harm in the year it occurs and concludes SCC is zero. **Solution:** false; future climate damages and uncertainty remain in the derivative. A model without future carbon persistence has omitted the central mechanism.

## 6. Source-to-claim map and boundaries

[Nordhaus (2017), *Revisiting the Social Cost of Carbon*](https://doi.org/10.1073/pnas.1609244114) calculates an SCC using an explicit DICE model; its estimates are calibration- and vintage-specific. [Golosov, Hassler, Krusell and Tsyvinski (2014)](https://www.nber.org/papers/w17348) derive an analytical optimal fossil-fuel tax under specialized equilibrium assumptions. [Pindyck (2013)](https://doi.org/10.1257/jel.51.3.860) critiques the apparent precision of IAM-based quantitative policy estimates. These sources do not validate the invented pulse example. Full model reproduction, alternative ethical weights, parameter uncertainty and historical data harmonization remain open tasks. Related: [dynamic carbon shadow prices](dynamic-carbon-shadow-price.md), [intergenerational discounting](intergenerational-discounting.md), [climate damages](climate-damage-functions.md), and [2018 Nobel chapter](../chapters/2018.md).

## 7. Stock persistence, policy feedback and valuation

If carbon has several atmospheric adjustment modes, the pulse response is a weighted sum of their survival factors, not one decay constant. Under locally linear damage and an externally specified baseline, one could write a teaching approximation with pulse-response kernel $h_{s-t}$:

$$
SCC_t=\sum_{s>t}\beta_{t,s}\,MD_s\,h_{s-t},
$$

where $MD_s$ measures monetary loss per unit of the relevant carbon stock and $h$ converts an extra unit of emissions into the stock change at date $s$. Each part requires a unit check. If $h$ is measured in GtC per ton CO2, an implicit factor of $12/44$ enters; if $MD_s$ refers to temperature rather than carbon stock, a climate-response derivative must intervene. This is precisely why a published SCC estimate must identify its numeraire, year, emissions unit, discount schedule and baseline.

The SCC is normally a local welfare derivative, whereas decisions about major emissions cuts can move the entire economy onto a different path and require **integrating marginal costs over a non-marginal policy change**. One must not multiply one baseline SCC point estimate by billions of tons and claim exact global benefits. Spatial distribution, endogenous technology and risk can shift the marginal damage along the path.
