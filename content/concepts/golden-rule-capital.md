---
slug: golden-rule-capital
title: "Golden-rule capital: steady consumption and the cost of accumulation"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2006]
---

# Golden-rule capital: steady consumption and the cost of accumulation

## Definition and the welfare question

The **golden-rule capital stock** is the amount of capital per effective worker that maximizes **sustainable steady-state consumption per effective worker** in a standard neoclassical growth model. It does not necessarily maximize the discounted lifetime welfare of people alive today, choose a socially just distribution, or tell an economy how rapidly to adjust from its current capital stock. It is a useful benchmark because more capital increases production but also requires additional resources to offset depreciation and the growth of effective labor.

The term is associated particularly with Edmund Phelps's 1961 golden-rule discussion and related optimal-growth research. The underlying production-and-accumulation framework draws on Solow's 1956 growth model. Phelps's 2006 Nobel contribution covers wider intertemporal macroeconomic and labor-economic problems; the [2006 chapter](../chapters/2006.md) places this benchmark in that context. See also [growth accounting](growth-accounting.md) for production-factor measurement. For the choice of saving based on a lifetime utility criterion, see [golden rule versus Ramsey](golden-rule-versus-ramsey.md) and Ramsey optimal growth.

## The capital law and the consumption tradeoff

Let $K$ denote aggregate physical capital, $L$ workers, $E$ labor efficiency, and $k=K/(EL)$ capital per effective worker. Let effective labor grow continuously at rate $n+g$, where $n$ is labor growth and $g$ labor-efficiency growth. Suppose output per effective worker is $f(k)$, with $f'>0$, $f''<0$, and capital depreciates at rate $\delta\geq0$. Let $c$ be consumption per effective worker and assume a closed economy with no government or net exports. The resource law is

$$
\dot k=f(k)-c-(n+g+\delta)k.
$$

On a steady path in effective-worker units, $\dot k=0$, so feasible steady consumption is

$$
 c^{ss}(k)=f(k)-(n+g+\delta)k.
$$

Write $m=n+g+\delta$ for the amount of net investment per unit of $k$ required to keep effective-worker capital constant. The first-order condition for an interior maximum is

$$
 \frac{dc^{ss}}{dk}=f'(k)-m=0,
 \qquad f'(k_{GR})=n+g+\delta.
$$

Concavity $f''<0$ makes this a maximum when feasible. The rule equates the extra output from one unit of capital to the extra long-run maintenance burden it creates. An economy below $k_{GR}$ has a positive marginal sustainable-consumption gain from further accumulation; above it, reducing the capital stock can raise future sustainable consumption. This is about **steady states**, not the direction of an unconstrained immediate policy change.

## Solved example 1: the square-root benchmark

Take $f(k)=\sqrt{k}$ and $m=0.10$, an invented production function and maintenance rate. Because $f'(k)=1/(2\sqrt k)$, the golden-rule condition is $1/(2\sqrt{k})=0.1$. Therefore $\sqrt{k_{GR}}=5$ and $k_{GR}=25$. Feasible steady consumption is $c=\sqrt{25}-0.1(25)=5-2.5=2.5$. At $k=16$, consumption is $4-1.6=2.4$, lower by 0.1. At $k=36$, consumption is $6-3.6=2.4$, also lower by 0.1. Increasing capital without limit would reduce steady consumption because replacement requirements eventually outrun marginal output.

## Solved example 2: faster effective-labor growth

Keep $f(k)=\sqrt{k}$ but let $m$ rise from 0.10 to 0.20 because capital depreciates faster or effective labor grows more rapidly. Now $1/(2\sqrt{k})=0.20$ implies $\sqrt{k_{GR}}=2.5$, so $k_{GR}=6.25$. Maximum steady consumption is $2.5-0.20(6.25)=1.25$. The optimum capital *per effective worker* falls because maintaining each unit is more costly. The model does not predict a fall in aggregate capital when the number or efficiency of workers is growing; it addresses capital intensity and the equilibrium resource constraint.

