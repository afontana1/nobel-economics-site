---
slug: structural-vars
title: "Structural vector autoregressions: from reduced-form dynamics to economic shocks"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2011]
---

# Structural vector autoregressions: from reduced-form dynamics to economic shocks

## 1. Question, lineage, and interpretation

A **structural vector autoregression (SVAR)** combines an empirically estimated system of time-series dynamics with extra restrictions that permit its residual innovations to be interpreted as distinct economic shocks. A reduced-form VAR is principally a description or forecasting device; even excellent forecasting performance does not by itself reveal what would happen under a central-bank intervention. Christopher Sims's 1980 critique of strongly imposed macroeconomic restrictions helped establish the VAR approach. The recursive, long-run, sign-restricted and externally instrumented approaches studied later are different *identification strategies*, not consequences of least squares. Stock and Watson (2001) offer a careful account of this distinction.

A VAR with $n$ variables and $p$ lags is

$$
y_t=c+A_1y_{t-1}+\cdots+A_py_{t-p}+u_t,\qquad E[u_t\mid\mathcal F_{t-1}]=0,\quad E[u_tu_t']=\Sigma_u.
$$

$y_t$ might contain output growth, inflation and an interest rate; $\mathcal F_{t-1}$ is the econometrician's specified information. Equation-by-equation OLS is feasible when each equation has the same regressors and $E[X_tu_t']=0$. Lag selection, intercept or trend handling, stationarity and cointegration are empirical questions. Reduced-form disturbances $u_t$ generally co-move contemporaneously; they should **not** automatically be called monetary, demand or technology shocks.

## 2. The structural transformation and the identification problem

