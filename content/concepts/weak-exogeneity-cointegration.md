---
slug: weak-exogeneity-cointegration
title: "Weak exogeneity in cointegrated systems: which equations contain long-run information?"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011, 2013]
---

# Weak exogeneity in cointegrated systems: which equations contain long-run information?

**Definition.** Weak exogeneity is a property relative to parameters of interest. In a cointegrated system, a variable can be weakly exogenous for the long-run cointegration parameters if its dynamic equation contains no adjustment to the relevant equilibrium error, under an appropriate likelihood factorization and maintained restrictions. That is much narrower than structural exogeneity, strict exogeneity, or the claim that policy can change the variable without general-equilibrium responses.

## 1. Write the system before making claims

For a bivariate $I(1)$ process $z_t=(y_t,x_t)'$, assume one stationary equilibrium error $e_t=\beta'z_t=y_t-\theta x_t$. A simple VECM takes the form

$$
\begin{pmatrix}\Delta y_t\\\Delta x_t\end{pmatrix}=
\begin{pmatrix}\alpha_y\\\alpha_x\end{pmatrix}(y_{t-1}-\theta x_{t-1})+\Gamma\Delta z_{t-1}+u_t.
$$

A zero restriction $\alpha_x=0$ says $x$ does not respond *through the modeled lagged disequilibrium term* when its other regressors are held fixed. Under the standard parameterization and suitable assumptions, this supports weak exogeneity of $x$ for $\theta$ and the cointegrating space, permitting conditional inference focused on the $y$ equation. But it does not prohibit $x$ responding to $\Delta y_{t-1}$ through $\Gamma$, or reacting to correlated contemporaneous shocks. Therefore $x$ may still be Granger-predictable and contemporaneously endogenous in other senses.

## 2. A worked economic adjustment system

Use a synthetic long-run relation $y_t=2x_t$, and set $\alpha_y=-0.4$, $\alpha_x=0$. If the preceding gap is $y_{t-1}-2x_{t-1}=3$, the error-correction contribution to expected $\Delta y_t$ is $-1.2$, whereas its direct contribution to expected $\Delta x_t$ is zero. If $\Gamma=0$ and there are no new innovations, the new gap is $3-1.2=1.8$. A second date gives contribution $-0.72$ and gap $1.08$. These numbers show a system in which $y$ bears the adjustment to a stable long-run relation.

Now change $\alpha_x$ to $+0.1$ while retaining $\alpha_y=-0.4$. The error gap changes according to $e_t=e_{t-1}+\Delta y_t-2\Delta x_t$, so its deterministic contribution becomes $(-0.4-2(0.1))e_{t-1}=-0.6e_{t-1}$. With an initial gap of 3, it falls to 1.2. Both variables now adjust through the error-correction term. The sign of $\alpha_x$ should be interpreted together with the cointegrating coefficients: increasing $x$ decreases $y-2x$.

## 3. Distinguish three meanings of exogeneity

**Weak exogeneity** concerns valid inference about selected parameters, often the cointegration vector. **Strong exogeneity** adds predictive noncausality restrictions needed for certain conditional forecasting uses. **Super exogeneity** adds invariance of the conditional parameters to changes in the marginal process, an especially demanding property relevant for policy-regime counterfactuals. These distinctions are central to the Lucas critique: parameters may be estimable from an observational likelihood while changing when the policymaker alters the environment.

A weak-exogeneity test that fails to reject $\alpha_x=0$ does not establish the stronger properties. Predictive Granger-noncausality might fail if lagged $\Delta y$ appears in the $x$ equation. Policy super-exogeneity can fail if expectations respond to regime changes. A causally effective instrument must meet exclusion and relevance conditions that cannot be certified by a zero loading alone.

## 4. Hypothesis testing under rank uncertainty

In a properly specified VECM with rank $r$, the null that a row of $\alpha$ is zero may be tested using likelihood-ratio, Wald or related procedures when their applicable asymptotic theory holds. But treating estimated rank and cointegrating vectors as known may underestimate uncertainty. The data can support different ranks under alternative lag lengths, deterministic terms or breaks. First describe how rank was selected, then state the restrictions being tested and the corresponding null distribution.

The conditional and marginal likelihood components are connected through nuisance parameters and possible cross-equation innovation covariance. A valid factorization is not automatic just because two regressions can be fitted separately. If the objective is to estimate $\theta$, inspect whether the marginal model's parameters vary independently of the conditional long-run parameters under the maintained statistical specification. A full likelihood argument may be needed; treating a small estimated $\widehat\alpha_x$ as proof of exogeneity is too weak.

