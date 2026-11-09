---
slug: structural-shock-identification
title: "Structural-shock identification: what a macroeconomic “shock” means"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2011]
---

# Structural-shock identification: what a macroeconomic “shock” means

## 1. An innovation is not yet an intervention

Economists often say that an unexpected change in a policy rate, tax measure or output series is a *shock*. The phrase can conceal three different objects: (1) a **forecast error** relative to a specified information set, (2) a **structural disturbance** that drives a model with an economic interpretation, and (3) an **intervention** changing an institution's decision rule. Only under justified restrictions do these coincide. Structural-shock identification is the task of distinguishing mechanisms that produce observationally similar time-series correlations. Sims's VAR approach, Blanchard–Quah long-run restrictions, and the later external-instrument literature offer alternative identifying assumptions.

A reduced-form innovation $u_t$ is orthogonal to the chosen lagged regressors, but its components can be correlated. Write

$$
u_t=B\varepsilon_t,\qquad E[\varepsilon_t\varepsilon_t']=I,\qquad \Sigma_u=BB'.
$$

The covariance matrix contains $n(n+1)/2$ independent statistics; $B$ contains $n^2$ entries. For $n=2$, the covariance imposes three restrictions on four impact coefficients, leaving one rotation unresolved. For $n=3$, it leaves three. Choosing an orthogonal basis for shocks is therefore **an identifying decision**, even when software produces a numerical answer automatically.

## 2. Four families of restrictions

**Short-run zero restrictions.** Assume that, conditional on the model, output cannot respond within the period to a policy surprise but the rate can respond contemporaneously to output. A triangular $B$ supplies one zero for a two-variable model. Reverse ordering changes the assumption. When measurement intervals span months or quarters, instantaneous adjustment may invalidate a proposed zero even if it seems intuitively plausible at the scale of minutes.

**Long-run restrictions.** For a stationary VAR with $\Psi(1)=\sum_{h\ge0}\Psi_h$, demand disturbances might be constrained to have zero long-run effect on real activity:

$$
e_{\text{activity}}'\Psi(1) B e_{\text{demand}}=0.
$$

This is an economic hypothesis about permanent effects, not a property implied by stationarity alone. Blanchard and Quah (1989) used long-run restrictions to distinguish disturbances interpreted as demand and supply in output–unemployment dynamics; their labels rest on the maintained model. Small misspecifications in low-frequency dynamics can materially change the inferred permanent effects.

**Sign and inequality restrictions.** A monetary tightening might be required to raise a rate and lower output for selected horizons. These inequalities may admit many orthogonal rotations; report a set or a justified selection rule. Sign labels often require shock normalization, and the same sign pattern may arise from different mechanisms.

**External instruments.** Let $z_t$ be a proxy for $\varepsilon_{1t}$. The ideal conditions are $E[z_t\varepsilon_{1t}]\ne0$ and $E[z_t\varepsilon_{jt}]=0$ for $j\ne1$. Because $u_t=B\varepsilon_t$,

$$
\operatorname{Cov}(u_t,z_t)=B e_1\operatorname{Cov}(\varepsilon_{1t},z_t).
$$

Thus the covariance vector identifies the first column of $B$ **up to scale and sign**, if the exclusion restrictions hold. Extra normalization is needed for a one-standard-deviation or one-percentage-point shock. The news content of monetary announcements is a serious potential exclusion violation.

## 3. A worked identification comparison

Use the toy covariance from [structural VARs](structural-vars.md):

$$
\Sigma_u=\begin{bmatrix}1&0.3\\0.3&1.09\end{bmatrix},\quad
B=\begin{bmatrix}1&0\\0.3&1\end{bmatrix}.
$$

Suppose $\operatorname{Cov}(z_t,\varepsilon_{1t})=0.5$ and $\operatorname{Cov}(z_t,\varepsilon_{2t})=0$. Then $\operatorname{Cov}(u_t,z_t)=(0.5,0.15)'$, and the ratio of impact effects on variable 2 to variable 1 is $0.15/0.5=0.3$. This instrument identifies a **direction**, not the absolute amplitude. If the proxy also correlates $0.2$ with shock 2, the covariance becomes $(0.5,0.35)'$ and the ratio rises spuriously to $0.7$. A seemingly harmless informational component can more than double the inferred second-variable response.

Alternatively rotate $B$ by $Q$, a right-angle orthogonal matrix. The reduced covariance remains unchanged, but the purported “policy” column and its impulse response can change completely. Either the proxy or the recursive restriction must supply information that the covariance lacks.

## 4. Conditions and measurement

Identification requires clarity on the information filtration, shock normalization, and what policymakers knew when acting. The data analyst may observe a surprise relative to market forecasts, while the central bank privately sees a new forecast. In a forecast-revision model, market interest-rate surprises can bundle a pure policy surprise with an endogenous response to central-bank information. Event-time isolation helps but does not settle the exclusion restriction by itself.

**Invertibility/fundamentalness** is another boundary: if economic actors forecast an investment shock from private signals absent from the VAR, past and current observables need not recover that shock. Weak proxies yield unstable covariance ratios, and a strong first-stage diagnostic depends on estimation design. Mixed-frequency aggregation and revised historical data can distort timing. Researchers should show instrument–innovation relevance, sensitivity to windows, alternative information controls, overidentification where available, and identification-robust uncertainty sets.

## 5. Application and failures

Identification is useful for studying monetary shocks, fiscal surprises, commodity supply events, technology disturbances and external financing shocks. It does **not** by itself establish how a permanent policy rule affects welfare. The model's impulse response holds other identified disturbances and the environment fixed, whereas a new policy framework changes expectations, risk premia and possibly parameters. Extrapolating it invokes [policy invariance](policy-invariance.md), a separately contestable assumption. Structural and reduced-form labels should remain separate in figures and tables.

A historical example can be illuminating without proving causality: an increase in interest rates after unexpectedly strong activity is not prima facie exogenous tightening. The response may be endogenous stabilization, and incorrectly naming the innovation “policy tightening” reverses the relevant experiment. Similarly, a narrative tax series can combine expected future legislated tax changes with actual collections.

### A research-design decision tree

Identification should start with the **economic mechanism** rather than the estimator. If a plausible information delay is genuinely supported by market microstructure, a recursive zero may be defensible. If a credible long-run neutrality restriction is central to the theory, check whether the relevant series are stationary or cointegrated and how sensitive the long-run multipliers are to persistence estimates. If the theory implies only a direction, sign restrictions may honestly deliver a set rather than a point. If an institutional event provides an outside measurement, test the proxy's relevance and scrutinize all possible contemporaneous news.

One practical report can have a “maintained restriction → implied identifying equation → falsifying evidence → remaining uncertainty” table. For example, the maintained external-instrument restriction $E[z\varepsilon_2]=0$ implies that the observed proxy covariance vector is proportional to the target shock column. It can be challenged by separately measuring the other announcement's informational content. Because the target shock itself is latent, many exclusion restrictions cannot be conclusively tested using the same data that identify them. Negative controls, alternative windows and institutional narratives help evaluate plausibility rather than prove it.

There are two statistical uncertainties: **estimation uncertainty** conditional on an identification scheme and **identification uncertainty** over plausible schemes. A narrow confidence band under Cholesky does not summarize the second. Reporting a sensitivity region over reasonable rotations, orders or proxy contamination amounts is often more informative. In a policy debate, explicit ambiguity is preferable to spuriously precise estimated “causal” responses.

## 6. Assessment with answers

**Question A.** For a four-variable VAR, how many generic restrictions on the impact matrix beyond covariance matching are required for local point identification? **Answer:** $4(4-1)/2=6$ independent restrictions, under the usual normalization and rank assumptions.

**Question B.** A proxy has $\operatorname{Cov}(u,z)=(0.4,-0.2)'$. Under the exclusion assumptions, which response is identified without an additional shock scale? **Answer:** the impact ratio $-0.2/0.4=-0.5$, not the level of either response or a fully identified $B$.

**Question C.** A central bank releases unfavorable GDP news at the same instant as a surprise rate rise. Can the high-frequency change be automatically interpreted as a contractionary exogenous rate shock? **Answer:** no. The proxy may reflect the simultaneous GDP-news component, violating exclusion; control or redesign the event study.

## 7. Research lineage and links

**Primary foundations:** [Sims (1980)](https://doi.org/10.2307/1912017); [Blanchard and Quah (1989), working-paper record and published reference](https://www.nber.org/papers/w2737); [Mertens and Ravn (2013), narrative external proxy](https://doi.org/10.1257/aer.103.4.1212); [Gertler and Karadi (2015), event-study instrument](https://doi.org/10.1257/mac.20130329). **Survey:** [Ramey (2016)](https://www.nber.org/papers/w21978). **Cross-links:** [proxy SVAR](proxy-svar.md), [structural VAR](structural-vars.md), [impulse responses](impulse-response.md), [2011 chapter](../chapters/2011.md).

**Editorial status:** synthetic examples tested; source metadata and accessible abstracts checked; application-level exclusion restrictions and all original empirical results remain unreplicated and not peer-reviewed here.
