---
slug: proxy-svar
title: "Proxy SVAR: structural shocks identified with external instruments"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2011]
---

# Proxy SVAR: structural shocks identified with external instruments

## 1. Idea and historical setting

A **proxy structural VAR** uses an observed variable outside the VAR that is correlated with a desired economic shock but uncorrelated with the other structural shocks. Its aim is to replace a questionable contemporaneous zero restriction with a defensible measurement restriction. The approach has been used to study tax shocks (Mertens and Ravn, 2013) and monetary-policy news inferred from financial-market movements around central-bank announcements (Gertler and Karadi, 2015). These are subsequent extensions of VAR methods, **not** estimators from Sims's original 1980 paper.

Suppose a fitted, stable VAR yields innovations $u_t$ and an impact decomposition

$$
u_t=B\varepsilon_t,\quad E[\varepsilon_t\varepsilon_t']=I,\quad \Sigma_u=BB'.
$$

The target shock is $\varepsilon_{1t}$. An external instrument $z_t$ needs **relevance**, $\gamma=E[z_t\varepsilon_{1t}]\ne0$, and **exogeneity for other shocks**, $E[z_t\varepsilon_{jt}]=0$ for all $j>1$. The source and timing of $z_t$ must also plausibly separate genuine policy surprises from responses to other news. These conditions are substantive economic claims. Merely observing a high-frequency rate movement does not prove them.

## 2. Derivation: covariance identifies an impact direction

Take the population covariance of the reduced-form innovations with the external instrument:

$$
E[u_tz_t]=B E[\varepsilon_tz_t]=\gamma Be_1.
$$

Thus the $n$-vector $g=\operatorname{Cov}(u,z)$ is proportional to the first structural impact column $b_1=Be_1$. If $g_1\ne0$, the *relative impact response* on variable $i$ normalized to a unit impact on variable 1 is

$$
\frac{b_{i1}}{b_{11}}=\frac{\operatorname{Cov}(u_i,z)}{\operatorname{Cov}(u_1,z)}.
$$

This ratio is the identification result. Absolute shock magnitudes require an additional scale restriction; structural-variance normalization and covariance factorization may recover the scale with further restrictions and regularity. The proxy's covariance also has sampling uncertainty. If relevance is weak, ratios of two near-zero sample covariances can have extreme distributions, invalidating conventional delta-method intervals.

An instrument must not be mechanically included among the VAR's lagged endogenous regressors at the wrong timing if that destroys the interpretation of orthogonality. One may choose an event-study surprise and aggregate it to the VAR frequency, but this creates a measurement issue: some quarters contain no announcements, while others have several. Statistical procedures must account for this sampling design and uncertainty.

## 3. Fully worked covariance example

Consider the **synthetic** impact matrix

$$
B=\begin{bmatrix}1&0\\0.3&1\end{bmatrix}.
$$

Suppose $\operatorname{Cov}(z,\varepsilon_1)=0.5$ and $\operatorname{Cov}(z,\varepsilon_2)=0$. Then

$$
\operatorname{Cov}(u,z)=\begin{bmatrix}.5\\.15\end{bmatrix},\qquad b_{21}/b_{11}=.15/.5=.30.
$$

A one-unit initial response of variable 1 to the target shock therefore accompanies a $0.30$ response of variable 2 under the maintained instrument conditions. This is not an estimated macroeconomic multiplier. Now introduce $\operatorname{Cov}(z,\varepsilon_2)=0.20$. The first covariance remains $.5$, while the second becomes $0.3(.5)+0.2=0.35$, giving a biased ratio $0.35/0.5=0.70$. Even a modest correlation with a rival shock more than doubles the ratio; statistical relevance alone cannot rescue invalid exclusion.

If the fitted dynamics are $A=\begin{bmatrix}.5&0\\.2&.4\end{bmatrix}$, the normalized target response after one period equals $A(1,.3)'=(.5,.32)'$. The second-variable response starts at $.3$ and rises to $.32$ before declining. The proxy identifies the **direction**; the VAR propagates it over time. Uncertainty in both steps belongs in the reported confidence interval.

## 4. Central-bank information effects

A surprise rise in futures rates can reflect (a) unexpected tightening or (b) good news about the economy revealed by the central bank, which makes traders anticipate higher future rates. These effects may have opposite implications for output and inflation. The usual shock-proxy exclusion condition fails if $z$ correlates with an information shock that also enters $u_t$. Controlling for contemporaneous macro forecasts, separating event-window surprises by accompanying equity-price movements, or using alternative high-frequency decompositions may help, but none is universally valid.

Fiscal narrative proxies have analogous issues. A legislated tax change may be announced long before implementation; households adjust on announcement, so the implementation-date residual can miss the relevant surprise. Exogenous legislated motives may be correlated with other anticipated policy changes. A valid identification argument reconstructs information and timing, not just the accounting date of tax receipts.

## 5. Practical inference checklist

Report the exact instrument, time zone and event-window rule, its construction and units, the VAR variables and lag orders, the shock normalization, and how missing events are handled. Show a first-stage relevance diagnostic suited to time-series dependence, alternative sample periods, alternative specifications, and identification-robust confidence sets when weak instruments are plausible. Economic exclusion usually requires qualitative institutional justification; a statistical overidentification test, when available, cannot establish that all instruments are valid.

If the proxy captures only a subset of target shocks—for example, unexpected actions surrounding scheduled announcements—generalizing to all policy innovations may require additional representativeness assumptions. Time-varying central-bank operating frameworks and the effective lower bound can change the proxy's interpretation. A successful in-sample response fit is not a welfare analysis or a robust rule-change counterfactual.

### Sensitivity analysis when the proxy is contaminated

A simple quantitative sensitivity calculation shows how fragile a covariance ratio can be. Suppose the intended target covariance is $\gamma b_1$ and there is contamination $\delta b_2$. Then the observed vector is $g=\gamma b_1+\delta b_2$. In the two-variable triangular illustration, $g_1=\gamma$ and $g_2=0.3\gamma+\delta$. The normalized estimated ratio is

$$
\widehat r=\frac{g_2}{g_1}=0.3+\frac{\delta}{\gamma}.
$$

A contamination of only $\delta=0.05$ yields $\widehat r=0.4$ when relevance is $\gamma=0.5$, but $\widehat r=0.8$ if relevance falls to $\gamma=0.1$. Instrument weakness magnifies exclusion violations. Researchers can report plausible $\delta/\gamma$ ranges as a transparent sensitivity parameter rather than assume it is precisely zero. This is an illustrative bias decomposition; actual proxy estimators require a full sample covariance and sampling distribution.

**External timing issues:** a high-frequency policy surprise measured using traded contracts may reflect liquidity disruptions, market anticipation and contract expiration differences. Sampling an intraday window reduces some confounding but can throw out slow-moving announcement effects. Widening it captures more adjustment but more news. A robust research design compares narrow and wider windows, alternative contracts and publication timestamps, and the fraction of announcements with missing price quotes. Where several instruments are available, overidentification or cross-proxy agreement can be helpful, but agreement does not logically prove their joint validity.

## 6. Problems and solutions

**A.** If $\operatorname{Cov}(u,z)=(0.8,-0.24)'$, calculate the relative second-variable impact normalized to first-variable impact one. **Solution:** $-0.24/0.8=-0.3$. Neither component's absolute structural standard deviation is identified by the ratio alone.

**B.** If a zero-exclusion proxy produces $g=(0.5,0.15)'$, what happens to the normalized second impact when a contaminating non-target covariance of $0.1$ is added only to the second component? **Solution:** $(0.15+0.1)/0.5=0.5$, versus the intended $0.3$.

**C.** Can one test exclusion simply by showing the instrument predicts the policy rate strongly? **Solution:** no. This addresses relevance, not independence from rival economic shocks.

## 7. Research trace and links

- [Mertens and Ravn (2013), *American Economic Review*](https://doi.org/10.1257/aer.103.4.1212): narrative tax changes used as structural proxies; source record and abstract checked.
- [Gertler and Karadi (2015), *AEJ: Macroeconomics*](https://doi.org/10.1257/mac.20130329): high-frequency policy surprises combined with VAR analysis; publication metadata and abstract checked.
- [Ramey (2016), survey](https://www.nber.org/papers/w21978): compares macroeconomic shock identification routes.
- [Structural-shock identification](structural-shock-identification.md) · [SVARs](structural-vars.md) · [impulse response](impulse-response.md) · [2011 chapter](../chapters/2011.md).

**Editorial status:** mathematical illustration tested; identification and real-world causal validity remain research judgments; no original empirical estimations have been replicated here.
