---
slug: integrated-assessment-models
title: "Integrated assessment models: climate-economy systems and policy evaluation"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Integrated assessment models: climate-economy systems and policy evaluation

**Definition and boundary.** An integrated assessment model (IAM) connects emissions-producing economic activity, the physical climate system, impacts, and policy. IAMs can be process-based, reduced-form, optimization-based or simulation-based. They are not forecasts that become true by virtue of solving a dynamic equilibrium, and different models answer different questions. The DICE family associated with William Nordhaus provides a foundational example. See [carbon-stock dynamics](carbon-stock-dynamics.md), [climate damage functions](climate-damage-functions.md), [carbon pricing](carbon-pricing.md), and the [2018 Nobel chapter](../chapters/2018.md).

## 1. An explicit simplified module chain

A small Ramsey-style IAM has capital $K_t$, production $Y_t$, abatement fraction $\mu_t$, emissions intensity $\sigma_t$, carbon stock $M_t$, temperature $T_t$, and consumption $C_t$. An illustrative set of equations is

$$
Y_t=A_tK_t^{\alpha}L_t^{1-\alpha},\quad E_t=\sigma_tY_t(1-\mu_t),\quad M_{t+1}=\rho M_t+\chi E_t,
$$

with net output $Y_t^{net}=[1-\Lambda(\mu_t)-d(T_t)]Y_t$, and $K_{t+1}=(1-\delta)K_t+Y_t^{net}-C_t$. A physical temperature module must also be specified—for example a simple lagged response $T_{t+1}=\phi T_t+\gamma F(M_t)$ with forcing $F$ depending on concentration. Every symbol's units matter: annual CO2 emissions, stock carbon, percent of output, degrees, and discount periods must not be mixed.

A planner might maximize $\sum_t\beta^tL_t u(C_t/L_t)$ subject to these constraints. An optimal policy therefore reflects tradeoffs among consumption, investment, mitigation, adaptation and future damages. A simulation IAM instead takes policies as inputs and reports their possible consequences; the existence of an IAM does not imply that it has found a normative optimum.

## 2. Derive a toy policy tradeoff

Take an invented single-period economy with gross output 100, damages $d(T)=.02T^2$, and mitigation-resource cost $\Lambda(\mu)=.1\mu^2$, where $\mu\in[0,1]$. Suppose—solely for teaching—that temperature in this period obeys $T=2(1-\mu)$. Net output is $100[1-.02(2(1-\mu))^2-.1\mu^2]$. Net loss as a share of gross output simplifies to $L(\mu)=.08(1-\mu)^2+.1\mu^2$. Differentiation gives $L'(\mu)=-.16(1-\mu)+.2\mu$. Thus the illustrative interior optimum satisfies $\mu^*=.16/.36=4/9\approx.4444$. Loss at the optimum is about $0.04444$ of output, versus $0.08$ at zero abatement.

This toy treats the temperature response as contemporaneous and does not preserve carbon-stock memory; it is **not DICE**, cannot calibrate the real optimal carbon tax, and should not be used to infer a temperature target. Its use is solely to demonstrate the opportunity cost of abatement against a convex damage response. In a dynamic model, current mitigation reduces future forcing, while current consumption foregone has an immediate opportunity cost. The corresponding optimality conditions include carbon and capital costates rather than the single derivative above.

## 3. Calibration versus identification

IAM inputs often come from different evidence bases: physical carbon-cycle parameters, growth and energy projections, damage regressions, technological cost schedules, and explicit ethical discounting assumptions. A good validation report identifies which quantities are estimated from data, calibrated to match benchmark statistics, imposed as scenario assumptions, and chosen normatively. Fitting an aggregate temperature path can leave many unobserved parameters observationally equivalent. A fit to historical output does not prove that the model's damage function is accurate at never-before-seen warming levels.

Out-of-sample hindcasts can test some dynamics, but long-horizon consequences may remain empirically unidentifiable. Model comparison should align time steps, emissions definitions, socioeconomic scenarios, damage inclusion, adaptation responses, geographic aggregation, welfare weights and monetary units. Estimates of the social cost of carbon that differ between models can be decomposed by modules rather than mistaken for random measurement noise alone.

## 4. Uncertainty, tipping and distribution

