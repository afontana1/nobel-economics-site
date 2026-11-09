---
slug: carbon-stock-dynamics
title: "Carbon stock dynamics: accumulation, residence and impulse responses"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Carbon stock dynamics: accumulation, residence and impulse responses

**Definition and distinction.** Carbon emissions are a *flow* while atmospheric carbon concentration is a *stock*. The warming consequence of emitting an additional ton depends on the carbon cycle, baseline accumulation, ocean and land uptake, and the ensuing radiative forcing. A one-box decay model provides useful mathematics but must not be confused with an empirically complete description of the climate system. See [social cost of carbon](social-cost-of-carbon.md), [integrated assessment models](integrated-assessment-models.md), and the [2018 Nobel chapter](../chapters/2018.md).

## 1. Stock accounting with clear units

Let $M_t$ be atmospheric carbon above a fixed preindustrial reference, measured in billion tonnes of **carbon** (GtC), and $E_t$ the flow entering the atmospheric box in GtC per year. The simplest discrete equation is

$$
M_{t+1}=\rho M_t+E_t,\qquad 0\leq\rho\leq1.
$$

The coefficient $\rho$ represents the fraction left in this modeled box between dates. This is **not** a universal yearly survival fraction for every CO2 molecule; natural carbon exchanges involve multiple reservoirs and feedbacks. If reported emissions are in tonnes of CO2 instead, divide by $44/12$ to convert to tonnes of carbon before inserting them into a carbon-stock equation measured in carbon units. If a model includes a permanent or very long-lived atmospheric fraction, a single constant geometric decay term can misstate the long tail.

Iterating gives $M_t=\rho^t M_0+\sum_{j=0}^{t-1}\rho^{t-1-j}E_j$. Each past emissions flow is weighted by its survival factor. This algebra clarifies why a decline in *annual* emissions can still be accompanied by a rising atmospheric concentration: the current addition may exceed removal. Under constant annual emissions $\bar E$, the special one-box steady state would be $\bar M=\bar E/(1-\rho)$ for $\rho<1$; the arithmetic is a mathematical property of the simplification, not an observation that real atmospheric CO2 must rapidly return to a fixed steady state.

## 2. Two-period numerical case

In an invented toy economy, let $M_0=100$ GtC (a normalized excess stock), $\rho=0.8$, $E_0=30$ GtC and $E_1=10$ GtC. Then $M_1=0.8(100)+30=110$ and $M_2=0.8(110)+10=98$. Thus emissions in the second year are positive even while the stock falls because modeled absorption of the existing stock exceeds the new addition. For a one-GtC pulse in $E_0$ with all later flows unchanged, the change is $\Delta M_1=1$ and $\Delta M_2=0.8$ GtC. This impulse-response logic is the first input to an SCC calculation, not a direct estimate of future monetary damage.

A stock may also interact with climate forcing through a logarithmic relationship such as $F_t=\kappa\log(C_t/C_0)$, with forcing in watts per square meter and concentrations in the same units in numerator and denominator. Because forcing is not temperature, and temperature is not damages, several transformations remain between the carbon stock and measured economic outcomes. Moving directly from one ton of emissions to a fixed dollar loss without these links hides crucial assumptions.

## 3. Multi-reservoir extension

A more realistic small model uses a vector of stocks $\mathbf M_t$ for atmosphere, upper ocean and deeper reservoirs. Its discrete form is

$$
\mathbf M_{t+1}=A\mathbf M_t+\mathbf b E_t,
$$

where $A$ captures exchanges and $\mathbf b$ the fraction of emissions entering each box. The eigenvalues of $A$ determine short- and long-lived modes. The full impulse response after $h$ periods is $A^{h-1}\mathbf b$, subject to the timing convention. Conservation of carbon across reservoirs demands careful accounting of transfers: a transfer from atmosphere to ocean is not a disappearance from the Earth system, though some stores can become effectively sequestered for policy horizons.

A time-varying linear model may still be inaccurate under ocean saturation, ecosystem change and altered natural sinks. Fossil carbon and land-use carbon can have distinct reporting uncertainty. Earth-system models include nonlinear feedbacks; one linear impulse-response matrix is not a calibrated prediction over all warming levels.

