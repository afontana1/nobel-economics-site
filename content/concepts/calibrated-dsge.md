---
slug: calibrated-dsge
title: "Calibrated DSGE: equilibrium restrictions, dynamic solutions, and model evaluation"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2004, 2026]
---

# Calibrated DSGE: equilibrium restrictions, dynamic solutions, and model evaluation

## 1. What calibration attempts

A **dynamic stochastic general equilibrium (DSGE)** model describes intertemporal decisions by households and firms, market clearing, and stochastic disturbances in one internally consistent system. **Calibration** chooses some parameters using direct measurements, microeconomic estimates, or target moments and then evaluates implications for outcomes not used to set those parameters. It differs from full likelihood or Bayesian estimation, though many projects combine the approaches. Kydland and Prescott's real-business-cycle research emphasized calibrated quantitative general equilibrium; later New Keynesian DSGE models introduced nominal rigidity, monetary rules and richer shocks. Smets and Wouters (2007), for example, used Bayesian likelihood estimation rather than mere manual calibration, so it would be wrong to describe their fitted model as a simple calibrated RBC exercise.

An internally coherent model is not necessarily empirically correct. Many combinations of shocks and frictions can generate similar business-cycle moments. A credible exercise separates **identification targets**, **unmatched evaluation moments**, **policy invariance assumptions**, and **uncertainty about parameter choice**.

## 2. A small equilibrium economy

Consider a representative household choosing consumption $c_t$, capital $k_{t+1}$ and hours $n_t$ to maximize

$$
E_0\sum_{t=0}^\infty\beta^t\left[\log c_t-\chi\frac{n_t^{1+\varphi}}{1+\varphi}\right]
$$

subject to $c_t+k_{t+1}=(1-\delta)k_t+z_tk_t^\alpha n_t^{1-\alpha}$, with $0<\beta<1$, $0<\alpha<1$, $\delta\in(0,1)$ and positive consumption, capital and technology. Competitive factor markets and household optimization imply the intertemporal Euler condition

$$
\frac{1}{c_t}=\beta E_t\left[\frac{1}{c_{t+1}}\left(\alpha z_{t+1}k_{t+1}^{\alpha-1}n_{t+1}^{1-\alpha}+1-\delta\right)\right],
$$

and the intratemporal labor condition

$$
\chi n_t^\varphi=\frac{(1-\alpha)z_t k_t^\alpha n_t^{-\alpha}}{c_t}.
$$

These equations are derived by equating the marginal utility cost of giving up current consumption to the discounted expected return from an extra unit of capital and equating the disutility of an extra hour to the wage's consumption value. They depend on the assumed household preferences, competitive prices, information structure and absence of binding borrowing constraints. A nonlinear model must also specify the stochastic technology process, often $\log z_t=\rho\log z_{t-1}+\eta_t$ with $|\rho|<1$ and shocks $\eta_t$.

## 3. Steady-state derivation and calibration

Normalize deterministic technology and hours to one to isolate the capital-output relation. In a nonstochastic steady state with constant consumption, the Euler equation implies

$$
1=\beta(\alpha k^{\alpha-1}+1-\delta),\qquad
\frac{k}{y}=\frac{\alpha}{\beta^{-1}-1+\delta}.
$$

Take quarterly $\beta=0.99$, $\alpha=0.33$, and $\delta=0.025$. Then $\beta^{-1}-1+\delta\approx0.0351010$ and $k/y\approx9.4014$ quarters of output. The gross return is $1/\beta\approx1.010101$ per quarter; the steady-state net marginal product of capital is $\beta^{-1}-1+\delta\approx3.5101\%$ per quarter. This is an **illustrative internally consistent parameterization**, not a fitted national-account series. Converting capital-to-quarterly-output into capital-to-annual-output approximately divides the ratio by four if annual output equals four times quarterly flow and capital is an end-of-period stock.

The stationary capital resource relation yields $c=y-\delta k$. With $k/y\approx9.4014$, $c/y=1-0.025\cdot9.4014\approx0.7650$. For hours normalized to one, choose $\chi$ to satisfy the labor first-order condition, rather than pretending that the normalization identifies preferences. An arbitrary $n=1$ is not economically free once disutility and wages are fixed. After setting targets such as $k/y$, estimated hours and depreciation, inspect labor-supply, investment-volatility and output-persistence moments *not* used to choose parameters.

## 4. Computing a dynamic solution

After finding a steady state, a common first-order perturbation expresses deviations from it as a linear rational-expectations system:

$$
F E_t x_{t+1}=Gx_t+H\eta_t,\qquad \eta_t=R\eta_{t-1}+\epsilon_t.
$$