## 5. Measurement and economic failure cases

Suppose $x$ is a world commodity price and $y$ a small country's domestic price. It may be plausible that the world price does not adjust to a domestic pricing gap. The weak-exogeneity restriction is then a testable reduced-form implication of the small-country story. But exchange controls, commodity-market feedback or a major domestic producer can defeat it. Moreover, a domestic tax on commodities could change how domestic prices respond, making the conditional coefficients regime dependent even if the world price remains effectively outside local control.

Structural breaks in price index construction, deflation, changing sampling frequency, unit conversions and common seasonal patterns also matter. A shared stochastic trend can be spurious if one series is misclassified as $I(1)$ or if both respond to an omitted change in the unit of measurement. Document whether observed variables are levels or logs and whether deterministic components enter the cointegration space or the short-run system.

## 6. Second case: a counterexample to strong exogeneity

Assume $\alpha_x=0$ but $\Delta x_t=0.5\Delta y_{t-1}+\eta_t$. Then the marginal change in $x$ depends on lagged changes in $y$, even though the direct equilibrium-error adjustment loading is zero. Weak exogeneity for a specified long-run parameter may hold under suitable assumptions, but the predictive noncausality component of strong exogeneity fails. It is incorrect to infer that future changes in $x$ are unforecastable from the history of $y$.

A credible empirical study should report the fitted $\alpha$, its uncertainty, short-run cross-lags, residual covariance, rank diagnostics, stability across regimes and forecasting implications. Ask whether the exogeneity claim is about long-run-parameter inference, future predictive conditioning, or policy interventions; each requires a different argument. The nomenclature must not substitute for the maintained independence restrictions.

## 7. Solved exercises

**A.** If $e_{t-1}=4$, $\alpha_y=-0.25$ and $\alpha_x=0$, find the correction contribution to $\Delta y$ and $\Delta x$. **Solution:** $-1$ and $0$, respectively.

**B.** If $\beta=(1,-2)'$, $\alpha=(-0.4,0.1)'$, and the previous error is 3, find the new gap with no other terms. **Solution:** $3+[(-0.4)-2(0.1)]3=1.2$.

**C.** Does a zero row in $\alpha$ imply that a tax intervention on $x$ leaves $\beta$ invariant? **Solution:** No. It is a reduced-form restriction relevant to particular likelihood inference; policy invariance needs a separate structural argument and evidence.

## Estimating a conditional system: a precise practical distinction

If a system has one cointegrating vector and the hypothesized conditioning variable $x$ is weakly exogenous for its parameters, researchers can sometimes concentrate on a conditional equation for $\Delta y$ without losing relevant likelihood information about $\theta$. This is an efficiency statement conditional on model structure, not permission to discard the marginal model from all diagnostic work. One still needs to assess whether $x$ contains a unit root, whether short-run dynamics are adequately specified and whether the cointegration rank is stable.

Suppose $\alpha_x$ is estimated as $0.01$ with a standard error of $0.08$. A conventional t-ratio is $0.125$, providing little evidence against zero under its maintained approximation. It does **not** establish the true coefficient equals zero, nor does it test invariance of $\theta$ under monetary policy changes. If the standard error were $0.005$, the same coefficient would give a ratio of 2 and lead to a very different finite-sample inference. Good documentation includes both the point estimate and uncertainty, not the verbal statement “no adjustment.”

For a broader policy exercise, ask whether the marginal data process changes when policy changes and whether the conditional parameters remain stable after that change. Failure of this regime-invariance property can undermine structural forecasts even if the conditional ECM estimates its historical long-run relation precisely. Distinguish weak exogeneity of regressors for long-run inference from exogeneity of shocks for a counterfactual intervention.

## Source trail and cross-references

[Engle, Hendry and Richard (1983)](https://doi.org/10.2307/1911990) distinguish exogeneity concepts; [Johansen (1992)](https://doi.org/10.1016/0304-4076(92)90019-N) studies efficient cointegration estimation in partial systems. [Engle and Granger (1987)](https://doi.org/10.2307/1913236) establish the error-correction framework. See [error-correction models](error-correction-model.md), [cointegration rank](cointegration-rank.md), [policy invariance](policy-invariance.md), and the [2003 chapter](../chapters/2003.md). Examples are deliberately constructed. Full parameter-by-parameter exogeneity theory and any empirical case would need independent specialist verification.
