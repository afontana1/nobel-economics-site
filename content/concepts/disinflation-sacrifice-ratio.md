---
slug: disinflation-sacrifice-ratio
title: "Disinflation and the sacrifice ratio"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2006, 2004, 2011]
---

# Disinflation and the sacrifice ratio

## 1. Definition, units and policy question

**Disinflation** is a fall in the rate of price inflation; it is not necessarily deflation, which is a fall in the price level. The **sacrifice ratio** summarizes the cumulative shortfall of actual output from a specified baseline relative to a reduction in trend inflation. It is a descriptive episode statistic unless a research design identifies the causal contribution of disinflationary policy. The numerator depends on an unobservable counterfactual output path and the denominator on the chosen inflation trend and episode dates.

For output gaps $g_t=100(Y_t-Y_t^*)/Y_t^*$ in percentage points relative to potential output $Y_t^*$, a common discrete approximation is

$$
SR=\frac{-\sum_{t=t_0}^{t_1}g_t\Delta t}{\pi_{before}-\pi_{after}},
$$

for a positive fall in inflation, where $\Delta t$ is measured in years. If two years have output gaps of $-3\%$ and $-2\%$, and permanent trend inflation falls by 1 point, then $SR=(3+2)/1=5$ **percentage-point-years of output gap per percentage point of disinflation**. If quarterly gaps are used, each quarter contributes one-fourth as many year-equivalent units. Mixing monthly inflation changes with annual gap sums produces a misleading statistic.

## 2. A stylized Phillips-curve mechanism

In a simplified expectations-augmented model,

$$
\pi_t=\pi_t^e+\kappa x_t+s_t,\quad\kappa>0,
$$

where $x_t$ is output relative to potential. If expectations are entirely backward-looking, $\pi_t^e=\pi_{t-1}$, and cost shocks vanish, then

$$
\pi_t-\pi_{t-1}=\kappa x_t.
$$

Summing through a disinflation yields $\pi_{after}-\pi_{before}=\kappa\sum_t x_t$. Thus $-\sum_t x_t/(\pi_{before}-\pi_{after})=1/\kappa$ (with periods treated as unit intervals). This prediction relies on fixed $\kappa$, no shocks, a correctly measured gap and backward-looking expectations. Credible announcements that directly change expected inflation, wage indexation shifts or supply improvements can alter the output cost.

For $\kappa=.25$, the simple model gives an output-gap sacrifice of four point-periods per inflation point. If inflation must fall 2 points and no other shocks matter, the sum of output gaps must equal $-8$. The policy can distribute that shortfall over time, but the linear model does not tell whether a fast disinflation has lower welfare cost or changes participation, default risk and investment.

## 3. Why an episode ratio is not automatically causal

A central bank may raise rates in response to rising inflation expectations before inflation falls; other shocks simultaneously affect output. A recession caused by a banking crisis may produce disinflation as a byproduct. Conversely, a favorable energy-price shock may reduce inflation with little output loss. Summing the observed gap during an episode cannot separate these forces. Identification may rely on narrative monetary policy actions, external instruments, announcement surprises or a structural model, each with exclusion and timing assumptions.

Potential output is not measured directly. Filters that use the full sample may revise the baseline after a recession, reducing measured gaps retrospectively. Hysteresis can make lost output persistent; a temporary-gap sum may understate long-run costs. Inflation statistics also change with commodity prices, measurement revisions and headline/core definitions. The denominator should correspond to the sustained reduction relevant to the research question, not simply the lowest one-month inflation print.

## 4. Timing, expectations and credibility

Suppose nominal wage contracts are fixed for one year. A surprise tightening can reduce demand before wage growth responds, increasing unemployment and creating an output gap. If the central bank commits credibly to a future lower inflation path and contracts can be adjusted, expected inflation may fall sooner. But the claim that credibility makes disinflation costless requires strong assumptions about adjustment, information and market clearing. Real wage rigidities, financial leverage and sectoral reallocation may make costs persistent even with rational expectations.

A typical debate contrasts abrupt and gradual disinflation. Laurence Ball's 1994 study of OECD episodes reports associations between sacrifice ratios, disinflation speed and wage-setting flexibility in its sample. This does not imply one speed is globally optimal: selection, sample era, policy frameworks and measurement choices matter. No historical episode numbers are claimed here beyond the linked study's bibliographic summary.

## 5. Two worked episode comparisons