A solution may take $x_t=Px_{t-1}+Q\epsilon_t$ for stable determinacy conditions, but existence and uniqueness depend on the number of unstable eigenvalues relative to forward-looking variables. Ignoring these conditions can produce explosive or nonunique paths. Linear approximations neglect risk corrections that enter at higher order; near occasionally binding constraints, smooth perturbation can be especially misleading. Simulation requires a burn-in, shock-generating process, initial conditions and enough replications to quantify Monte Carlo sampling error.

A calibrated model can then generate autocorrelations, relative volatilities, investment/output comovement, hours and productivity covariance, and cross-country correlations. Comparing only output volatility when output volatility was itself a calibration target is not a convincing external validation. Check sensitivity to the detrending filter, sample period and measurement definitions; total factor productivity residuals may embed changes in utilization, markups and measurement error rather than exogenous technology shocks alone.

## 5. Quantitative and policy limitations

The **Lucas critique** motivates stable structural parameters for policy analysis, but declaring preferences and technology structural does not prove invariance to an intervention. Institutional constraints, financial frictions, expectations formation, market structure and heterogeneity can change with policy. An RBC model that explains comovement through technology shocks should not be treated as proving that recessions are efficient. New Keynesian extensions add monopolistic competition, price stickiness and monetary rules, which change both propagation and possible welfare consequences. Bayesian estimation imposes priors and a likelihood, and resulting parameter estimates can still be weakly identified.

A model should be stress-tested against alternative shock processes, policy-regime transitions, external validation moments, forecast failures and parameter uncertainty. Distributional heterogeneity, incomplete markets and occasionally binding constraints can be decisive even if aggregate moments appear well matched.

### Which parameters are truly learned?

Calibration creates an inverse problem: moments $m(\theta)$ are mapped from parameter vector $\theta$ into simulated data summaries. For local identification, the moment Jacobian $D=\partial m(\theta)/\partial\theta'$ needs sufficient rank to distinguish parameters. If two parameters affect the selected moment almost identically, infinitely many combinations may fit that target. For example, the steady-state $k/y$ equation depends jointly on $\alpha$, $\beta$ and $\delta$. Fixing any two externally allows the third to be backed out; targeting the ratio alone does **not** identify all three.

Researchers can measure the sensitivity of moment matches to small parameter perturbations, compare alternative calibrations and compute robust simulations. For a fixed $\alpha=.33$ and $\delta=.025$, decreasing $\beta$ from $.99$ to $.98$ lowers the implied $k/y$ from about $9.40$ to $0.33/(1/.98-1+.025)\approx7.27$. A high capital share can compensate for an altered discount factor, potentially yielding observationally similar averages while implying different dynamic responses. Moment-matching uncertainty should be reported even if the point calibration is presented as a transparent benchmark.

### Counterfactual welfare is a different task

An RBC calibration may reasonably reproduce quarterly variance ratios but provide an implausible welfare analysis if the underlying labor disutility, incomplete-insurance risk or market distortions are misspecified. Welfare requires the household's objective, transition dynamics and allocation under each alternative, evaluated with common units and consistent treatment of initial conditions. Policy-regime changes may alter decision rules and private expectations. Unless these are solved afresh, simply applying an estimated output regression coefficient to a proposed reform is not a DSGE welfare comparison.

## 6. Assessment and worked answers

**A.** With $\alpha=0.30$, $\beta=0.98$, $\delta=0.02$, find steady-state $k/y$. **Answer:** $\alpha/(1/\beta-1+\delta)=0.30/(0.0204082+0.02)\approx7.4242$ units of period output.

**B.** If the steady-state capital/output ratio is 8 and $\delta=.025$, what fraction of output is left for consumption in this simple closed economy? **Answer:** $c/y=1-\delta(k/y)=1-.2=.8$, provided no government or other resource uses.

**C.** Why is fitting the volatility of output and then announcing that the model “predicts” output volatility weak validation? **Answer:** it was used to select parameters; evaluate genuinely withheld moments, data windows or forecasts.

## 7. Sources and interconnections

[Kydland and Prescott (1982), original article copy via Minneapolis Fed](https://www.minneapolisfed.org/~/media/files/research/prescott/papers/timetobuild.pdf) describes time-to-build capital and cyclical moment matching. [Smets and Wouters (2007)](https://doi.org/10.1257/aer.97.3.586) is a later estimated New Keynesian DSGE study. [Christiano, Eichenbaum and Evans (2005)](https://doi.org/10.1086/426038) models monetary transmission with nominal frictions. Cross-links: [2004 prize chapter](../chapters/2004.md), [real business cycles](real-business-cycles.md), [time to build](time-to-build.md), [business-cycle moments](business-cycle-moments.md), [policy invariance](policy-invariance.md), [MLE](maximum-likelihood.md).

**Status:** derivations are for a deliberately simplified economy. Parameter arithmetic is independently checked; no Kydland–Prescott or Smets–Wouters dataset has been reproduced here. This manuscript is not peer-reviewed.
