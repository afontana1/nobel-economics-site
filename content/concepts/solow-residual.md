---
slug: solow-residual
title: "Solow residual: measured TFP and its interpretation"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2004, 2018]
---

# Solow residual: measured TFP and its interpretation

## Definition, origin and a frequent mistake

The **Solow residual** is the component of observed output growth that is not accounted for by measured factor-input growth under a specified aggregate production relationship. In a Cobb–Douglas accounting exercise, it is typically labeled total factor productivity (TFP) growth. This is a *constructed residual*, not a device that directly records inventions, managerial competence or exogenous technology shocks. Any omission or mismeasurement of inputs, prices or production relationships affects the remainder.

Solow's 1957 *Technical Change and the Aggregate Production Function* is the foundational accounting reference. Related research on business cycles and development emphasizes that measured TFP can move for reasons other than underlying technical possibilities. Read the broader method at [growth accounting](growth-accounting.md), model-based explanations at [real business cycles](real-business-cycles.md), and the [2004](../chapters/2004.md) and the 1987 Nobel Prize (outside this library’s chapter range) Nobel research chapters. The [2018 chapter](../chapters/2018.md) links the debate to endogenous invention, a different concept from a measured remainder.

## Derivation in levels and changes

Assume $Y_t=A_tK_t^\alpha L_t^{1-\alpha}$, $0<\alpha<1$, with all variables strictly positive. Rearrange to define the **implied productivity level**:

$$
 A_t=\frac{Y_t}{K_t^\alpha L_t^{1-\alpha}}.
$$

Taking logs shows why the growth residual is an arithmetic difference of log changes:

$$
\Delta\ln A=\Delta\ln Y-\alpha\Delta\ln K-(1-\alpha)\Delta\ln L.
$$

This equality is exact for the Cobb–Douglas level identity when $\alpha$ remains constant and data are measured consistently. If raw percentage growth rates are inserted instead of log differences, the familiar percentage-point contribution formula is a first-order approximation. In a general differentiable production function, input elasticities need not equal constant shares; using labor compensation and capital income shares as weights requires additional assumptions about market structure and factor payments.

The residual can be positive or negative. A decline does not logically establish that society has forgotten how to produce goods. Temporary shutdowns, capital scrapping, demand fluctuations, weather and imperfect measurement may lower observed output relative to a conventional input index.

## Solved example 1: the familiar contribution calculation

Set measured annual output growth at 3%, capital input growth at 4%, labor input growth at 1%, and $\alpha=0.33$. Approximate TFP growth is $3-0.33(4)-0.67(1)=3-1.32-0.67=1.01$ percentage points. If labor quality improves but is absent from the labor series, part of the reported 1.01 points may reflect better worker skills rather than autonomous technological change. Likewise, fixed capital stocks can hide changing utilization intensity.

## Solved example 2: exact levels versus approximation

Normalize initial output, capital and labor each to 100, so $A_0=100/(100^{0.3}100^{0.7})=1$. In the next period let $Y_1=103$, $K_1=104$, $L_1=101$, and $\alpha=0.3$. The exact implied relative productivity is

$$
\frac{A_1}{A_0}=\frac{1.03}{1.04^{0.3}1.01^{0.7}}.
$$

The log change is $\ln(1.03)-0.3\ln(1.04)-0.7\ln(1.01)\approx0.01083$, or 1.083 log-percentage points. The simpler arithmetic using raw changes yields $3-0.3(4)-0.7(1)=1.1$ points. The small gap comes from discrete compounding, not evidence of an unusual technology shock. For very large changes the log-versus-simple distinction becomes more important.

## A negative residual is not proof of technological regress

Consider an invented recession in which measured output shrinks 2%, capital services appear unchanged, and recorded labor hours shrink 1%, using $\alpha=0.4$. The approximate residual is $-2-0.4(0)-0.6(-1)=-1.4$ percentage points. Workers may be producing less because of interruptions, lower capacity use or supply bottlenecks. If the measurement system does not capture actual utilization, the residual mechanically absorbs these effects. Treating it as a directly observed deterioration in production blueprints would overstate what the data can show.

