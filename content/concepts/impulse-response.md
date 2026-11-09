---
slug: impulse-response
title: "Impulse-response functions: dynamic propagation and uncertainty"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2011]
---

# Impulse-response functions: dynamic propagation and uncertainty

## 1. The question an impulse response answers

An **impulse-response function (IRF)** maps a specified *identified disturbance* at date $t$ into model-predicted deviations of variables at $t+h$, holding other innovations fixed in the model. It can depict the speed, sign, persistence and cumulative magnitude of transmission. It is not automatically a causal policy effect: a reduced-form innovation's economic label requires separate identification. Sims (1980) popularized VAR-based dynamic analysis; later work, including Jordà's (2005) local projections, developed alternative estimators with different robustness properties.

Let a stable VAR(1) around steady mean $\bar y$ satisfy

$$
y_t-\bar y=A(y_{t-1}-\bar y)+B\varepsilon_t,\qquad E\varepsilon_t\varepsilon_t'=I.
$$

A unit structural shock $\varepsilon_{j,t}=1$ with all other shocks set to zero produces the vector

$$
\operatorname{IRF}_j(h)=A^hBe_j,\qquad h=0,1,2,\ldots.
$$

The formula follows by successive substitution: at impact $Be_j$, at horizon one $ABe_j$, then $A(ABe_j)$, etc. For a VAR($p$), use the companion matrix or recursively compute $\Psi_0=I$ and $\Psi_h=\sum_{\ell=1}^{\min(p,h)}A_\ell\Psi_{h-\ell}$; the structural response is $\Psi_h B e_j$. Stability controls eventual decay, not the sign at intermediate horizons.

## 2. Three meanings of “one-unit shock”

A *structural-standard-deviation* shock uses a normalized $E[\varepsilon_j^2]=1$ and the fitted impact scale in $B$. A *unit instrument change* uses an externally recorded proxy and needs a conversion between proxy units and the underlying shock. A *one-percentage-point interest-rate shock* rescales an IRF by the estimated initial rate response; this is undefined or unstable if that initial response is near zero. Normalizing an output shock to one unit and then comparing absolute effects with an interest-rate-normalized study is not meaningful unless scales and units match.

Responses may be pointwise or cumulative. For growth rate responses, the cumulative sum of changes approximates a log **level** effect when the variable is log-differenced. If the original variable is a log level, cumulatively summing its responses again double-counts. For inflation responses in quarterly percentage points, a sum has the interpretation of accumulated (approximate) price-level change, under consistent annualization conventions.

## 3. Worked two-variable propagation

Use the synthetic example shared with [structural VARs](structural-vars.md):

$$
A=\begin{bmatrix}.5&0\\.2&.4\end{bmatrix},\quad B=\begin{bmatrix}1&0\\.3&1\end{bmatrix}.
$$

For the first identified shock, $\operatorname{IRF}_1(0)=(1,.3)'$, $\operatorname{IRF}_1(1)=(.5,.32)'$, and $\operatorname{IRF}_1(2)=(.25,.228)'$. The impact response of the second variable is positive, grows slightly at horizon one, then shrinks: a model can display delayed peaks even with decaying eigenvalues. For shock 2, the first variable never responds and the second response follows $1,.4,.16,.064,\ldots$. These values describe an **assumed** structural labeling, not evidence that monetary tightening raises an actual price index.

The cumulative first-variable response to shock 1 as $H\to\infty$ is

$$
\sum_{h=0}^\infty e_1'A^hBe_1=e_1'(I-A)^{-1}Be_1=\frac{1}{1-.5}=2.
$$

A permanent change in the mean or feedback rule is not this one-time impulse. The analogous full second-variable sum is $[(I-A)^{-1}Be_1]_2=(.2\cdot2+.3)/(.6)=7/6\approx1.1667$. This long-run multiplier refers to the **sum of transient deviations**, not the limiting response itself, which is zero.

## 4. Local projections versus VAR iteration

Jordà (2005) proposes estimating, for each horizon $h$,

$$
y_{t+h}=\alpha_h+\beta_h s_t+\Gamma_h'Z_{t-1}+v_{t+h,h},
$$