## 4. Carbon budgets and net-zero interpretation

In stylized cumulative-emissions analyses, temperature may be approximated as proportional to cumulative CO2 emissions across specified ranges, while non-CO2 forcing, aerosol changes, carbon-cycle response, and post-zero-emissions temperature dynamics complicate the relation. Net-zero **CO2 emissions** means that anthropogenic CO2 additions are balanced by anthropogenic removals under an explicitly defined accounting boundary; it does not instantaneously return temperatures or atmospheric concentrations to a preindustrial level. Different gases require different stabilization paths and CO2-equivalence conventions.

Carbon budgets should state an initial temperature benchmark, probability threshold, non-CO2 scenario, time period and treatment of negative emissions. A claim that a remaining budget is an exact physical constant ignores climate sensitivity, natural variability and uncertain sink responses. Leakage and double counting matter when corporate or national carbon accounting includes land-based sinks, traded offsets, or reforestation whose storage may be reversed by fire or future land clearing.

## 5. Measurement, identification and uncertainty

Atmospheric CO2 concentration measurements constrain the realized stock path, but allocation among natural fluxes and anthropogenic sinks requires independent observations and models. Emissions inventories are built from activity data, fuel carbon content, land-use estimates and other data sources; measurement errors can be correlated across sectors. A carbon stock model fitted to a short window may reproduce recent concentrations while producing an erroneous century-scale pulse response.

A credible calibration documents units, mass balance, horizon, parameters and sensitivity ranges. It should distinguish atmospheric fractions from residence times and from mean adjustment lifetimes. An observed yearly uptake rate cannot necessarily be extrapolated unchanged for hundreds of years. Comparing alternative climate models requires aligning the same emissions pulse and baseline scenario; otherwise the difference may be due to scenario rather than carbon-cycle dynamics.

## 6. Exercises and failure cases

**A.** At $M_0=10$, $\rho=.9$ and $E_0=3$, find $M_1$. **Solution:** $M_1=12$. If $E_1=1$, $M_2=.9(12)+1=11.8$.

**B.** One tonne of elemental carbon is oxidized completely to CO2. **Solution:** it corresponds to $44/12\approx3.667$ tonnes of CO2. An SCC stated per tonne CO2 is not interchangeable with an SCC per tonne C.

**C.** A commentator claims atmospheric carbon must decline when annual emissions decline. **Solution:** false; the sign of $M_{t+1}-M_t=E_t-(1-\rho)M_t$ depends on emissions **minus** modeled removal, not the change in the emissions flow.

## 7. Research references and status

[Nordhaus's DICE introduction (1992)](https://doi.org/10.1126/science.258.5086.1315) links carbon accounting and economic optimization. [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) describes a later DICE climate module. These bibliographic links support the modeling lineage, not the toy values $\rho=.8$ or $M_0=100$. Rigorous physical calibration and emissions-inventory reproducibility require further source-specific work. The companion [dynamic carbon shadow-price](dynamic-carbon-shadow-price.md) article turns the stock impulse response into a welfare valuation.

## 8. A simple inverse problem and identification warning

Suppose a researcher observes the atmospheric stock for two dates and estimates a retention coefficient by rearranging the one-box identity. Given error-free stock measurements and emissions converted to the same unit, the estimate is

$$
\widehat\rho=\frac{M_{t+1}-E_t}{M_t},\qquad M_t\ne0.
$$

For the synthetic first period $M_0=100$, $E_0=30$, and $M_1=110$, this gives $\hat\rho=.8$. But in reality, observational errors, land-use fluxes, natural sinks and omitted reservoirs mean that the estimate is not a structural carbon-cycle constant. Fit over a short sample can be excellent even when long-run impulse responses are badly wrong. Annual air-to-sea exchange and geological sequestration occur on different horizons, and climate feedbacks can change uptake.

This distinction also prevents a common statistical mistake: equating an atmospheric CO2 growth-rate slowdown with negative anthropogenic emissions. If emissions remain positive but reduced, concentrations can rise more slowly without falling. Even after net-zero anthropogenic CO2 is reached, the system's future adjustment can depend on ocean heat uptake, land carbon feedbacks and continuing non-CO2 forcing. The toy stock equation is an accounting lesson, not a full attribution model.
