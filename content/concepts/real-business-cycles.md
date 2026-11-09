---
slug: real-business-cycles
title: "Real business-cycle models: technology, optimization and propagation"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2004]
---

# Real business-cycle models: technology, optimization and propagation

## 1. Central idea and attribution

**Real business-cycle (RBC)** models explain aggregate fluctuations through the equilibrium responses of optimizing households and firms to changes in productivity, preferences, labor supply, investment opportunities and other *real* disturbances. The foundational quantitative tradition is associated with Finn Kydland and Edward Prescott's 1982 time-to-build model and Prescott's 1986 methodological discussion. The claim is not that money, financial crises or demand never matter; rather, a specific RBC baseline abstracts from certain nominal frictions to quantify how far real mechanisms can go.

A model typically contains a representative household with consumption–leisure preferences, competitive firms with a production technology, a resource constraint, capital accumulation and an exogenous stochastic productivity process. Competitive equilibrium under special completeness and convexity conditions may coincide with the solution of a planner's problem. That equivalence does not imply recessions are harmless or optimal in an economy with frictions absent from the model.

## 2. A compact equilibrium economy

Let output be produced by Cobb–Douglas technology

$$
Y_t=A_tK_t^\alpha N_t^{1-\alpha},\qquad 0<\alpha<1.
$$

Capital evolves according to

$$
K_{t+1}=(1-\delta)K_t+I_t,\qquad C_t+I_t=Y_t,
$$

where $A_t$ is total factor productivity, $N_t$ work hours, $\delta$ depreciation and $I_t$ investment. Assume a household maximizes $E_0\sum_{t=0}^\infty\beta^t[\log C_t-\chi N_t^{1+\varphi}/(1+\varphi)]$, with $0<\beta<1$, $\varphi>0$ and positive interior choices.

With complete markets and competitive factor prices, the planner formulation yields the intratemporal condition

$$
\chi N_t^{\varphi}=\frac{(1-\alpha)Y_t/N_t}{C_t}
$$

and the Euler equation

$$
\frac1{C_t}=\beta E_t\left[\frac1{C_{t+1}}\left(\alpha\frac{Y_{t+1}}{K_{t+1}}+1-\delta\right)\right].
$$

The labor condition equates marginal disutility of hours to marginal utility of consumption times the marginal product of labor. The Euler equation equates the cost of postponing one unit of consumption with its expected discounted return from capital. Neither condition alone closes the model: the resource constraint, shock process, initial capital and transversality restrictions are also needed.

## 3. Steady-state calculations

In a deterministic steady state with constant $C,K,N$, the Euler equation becomes

$$
1=\beta\left(\alpha Y/K+1-\delta\right),\quad
K/Y=\frac{\alpha}{\beta^{-1}-1+\delta}.
$$

With annual $\alpha=.36$, $\beta=.96$ and $\delta=.08$, $\beta^{-1}-1+\delta=0.121666\ldots$, so $K/Y\approx2.959$. To interpret this as an *annual* ratio, all rates and production periods must use compatible units. If the model is quarterly, quarterly discounting and depreciation are required.

At a steady state, investment equals depreciation, $I=\delta K$; thus $I/Y=\delta(K/Y)$. With the illustrative parameters, $I/Y\approx.2367$ and $C/Y\approx.7633$. These values arise from the specified model, not from a calibration to any particular country.

## 4. A productivity shock and propagation

Log-linearizing production around steady state yields approximately

$$
\hat y_t=\hat a_t+\alpha\hat k_t+(1-\alpha)\hat n_t,
$$

where hats denote log deviations. On impact, capital is predetermined, so a 1% productivity increase with unchanged hours raises output by about 1%. Equilibrium hours may respond because higher wages create substitution and wealth effects; the sign and magnitude depend on preferences and the shock's persistence. Investment may increase as agents expect higher future capital returns, propagating the shock through accumulated capital.

A common shock specification is $\log A_t=\rho\log A_{t-1}+\varepsilon_t$. With $\rho=.8$, an innovation of .01 in log productivity produces an expected next-period deviation .008 and two-period deviation .0064 in the absence of further shocks. Actual hours, output and investment responses require solving the coupled equilibrium system; mechanically inserting the productivity persistence into output would ignore labor and capital dynamics.

Kydland–Prescott's original quantitative contribution also included time to build productive capital, which changes investment and propagation. A one-period capital law here is only a tractable baseline, not a full reconstruction of their 1982 model.

## 5. Calibration, moments and identification