where $s_t$ is a credible shock measure and $Z$ denotes predetermined controls. Then $\beta_h$ estimates a horizon-specific response subject to exogeneity and specification conditions. This avoids deriving all horizons through repeated powers of a fitted VAR matrix, but horizons overlap, errors are serially correlated, and the shock measure may still be endogenous. For $h>0$ inference generally needs appropriate time-series/serial-correlation treatment; local projections do not automatically cure invalid identification. The tradeoff may favor smooth efficient VAR responses when the dynamic system is correctly specified and more flexible local projections when it is not.

## 5. Uncertainty and failure modes

A plot without confidence or credible bands is incomplete. IRF uncertainty combines uncertainty about lag coefficients, impact identification, shock normalization, model selection, data revisions and often structural breaks. Pointwise 95% intervals at each $h$ do **not** form a joint 95% band over all horizons. Bootstrap procedures should resample and re-estimate the full identification, including any rotation or external-instrument first stage. Weak external instruments can make standard Gaussian intervals misleading.

Shock anticipation also matters. A central bank's announced future action can alter asset prices before the action date, so a shock assigned at implementation may have a negative-horizon response; the econometrician's measured surprise need not coincide with the economic news. Nonlinear responses depend on the initial state; average linear IRFs can conceal larger effects during recessions or near the effective lower bound. Local projections with state interactions can investigate this, but require enough observations in each state.

### A mini-replication protocol

To replicate an empirical IRF, first reconstruct the underlying series and units, including whether inflation is a log change, a level change, a seasonally adjusted annualized rate or a year-over-year measure. Verify lag selection and sample start; stability checks should precede interpreting large-horizon responses. Then recover the shock column from the *same* identification scheme as the paper, compute impact at $h=0$, and propagate it through the estimated transition law. Plot both point estimates and appropriate uncertainty bands. Record whether intervals are percentile-bootstrap, bias-corrected, Bayesian credible or asymptotic, and whether they are pointwise or joint.

**Forecast versus causal interpretation:** a standard VAR can predict how inflation correlates with today's rate innovation without identifying the effect of a deliberate rate increase. Even a valid one-time structural disturbance is not automatically informative about systematically higher rates in future meetings; forward-looking households might anticipate the new rule. In a local projection, conditioning on post-shock mediators can block part of the mechanism, while omitting valid predetermined state variables can confound the response. These are design choices, not innocuous regression conveniences.

**Shock scaling sensitivity:** if an externally instrumented policy shock is normalized to a one-percentage-point interest-rate impact, report the raw impact estimate and its uncertainty. A small, imprecise denominator can yield highly uncertain normalized paths even if the numerator is well estimated. Model comparisons should align shock definitions, horizons, cumulative versus level responses, and timing before debating whether one impulse response “disagrees” with another.

## 6. Exercises and complete answers

**A.** Calculate the second-variable response to shock 1 at $h=3$. **Answer:** use $A(.25,.228)'=(.125,.2\cdot.25+.4\cdot.228)'=(.125,.1412)'$.

**B.** Calculate the cumulative first-variable response through $h=2$ and compare with the infinite sum. **Answer:** $1+.5+.25=1.75$, versus $2$ in the stable infinite-horizon limit.

**C.** A study reports an impact effect of $0.4$ percentage points in the policy rate for a one-standard-deviation shock. What multiplies all reported IRFs to re-express them for a one-percentage-point impact? **Answer:** $1/0.4=2.5$, provided linearity and a reliably nonzero impact estimate. This rescaling does not improve the causal identification.

## 7. Sources and connections

**Foundations:** [Sims (1980)](https://doi.org/10.2307/1912017); [Jordà (2005)](https://doi.org/10.1257/0002828053828518). **Critical survey:** [Stock and Watson (2001)](https://doi.org/10.1257/jep.15.4.101). **Related:** [identification](structural-shock-identification.md), [forecast-error decomposition](forecast-error-variance-decomposition.md), [policy regimes](policy-regime.md), [2011 chapter](../chapters/2011.md).

**Provenance:** illustrative matrices are constructed and their numbers checked offline. No real-world IRFs are estimated in this article. Definitive original-paper proof checks and independent empirical replication are pending.