**Episode A: yearly data.** Inflation falls from 7% trend to 4% trend over three years; annual output gaps are $-2\%,-4\%,-3\%$. The cumulative shortfall is $2+4+3=9$ point-years and $SR=9/3=3$. If the baseline potential-output path was overestimated by 1 point in each year, corrected gaps are $-1,-3,-2$ and $SR=6/3=2$. Baseline estimation alone changes the result substantially.

**Episode B: quarterly timing.** Inflation declines from 5% to 3%; quarterly gaps are $-2,-4,-4,-2\%$. The year-equivalent cumulative shortfall is $(2+4+4+2)/4=3$ point-years, so $SR=3/2=1.5$. Omitting quarter weighting would incorrectly give 6.

A policy comparison between A and B would additionally require comparable potential-output estimates, inflation definitions, initial conditions, fiscal policy, expectations and shocks. Lower sacrifice ratios are not necessarily lower welfare losses if the distribution of job loss, defaults and persistent output effects differs.

## 6. Welfare, distribution and robustness

A single ratio cannot tell us who pays the cost. Unemployment losses are concentrated among displaced workers and vulnerable firms; inflation reduction benefits depend on nominal assets, wages, tax systems, and credibility. An optimal disinflation policy balances the expected welfare benefit of lower inflation against transition costs and the chance of financial distress. Different welfare weights can rank the same episode ratios differently.

Robust reporting should include confidence bands or sensitivity ranges over trend-inflation definitions, start/end dates, potential output, price shocks, discounting of delayed costs, and policy-shock identification. Researchers should disclose whether gaps represent annual averages, quarterly output shortfalls, or discounted losses relative to a full counterfactual growth path.

## 7. Exercises and solutions

**A. Basic ratio.** Two annual gaps are $-1$ and $-3$ and inflation falls by 2 points. **Solution:** $SR=(1+3)/2=2$ point-years per inflation point.

**B. Quarterly units.** Four quarterly gaps are all $-4$ and inflation falls 2 points. **Solution:** numerator $(4\times4)/4=4$ point-years, so ratio 2, not 8.

**C. Phillips benchmark.** With $\kappa=.2$, backward-looking expectations and no shocks, what is the stylized gap sacrifice per inflation point? **Solution:** $1/.2=5$ point-periods.

**D. Identification.** Inflation falls after global energy prices collapse while domestic output rises. Is a negative measured sacrifice ratio evidence monetary policy generates free disinflation? **Solution:** Not without separating energy shocks and other changes from the causal policy effect.

## 8. Intertemporal valuation and measurement uncertainty

Two disinflations can have the same unweighted cumulative output gap but different time paths. Let losses be $L_1=4,L_2=0$ in one episode and $L_1=0,L_2=4$ in another, in output-gap point-years, with inflation falling two points in each. The traditional sacrifice ratio is 2 for both. A discounted loss measure with factor $\beta=.9$ and period-0 valuation gives $L^{PV}=L_1+\beta L_2$: the first path costs 4, the second 3.6, and their discounted ratios are 2 and 1.8. Such welfare weighting requires an explicit discount factor and is not the conventional published episode statistic.

A more serious problem occurs when a recession destroys capital or labor-market attachment and potential output itself falls. The typical gap integral treats potential output as a baseline, but its statistical estimate may revise downward after the recession. A true counterfactual loss should compare actual output to the path that would have prevailed *without the particular policy intervention*, which is not necessarily the output-gap model's potential-output series.

Researchers should present both a transparent descriptive ratio and, separately, any claimed causal effect with its instrument, identifying assumptions and uncertainty. Short episodes, regime transitions and coincident fiscal changes demand especially cautious causal language.

## 9. Research route and related concepts

- [Ball (1994), *What Determines the Sacrifice Ratio?*](https://www.nber.org/books-and-chapters/monetary-policy/what-determines-sacrifice-ratio): empirical episode estimates, their determinants and inference limits; institutional record checked.
- [Phelps (1967)](https://doi.org/10.2307/2552025): inflation expectations and unemployment trade-offs.
- [Sargent (1982), *The Ends of Four Big Inflations*](https://www.nber.org/books-and-chapters/inflation-causes-and-effects/ends-four-big-inflations): changing policy regimes and inflation stabilization; not a source for the fabricated episode values.

See [Phillips acceleration](phillips-curve-acceleration.md), [natural unemployment](natural-rate-unemployment.md), [inflation bias](inflation-bias.md), [policy commitment](policy-commitment.md), and the [2006 Nobel chapter](../chapters/2006.md). No original episodes, potential-output series or causal estimates have been replicated here. **Status: substantive teaching revision, unreviewed.**