Expected utility under uncertain climate sensitivity is not generally equivalent to evaluating utility at expected climate sensitivity. Nonlinear damage means Jensen's inequality can create a wedge, and rare catastrophic outcomes can dominate welfare depending on their probabilities and utility consequences. IAM solutions may be highly sensitive to tail distributions, whereas ordinary Monte Carlo parameter sampling can fail to explore model-form uncertainty. A transparent analysis reports alternative damage forms and robustness to discontinuities and tipping dynamics.

Globally aggregated welfare can conceal severely unequal regional exposure. Damages in poor countries may be undervalued by income-weighted willingness to pay if no equity weights are used. Global optimizing models also differ from strategic models where each country chooses its own policy; [climate public goods](climate-public-goods-game.md) and [common-pool governance](common-pool-resources.md) address cooperation obstacles that a benevolent global planner assumes away.

## 5. Policy comparison and validity

A policy evaluation should compare clearly specified paths, not simply label a baseline 'business as usual'. Baselines with different clean-technology trends can produce different apparent mitigation costs. If the model endogenizes learning by doing, green innovation can respond to carbon prices, but those gains depend on evidence about spillovers and substitution. Adaptation may reduce damages while using resources, and migration can shift costs geographically rather than eliminate them.

The model should explicitly state whether permits, taxes or standards determine emissions, whether emissions leakage is represented, and whether atmospheric carbon removal is constrained by permanence and scale. When outcomes are compared in dollars, distinguish discounted net present values, contemporaneous gross output, consumption-equivalent welfare, and undiscounted damages. These are different economic objects even when all are reported as 'costs'.

## 6. Solved checks

**A.** In the toy model, evaluate losses at $\mu=0$ and $\mu=1$. **Solution:** at zero abatement loss share .08; at full abatement loss share .1, so neither extreme beats the interior solution .04444.

**B.** Let $E=\sigma Y(1-\mu)$, $Y=100$, $\sigma=.5$, $\mu=.4$. **Solution:** $E=.5(100)(.6)=30$ units. If $Y$ grows while $\sigma$ falls, the sign of changes in $E$ depends on both effects, not on intensity alone.

**C.** A model reports higher consumption in 2050 with delayed mitigation but excludes damages after 2100. Is it enough to rank the policies? **Solution:** no. Horizon truncation changes the valuation of long-lived carbon and can bias comparisons, even without any arithmetic error.

## 7. Scholarly lineage and open checks

[Nordhaus (1992)](https://doi.org/10.1126/science.258.5086.1315) introduced an integrated climate–economy approach; [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) revised the DICE model and SCC calculation. [Pindyck (2013)](https://doi.org/10.1257/jel.51.3.860) critiques foundational uncertainty in damage and discounting. Their original numerical estimates are **not** recreated in the toy example. Specialist review is needed for every module, identification claim and welfare interpretation. Additional context: [intergenerational discounting](intergenerational-discounting.md) and [dynamic carbon shadow prices](dynamic-carbon-shadow-price.md).

## 8. Model architecture and reproducibility checklist

A reproducible IAM analysis must provide initial capital and atmospheric stocks, time steps, units, discounting, exogenous productivity and population paths, emissions intensities, climate modules, damage parameters, mitigation cost schedules, terminal conditions and solution method. Optimized control paths should be independently recalculated from the stated objective. Reporting a single temperature or SCC trajectory without its underlying assumptions does not permit a scientific comparison with another IAM. A package should preserve version numbers because even small calibration changes can materially affect policy outputs.

A particularly useful consistency test is to perturb emissions by one small pulse in a simulation and compare resulting future carbon stocks, temperature, damages and shadow prices. If the code reports damages at dates before the pulse enters the stock, it has a timing mistake. If the simulated concentration response violates carbon mass balance or converts a tonne of CO2 as though it were a tonne of elemental carbon, the numerical welfare calculation cannot be trusted. Other useful checks include recovery of a no-climate-damage benchmark when damage parameters are set to zero and convergence of results as the time grid is refined.

$$
\frac{\partial W}{\partial E_t}\ \text{and}\ \frac{\partial W}{\partial C_t}
$$

must be expressed in the same normalization before their ratio is called a dollar-per-ton SCC. Unit and timing tests can uncover bugs, but they do not validate disputed long-horizon damage extrapolations.
