---
slug: growth-accounting
title: "Growth accounting: input contributions and productivity residuals"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2004, 2018]
---

# Growth accounting: input contributions and productivity residuals

## Definition and analytical purpose

**Growth accounting** decomposes measured output growth into portions associated with measured growth of factor inputs and a remaining term interpreted as growth in total factor productivity (TFP) under explicit production assumptions. It is primarily an **accounting decomposition**, not a causal experiment. A large TFP residual need not mean that scientific inventions alone caused an economy to grow. Input quality, unmeasured capital, market power, utilization, sector composition and statistical revisions can all appear in the residual.

Solow's 1957 analysis popularized an empirical decomposition using aggregate production functions and factor shares. Subsequent national-accounting systems and productivity researchers developed more elaborate measurement methods. The 1987 Nobel Prize (outside this library’s 1992–2026 chapter range) discusses the long-run growth contribution, the [2004 chapter](../chapters/2004.md) connects productivity movements to macroeconomic modeling, and the [2018 chapter](../chapters/2018.md) discusses the economics of innovation. The broader [stock of knowledge](stock-of-knowledge.md) concept is distinct from statistical productivity. The closely related [Solow residual](solow-residual.md) is the calculated remainder, whereas growth accounting is the broader method of defining and allocating measured contributions.

## Deriving the Cobb–Douglas decomposition

Assume a differentiable production relation $Y=A K^\alpha L^{1-\alpha}$ with $Y,K,L,A>0$ and a constant elasticity parameter $0<\alpha<1$. Here $K$ should represent services from capital and $L$ effective labor input for a defensible application; simple physical stocks and worker counts are approximations. Taking logarithms,

$$
\ln Y=\ln A+\alpha\ln K+(1-\alpha)\ln L.
$$

Differentiate with respect to time to obtain the exact continuous-time identity under this functional specification:

$$
 g_Y=g_A+\alpha g_K+(1-\alpha)g_L.
$$

Rearrange to calculate the unobserved residual:

$$
 g_A=g_Y-\alpha g_K-(1-\alpha)g_L.
$$

The coefficients correspond to factor-output elasticities in the Cobb–Douglas production function. Under competitive factor pricing, constant returns and particular accounting conventions, observed factor income shares can proxy those elasticities. Without those conditions, mechanically substituting national income shares into a technological decomposition may be misleading. For a flexible production form, the more general Divisia-style formula weights time-varying factor growth rates by suitable elasticities; discrete indices often average factor shares across adjacent years.

## Solved example 1: a positive productivity remainder

Suppose output grows 3% per year, capital services grow 4%, effective labor grows 1%, and the capital elasticity is $\alpha=0.30$. The capital contribution is $0.30\times4=1.2$ percentage points. The labor contribution is $0.70\times1=0.7$ points. The computed productivity contribution is $3-1.2-0.7=1.1$ percentage points. These are growth-rate contributions, not shares of a fixed pie of inventions. If reported growth rates are ordinary discrete percentages, the arithmetic approximates a log-change calculation; for precision, a researcher should use consistent log growth and index-number formulas.

## Solved example 2: a smaller residual and a negative case

Let output growth be 2%, capital input growth 1%, labor input growth 2%, and $\alpha=0.40$. Then input contributions are 0.4 and 1.2 points, leaving $g_A=2-0.4-1.2=0.4$ points. Alternatively, if output grows only 1% while capital and labor grow 3% and 2%, respectively, the same weights imply $g_A=1-1.2-1.2=-1.4$ percentage points. A negative residual is possible even while all measured inputs and output rise. It may represent a genuine adverse efficiency shock, lower capacity utilization, mismeasured factor services, or a combination.

## Beyond physical labor counts

Measured hours are generally a better labor quantity than payroll headcount, but changes in education, training, experience and worker composition also matter. A labor-quality adjustment can prevent improved human capital from being misclassified as unexplained TFP. Capital services weight assets by the flow of productive services they provide rather than adding machine acquisition prices without adjustment. Software, research, organizational capital, inventories, land and energy inputs require careful treatment; omitted factors can enlarge the residual.

At the economy-wide level, comparing industries creates another issue: aggregate output may rise because labor moves from low-productivity to high-productivity sectors even if within-industry technologies are unchanged. Reallocation can be an important source of growth, but its measurement must be made explicit. Using firm revenue instead of physical quantities also mixes technological productivity with output prices, demand shocks and markups.

## Counterexample: utilization masquerades as technological progress

Imagine a factory with unchanged machines and unchanged worker hours. During a temporary demand surge, previously idle machines run at higher intensity and recorded output rises 8%. A simple growth-accounting decomposition with unchanged capital and labor measures the full 8% as a productivity residual. Yet no new machine design or organizational technique may have been invented. A more refined study would measure utilization and overtime intensity or model them explicitly. The example shows why calling all residual growth 'technology' is not justified.

Likewise, a statistical agency may capitalize software expenses that previously counted as intermediate costs. Measured capital, investment and output can change because of a classification revision, not a sudden technical discovery. Vintage consistency, price deflators and chain-weighted aggregation are central to credible longitudinal comparisons.

## Identification, inference and policy

Growth accounting can describe the proximate sources of measured growth and identify questions for further research. It cannot alone establish that education policy caused labor-quality growth or that tax reform caused TFP improvement. Policy interventions are often endogenous to economic conditions. A causal claim requires an additional design—such as credible variation in treatment, structural identification, or careful historical evidence—and checks of anticipation and confounding.

Distribution matters because factor shares may change over time and because productivity gains need not be passed proportionately to workers. A high residual can coexist with stagnant real wages for some occupations or declining employment in particular industries. Technological diffusion, managerial practices, market power and access to capital can all mediate how measured productivity translates into well-being. Sustainable welfare also depends on environmental damages omitted from market output.

## Research sources and claim boundaries

- [Solow (1957), *Technical Change and the Aggregate Production Function*](https://www.jstor.org/stable/1926047): foundational growth-accounting decomposition and aggregate production issues.
- [Solow (1956), *A Contribution to the Theory of Economic Growth*](https://doi.org/10.2307/1884513): the accumulation framework, distinct from a causal decomposition of data.
- [Hall and Jones (1999), *Why Do Some Countries Produce So Much More Output per Worker Than Others?*](https://doi.org/10.1162/003355399555954): cross-country development accounting and the challenge of interpreting productivity differences.

## Exercises with full explanations

**Exercise 1.** Compute $g_A$ given $g_Y=4\%$, $g_K=6\%$, $g_L=2\%$ and $\alpha=0.25$. **Solution:** $4-0.25(6)-0.75(2)=4-1.5-1.5=1$ percentage point.

**Exercise 2.** Capital share rises from 0.25 to 0.35. Is a fixed 0.25 weight necessarily appropriate for all subsequent years? **Solution:** no; changing elasticities or factor shares may require time-varying weights, and shares must be checked against market-power assumptions.

**Exercise 3.** Could a residual improvement arise without new inventions? **Solution:** yes; better utilization, reallocation, management, human-capital measurement or altered price deflators can all affect the calculated remainder.

## Editorial provenance

This is an **unreviewed teaching manuscript**. All growth rates are invented, and the arithmetic is an accounting illustration; empirical attribution requires validated data, index methods and independent causal analysis.