## Counterexample: imperfect competition and markups

Under competitive constant-returns production, factor-income shares can approximate output elasticities. With markups, firms' factor costs may be less than factor marginal products valued at observed output prices. A researcher using unadjusted cost shares can therefore calculate an apparent productivity movement even when technology is unchanged and input choices respond to demand. This issue is especially acute with sales-based rather than quantity-based measures of firm productivity, where changing prices and market power influence recorded revenue.

There is also a composition problem. A high-productivity firm expanding its market share can raise aggregate TFP even without any improvement within individual firms. That reallocation can be economically valuable, but it is a different mechanism from invention. Data revisions, updated deflators and new treatment of digital services can change previously published residual series.

## A measurable remainder is not a measurement of welfare

A residual constructed from market-valued output can overlook nonmarket production, pollution damage, health improvements and leisure. A machine that raises revenue through higher markups rather than more physical output can change a revenue-based productivity measure without a corresponding social efficiency gain. When evaluating public policy, productivity is best interpreted alongside prices, distribution, environmental impacts and independently measured consumer outcomes. Neither sign nor magnitude of the residual by itself ranks welfare policies.

## Research design and practical measurement

Serious TFP measurement requires consistent boundaries for output, capital services and labor input. Hours, human capital, equipment quality, inventories, intangible assets, energy, and intermediate materials may need separate accounting. Productivity at the firm level is often estimated with control-function or structural methods designed to address endogenous input choices, although each method imposes its own assumptions and may be sensitive to price data. There is no measurement strategy that removes all uncertainty.

Using TFP changes as identified 'technology shocks' in a macroeconomic model demands an additional argument. Demand or monetary disturbances can change labor effort and utilization; policy or regulation can affect measured output and input choices. Causal interpretation requires instruments, structural restrictions or independent evidence, and inference must distinguish true technology from endogenous movements. This is one reason the Solow residual remains important but controversial in empirical business-cycle research.

Policy implications are similarly limited. A country's TFP acceleration could reflect diffusion, institutional reform, reallocation, better infrastructure or statistical changes. Policymakers should investigate the mechanism rather than infer from the word 'productivity' that simply increasing patent subsidies will reproduce the observed change. Welfare and distributional analysis must ask who benefits, what costs are omitted from GDP, and whether productivity measures reflect environmental externalities.

## Source-to-claim references

- [Solow (1957), *Technical Change and the Aggregate Production Function*](https://www.jstor.org/stable/1926047): original residual accounting and caveats about aggregation.
- [Hall and Jones (1999), *Why Do Some Countries Produce So Much More Output per Worker Than Others?*](https://doi.org/10.1162/003355399555954): a development-accounting application and interpretation issues.
- [Solow (1956), *A Contribution to the Theory of Economic Growth*](https://doi.org/10.2307/1884513): related but distinct neoclassical capital-dynamics model.

## Assessment with solutions

**Exercise 1.** With $g_Y=2\%$, $g_K=3\%$, $g_L=1\%$, $\alpha=0.4$, compute the approximate residual. **Solution:** $2-0.4(3)-0.6(1)=0.2$ percentage points.

**Exercise 2.** Can increased overtime intensity appear as residual growth if employment headcount is unchanged? **Solution:** yes; omitted changes in labor utilization can raise output relative to measured input growth.

**Exercise 3.** What extra assumptions are required to equate observed factor income shares to technology elasticities? **Solution:** an appropriate production form, competition or correct markup adjustment, consistent factor payments and no omitted economically important inputs.

## Editorial provenance

This is an **unreviewed teaching manuscript**. The exact-level calculation uses invented figures; the residual is an accounting construct, not a claim that technological innovations have been independently identified.