RBC research often chooses preference and technology parameters from long-run studies, micro evidence or steady-state restrictions, then asks whether simulated model series resemble empirical business-cycle moments—output and hours volatility, investment cyclicality, persistence and lead–lag correlations. This approach is sometimes called *calibration*. It differs from proving that productivity shocks caused a historical recession. Matching a small set of moments does not uniquely identify the structural shocks or exclude competing monetary and financial explanations.

Total factor productivity is often measured as a Solow residual, $\hat a=\hat y-\alpha\hat k-(1-\alpha)\hat n$. That residual can include utilization changes, labor hoarding, quality adjustments, markups and measurement error. Treating every residual movement as an exogenous technological innovation is a strong maintained assumption. The famous critique asks whether the implied technology shocks are plausible and whether the model explains unemployment, monetary comovement and labor-market dynamics adequately.

## 6. Welfare and policy scope

An RBC equilibrium under complete markets, flexible prices and no externalities has different policy implications from an economy with sticky wages, liquidity constraints, bankruptcies or search frictions. The welfare theorem that may justify efficient allocation is conditional on the idealized market environment. Financial crises and social insurance cannot be evaluated simply by extrapolating that baseline. Many modern DSGE models retain the intertemporal core while adding nominal price rigidity, incomplete markets, credit frictions and policy feedback.

RBC models remain useful as explicit accounting laboratories: they force researchers to state the shock source, preference assumptions and equilibrium restrictions. They are less useful when their simplifications are treated as observations about actual labor-market involuntariness or policy effectiveness. A careful presentation reports which moments fit, which do not, and how the results change under alternative shock persistence and labor-supply elasticities.

## 7. Exercises with complete solutions

**A. Output accounting.** With $\alpha=.4$, a 2% productivity increase, 1% higher capital and unchanged hours, approximate the output change. **Solution:** $2+.4(1)=2.4\%$ in the log-linear approximation.

**B. Steady-state capital.** With $\alpha=.3$, $\beta=.95$, and $\delta=.1$, find $K/Y$. **Solution:** $0.3/(1/.95-1+.1)\approx1.9655$.

**C. Technology persistence.** If a productivity shock is .02 and $\rho=.5$, what is its expected two-period deviation? **Solution:** $.5^2(.02)=.005$.

**D. Identification.** A calibrated model matches output volatility. Does it prove the productivity shock explains output recessions? **Solution:** No; alternative shock processes and frictions can match the same moment, and measured TFP may not be exogenous.

## 8. Separating technology from observed productivity

Growth accounting rearranges the Cobb–Douglas production function as

$$
\Delta\log A_t=\Delta\log Y_t-\alpha\Delta\log K_t-(1-\alpha)\Delta\log N_t.
$$

For $\alpha=.36$, output growth 3%, capital growth 2% and hours growth 1%, the implied measured productivity residual is $3-.36(2)-.64(1)=1.64$ percentage points under the log approximation. The residual is not a directly observed innovation in engineering knowledge. It may also reflect changes in utilization, hours quality, factor shares, markups and data revisions.

The calibration task therefore has two levels. First check whether the *measurement equation* for productivity is reliable; second ask whether identified exogenous disturbances in that object propagate through equilibrium sufficiently to match observed output and labor fluctuations. Without the first step, the model may generate an apparently successful simulation by treating endogenous utilization changes as technology shocks. With the first step but without identification, a good moment match remains compatible with multiple shock narratives.

RBC methods are best understood as an explicit baseline whose failures can motivate additional frictions or different shocks. Structural models with sticky prices retain the same consumption Euler equation and capital accumulation logic while altering price-setting and financial constraints; they are not categorically unrelated to RBC analysis.

## 9. Sources and connected research

- [Kydland and Prescott (1982), *Time to Build and Aggregate Fluctuations*](https://doi.org/10.2307/1913386): foundational quantitative equilibrium business-cycle paper; journal metadata verified.
- [Prescott (1986), *Theory Ahead of Business Cycle Measurement*](https://www.minneapolisfed.org/research/staff-reports/theory-ahead-of-business-cycle-measurement): official central-bank research publication and calibration argument.
- [Summers (1986), *Some Skeptical Observations on Real Business Cycle Theory*](https://www.minneapolisfed.org/research/qr/qr1043.pdf): critical alternative perspective from the same research debate.

Read [business-cycle moments](business-cycle-moments.md), [time to build](time-to-build.md), [calibrated DSGE](calibrated-dsge.md), [Solow residual](solow-residual.md), and the [2004 Nobel chapter](../chapters/2004.md). The model and all numeric values are synthetic educational calculations; no original simulation or empirical shock decomposition is reproduced. **Status: substantive teaching revision, unreviewed.**