Assume fundamental shocks $\varepsilon_t$ satisfy $E[\varepsilon_t\varepsilon_t']=I_n$ and

$$
u_t=B\varepsilon_t,\qquad \Sigma_u=BB'.
$$

The $n(n+1)/2$ distinct covariance moments cannot uniquely identify the $n^2$ elements of $B$. At least $n(n-1)/2$ independent restrictions are needed for a just-identified impact decomposition, given normalization and regularity. More profoundly, $BQ$ delivers the same covariance for any orthogonal matrix $Q$ because $BQQ'B'=BB'$. Identification requires economic evidence that distinguishes one rotation from another. The map $B\mapsto BB'$ is therefore many-to-one.

The structural *A-form*, $A_0y_t=a+\sum_{\ell=1}^p C_\ell y_{t-\ell}+D\varepsilon_t$, implies reduced-form $B=A_0^{-1}D$ if $A_0$ is nonsingular. Restrictions on $A_0$ and $D$ are not the same as directly setting impact responses to zero; a clear paper must disclose its normalization.

**Recursive identification** uses a lower-triangular Cholesky factor $B$. It asserts that earlier-ordered variables do not respond within the period to subsequently ordered shocks, a strong, horizon-specific timing restriction. A monthly information-delay story may be implausible in a high-frequency financial model. **Long-run restrictions** constrain sums of impulse-response coefficients, often relying on stationarity and invertibility or appropriate cointegration treatment. **Sign restrictions** typically identify a set of allowable impact matrices, not a single matrix, unless additional restrictions select one. **External instruments** seek independent measurements correlated with one target shock but not the other shocks.

## 3. A consistent two-variable example

For the rest of this cluster, consider the stable **synthetic** VAR(1)

$$
y_t=Ay_{t-1}+B\varepsilon_t,\quad
A=\begin{bmatrix}0.5&0\\0.2&0.4\end{bmatrix},\quad
B=\begin{bmatrix}1&0\\0.3&1\end{bmatrix}.
$$

The two entries of $y$ can be read as deviations in an activity index and a policy/price index; they are deliberately abstract and are **not estimates** of a national economy. The eigenvalues of $A$ are $0.5$ and $0.4$, so the VAR is stable. The observable innovation covariance is

$$
\Sigma_u=BB'=\begin{bmatrix}1&0.3\\0.3&1.09\end{bmatrix}.
$$

Shock 1 generates impact vector $(1,0.3)'$; shock 2 produces $(0,1)'$. At horizon one, shock 1 yields $ABe_1=(0.5,0.32)'$, and at horizon two $A^2Be_1=(0.25,0.228)'$. Yet flipping or orthogonally rotating the shocks produces the same $\Sigma_u$. The data alone do not declare shock 1 a *policy* shock. Its label depends on the credible content of the impact restriction, information set and any outside instrument.

## 4. Estimation, propagation, and counterfactuals

The moving-average form, for a stable VAR, follows by recursive substitution:

$$
y_t-\bar y=\sum_{h=0}^\infty\Psi_h B\varepsilon_{t-h},\qquad \Psi_h=A^h\quad\text{when }p=1.
$$

Responses $\Psi_hBe_j$ quantify **dynamic responses to the model's identified one-unit shock**, not the effect of mechanically setting a policy instrument to a new permanent target. Dynamic counterfactuals that change a systematic policy rule generally require a structural equilibrium model or explicit assumptions about policy-regime invariance. Sims's approach was motivated in part by the hazards of imposing identifying constraints without scrutinizing them, not by the proposition that any data-driven VAR delivers causality.

A valid empirical workflow states frequency and vintages, transforms series transparently, selects deterministic terms and lag length, checks residual serial correlation, assesses stability and breaks, documents contemporaneous restrictions, compares identification alternatives, and constructs uncertainty bands for the estimated **structural** responses. Bootstrap inference should re-estimate the identification, not only the dynamic coefficients. A misspecified small information set may let a central-bank announcement reflect news known to policymakers but absent from the VAR, generating a misleading shock.

## 5. Competing hypotheses and limitations

Recursive ordering is easy to calculate but rarely physically dictated. Long-run zero restrictions can be sensitive to highly persistent trends. External instruments can be weak or confounded by news. Sign restrictions may be too permissive; reporting one arbitrarily selected rotation understates identification uncertainty. Nonfundamental shocks (private information and anticipated news) may be unrecoverable from current and past $y_t$, even with a correctly estimated reduced form. Mixed-frequency aggregation can create measurement-timing artifacts. Cointegrated levels require a suitable error-correction representation; differencing may remove long-run information.

When multiple models fit observed correlations, describe a **set of plausible responses** and identify what additional measurement would distinguish them. Distributional and welfare implications require more than shock-response curves. A decline in output following an identified interest-rate innovation does not alone determine whether a policy rule is optimal.

### A diagnostic workshop: do variables, timing and sample changes matter?

Before attaching economic labels, reproduce a reduced-form forecast benchmark with a univariate autoregression for each target variable. The multivariate model should earn its additional complexity through forecasting performance, interpretable covariance and satisfactory residual behavior, not through more visually dramatic plots. Estimate lag orders with transparent criteria and recheck residual correlation; an underlagged VAR can attribute omitted delayed dynamics to contemporaneous structural shocks. Compare a specification in log levels (where economically justified) with growth rates or a suitable VECM if cointegration is plausible. Do not difference variables reflexively because their levels appear persistent.

For a small sample, estimate covariance with a degrees-of-freedom convention consistent with the regression and articulate whether residuals are approximately Gaussian. A non-Gaussian shock model may identify rotations from higher moments, but such identification invokes distributional assumptions in place of some zero restrictions, and it is not the same as ordinary Cholesky identification. A researcher can attempt alternative variable orderings, event proxies, and long-run restrictions: disagreement across these exercises is evidence of **identification sensitivity**, not proof that one preferred ordering must be correct.

When presenting a monetary VAR, state which information policymakers observe in real time. Revised GDP data and a later-invented policy-rate series can conceal contemporaneous information asymmetry. If replacing realized GDP with the vintage available on the decision date alters shock classification, identification may be driven by timing rather than economics. Report both the identification restrictions and the alternative explanations of the same covariance. A causal chart needs a measured shock strategy, a normalizing convention and uncertainty bands.

## 6. Exercises with solutions

**Exercise 1.** Verify that the example's Cholesky factor is admissible and calculate the shock-1 response in the second variable at $h=2$. **Solution:** $BB'$ has diagonal entries $1$ and $0.3^2+1=1.09$, with covariance $0.3$. $ABe_1=(0.5,0.32)'$ and its second iterate equals $0.2(0.5)+0.4(0.32)=0.228$.

**Exercise 2.** Let $Q=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Does replacing $B$ by $BQ$ change the likelihood of the reduced-form residuals under a Gaussian VAR? **Solution:** no; $Q Q'=I$, hence $(BQ)(BQ)'=BB'$. It changes which economic label corresponds to each column, revealing the identification deficit.

**Exercise 3.** Suppose the data are quarterly but a policymaker reacts to news within hours. Which recursive assumption requires defense? **Solution:** that an early-ordered variable cannot react contemporaneously to the later shock within an entire quarter. The timing argument must be matched to the aggregation frequency and the release calendar.

## 7. Sources, cross-links, and provenance

- **Original methodological motivation:** [Sims (1980), *Macroeconomics and Reality*](https://doi.org/10.2307/1912017); [2011 Nobel chapter](../chapters/2011.md).
- **Survey distinguishing forecast and causal tasks:** [Stock and Watson (2001)](https://doi.org/10.1257/jep.15.4.101).
- **Long-run identification application:** [Blanchard and Quah (1989), published version via NBER](https://www.nber.org/papers/w2737).
- **Related:** [identification](structural-shock-identification.md), [impulse responses](impulse-response.md), [variance shares](forecast-error-variance-decomposition.md), [proxy instruments](proxy-svar.md), [policy invariance](policy-invariance.md).

**Provenance:** Version 3.3 teaching reconstruction; all numbers are generated, not empirical estimates. The numerical examples are unit-tested, but the article has not undergone expert proof review or replication of Sims's empirical study.