## When the golden rule is not a Ramsey optimum

The golden rule ignores whose welfare is maximized during the transition and how future utility is discounted. Starting below $k_{GR}$, raising saving to accumulate more capital requires current households to consume less. If people are impatient, the eventual gain in consumption may not compensate them for the earlier sacrifice. Alternatively, starting above the golden rule, the economy might be dynamically inefficient in a relevant overlapping-generations model, although detecting dynamic inefficiency requires more than comparing a crude national saving rate with a formula.

The capital stock also depends on assumptions about technology. With distortionary taxes, environmental damages, learning-by-doing spillovers or markups, the *social* marginal product may differ from the privately measured return. Public capital and human capital may be complementary to machinery; treating them as a single homogeneous good conceals portfolio and distribution issues. The condition $f'=m$ is therefore a benchmark for a specified aggregate technology rather than a universal policy threshold.

## Counterexample: transitional welfare can dominate

Suppose an economy has very low capital and must greatly reduce consumption for several decades to approach $k_{GR}$. If vulnerable households face subsistence needs or credit constraints, the transition may cause severe harm even when the destination has higher stationary consumption. Another possible plan could offer lower distant consumption but better welfare for presently living generations. Because the golden rule contains no welfare discounting, cohort structure or income distribution, it cannot rank those plans.

A second issue is asset valuation. Investment in a machine can increase reported physical capital even if product demand collapses and the machine has little social value. The assumption that every increment of $K$ produces output through a stable concave function may fail during major technological change. The theoretical optimum must not be translated mechanically into an instruction to maximize a national capital-stock statistic.

## Data, identification and public finance

Estimating the golden-rule position requires information on depreciation, labor and efficiency growth, and the marginal social product of capital. Average output-to-capital ratios do not generally equal marginal products. Observed capital returns can contain monopoly rents, risk premia, taxes and measurement errors. Capital services vary by asset, utilization and vintage; treating structures, software and machinery as identical makes estimation fragile. Income-share methods often rely on competitive factor-pricing assumptions that may not hold.

Policy tools include saving incentives, public investment, pension rules and tax treatment of capital, but their causal effects on saving and investment differ across households and firms. A study should distinguish changes in aggregate saving from reallocations between accounts and investigate who bears the cost of higher accumulation. International capital flows further weaken the equivalence between domestic saving and domestic investment in an open economy.

## Sources and claim boundaries

- [Phelps (1961), *The Golden Rule of Accumulation*](https://www.jstor.org/stable/1812790): original golden-rule argument in a growth-theory setting.
- [Solow (1956), *A Contribution to the Theory of Economic Growth*](https://doi.org/10.2307/1884513): benchmark capital-accumulation framework.
- [Ramsey (1928), *A Mathematical Theory of Saving*](https://doi.org/10.2307/2224098): a distinct intertemporal optimal-saving approach.

The chosen $f(k)$ and numerical parameters are pedagogical and are not empirical estimates from these papers.

## Exercises with complete solutions

**Exercise 1.** If $f(k)=2\sqrt{k}$ and $m=0.2$, find $k_{GR}$ and $c_{GR}$. **Solution:** $f'=1/\sqrt{k}=0.2$ yields $k_{GR}=25$; consumption is $2(5)-0.2(25)=5$.

**Exercise 2.** Under $f(k)=\sqrt{k}$ and $m=0.1$, is $k=100$ above or below the golden rule? **Solution:** $f'(100)=0.05<0.1$, so it is above; reducing $k$ toward 25 raises steady consumption.

**Exercise 3.** Why does the condition $f'=m$ not choose a saving rate for every country? **Solution:** adjustment costs, preferences, imperfect markets, distribution, technology and the initial capital state matter for an actual welfare-maximizing path.

## Editorial provenance

This is an **unreviewed teaching manuscript** with synthetic calculations. Welfare, calibration and applicability to any real economy require independent scholarly verification.
