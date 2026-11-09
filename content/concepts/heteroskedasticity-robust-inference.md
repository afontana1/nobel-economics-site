---
slug: heteroskedasticity-robust-inference
title: "Heteroskedasticity-robust inference and the sandwich covariance"
status: substantial-first-pass-unreviewed
revision: v3.6
related_prize_years: [2000, 2013, 2021]
---

# Heteroskedasticity-robust inference: correcting uncertainty, not identification

**Definition.** Heteroskedasticity means the conditional variance of regression errors differs with regressors or groups. If the conditional mean equation is correctly specified and regressors are exogenous, OLS coefficients can remain consistent, but a homoskedastic standard error formula is generally invalid. Heteroskedasticity-robust (HC) estimators replace the assumed constant error variance with observation-level squared residuals. Robust standard errors do not correct endogeneity, omitted variables, mismeasured treatment, or within-cluster dependence.

## 1. Sandwich derivation

For $y=X\beta+u$ with full column-rank $X$, OLS obeys $\widehat\beta=(X'X)^{-1}X'y$. Therefore the sampling error is $(X'X)^{-1}X'u$, and conditioning on $X$ gives:

$$
Var(\widehat\beta\mid X)=(X'X)^{-1}X'\Omega X(X'X)^{-1},
$$

where $\Omega=E[uu'\mid X]$. Under conditional independence, $\Omega$ is diagonal with potentially different $\sigma_i^2$. Replacing it with diagonal squared residuals gives the HC0 sandwich:

$$
\widehat V_{HC0}=(X'X)^{-1}\left(\sum_i x_ix_i'\widehat u_i^2\right)(X'X)^{-1}.
$$

HC1 applies a sample-degree-of-freedom factor, while HC2 and HC3 adjust squared residuals for leverage $h_{ii}$, for example HC3 uses $\widehat u_i^2/(1-h_{ii})^2$. The differences matter in small samples and with influential observations; none is an exact small-sample cure in every design.

## 2. Transparent no-intercept numerical example

Consider a deliberately simple regression with one nonrandom regressor and no intercept: $x=(1,2,3)$ and *legitimate fitted residuals* $(1,-2,1)$. They obey the OLS normal equation $\sum_i x_i\widehat u_i=1-4+3=0$. The OLS denominator is $\sum x_i^2=14$. Treating the squared fitted residuals as plug-in variances yields:

$$
\widehat{Var}_{HC0}(\widehat\beta)=\frac{1^2(1)^2+2^2(-2)^2+3^2(1)^2}{14^2}=\frac{26}{196}\approx0.132653.
$$

The estimated robust standard error is $\sqrt{26/196}\approx0.3642$. This is a *valid fitted-residual construction* for OLS with the stated single regressor, although an illustrative sample of three remains far too small to justify asymptotic confidence intervals. The normal-equation check matters: an arbitrary vector of residuals would not represent an actual OLS fit and therefore could mislead readers about the covariance calculation.

A second check illustrates HC3 leverage amplification: if $h_{ii}=.5$, replacing a squared residual of 1 with $1/(1-.5)^2=4$ quadruples that observation's meat contribution. At high leverage the adjustment can be dramatic. An analyst should inspect leverage and influence rather than trust a single convenient HC option.

## 3. When HC is not enough

Household outcomes in a village may share shocks; treating every household as independent when randomization or exposure occurs at village level yields misleadingly small standard errors. Cluster-robust methods replace the sum of observation-level score outer products by a sum of *cluster-level score* outer products. Autocorrelated time series may require a HAC estimator with an appropriate lag structure. Changing the variance estimator does not change the point estimate of plain OLS, except where estimation itself is separately modified.

Heteroskedasticity can also signal structural misspecification: a conditional-variance model such as ARCH might be appropriate for forecasting the variance, but a white-noise mean equation and a volatility model are different econometric objects. Robust covariance estimation answers how uncertain the *specified mean parameter* is under weaker variance assumptions; it does not explain variance dynamics or provide a causal design.

## 4. Reporting and practical diagnostics

State the exact HC variant, sample size, covariate count, leverage distribution, and whether observations can be dependent. Report conventional and robust intervals when useful, but avoid cherry-picking whichever makes significance appear. For a binary regressor and many controls, the covariate-specific support may be uneven; heteroskedasticity correction will not restore overlap. If treatment is assigned within few clusters or outcomes persist over time, cluster dependence dominates the HC-vs-classical comparison. With weak instrumental variables, a robust sandwich attached to an ordinary IV Wald interval does not in general produce weak-identification-robust inference.

## 5. Solved questions, counterexample, provenance

**Exercise A.** Suppose $\widehat\beta=2$, robust SE $0.5$; the asymptotic two-sided 95% normal interval is $[1.02,2.98]$. The normal approximation needs adequate effective sample size. **Exercise B.** If HC0 variance is $.04$ and HC1 factor is $n/(n-k)=100/95$, the HC1 variance is approximately $.042105$ and SE $.2052$. **Exercise C.** Why might HC3 exceed HC0? It inflates residual contributions at high leverage. **Exercise D.** Could changing to HC3 fix omitted ability bias in wage regressions? No; the conditional-mean moment may remain invalid.

**Failure case:** A city policy applies to eight cities; investigators use all resident observations and label an HC0 interval "robust." Dependence inside cities violates the assumed observation-level covariance, and eight independent units raise further small-cluster concerns.

**Foundational research:** White (1980), [original heteroskedasticity-consistent estimator](https://ideas.repec.org/a/ecm/emetrp/v48y1980i4p817-38.html); Cameron and Miller (2015), [clustered inference discussion](https://doi.org/10.3368/jhr.50.2.317). See [cluster-robust inference](cluster-robust-inference.md), [generalized method of moments](generalized-method-of-moments.md), [weak instruments](weak-instruments.md), and the [2021 applied causal-design chapter](../chapters/2021.md).

**Source limits:** numerical checks are synthetic; no data or study-specific standard errors were replicated. Small-sample coverage is not established by the algebra alone.


## 6. Why HC formulas need careful finite-sample interpretation

The heteroskedasticity-robust estimator is consistent under appropriate large-sample moment and independence conditions; it is not generally unbiased in small samples. Squared OLS residuals are systematically smaller than squared structural errors in high-leverage observations because the fitted model uses those observations to predict themselves. HC2 and HC3 adjust for this leverage, but their relative performance depends on the design. An estimated interval can also change substantially depending on whether a normal critical value or a small-sample reference is used. The variance formula and the reference distribution are two separate choices.

Return to the valid residual example $x=(1,2,3)$, $\widehat u=(1,-2,1)$. The leverage values in a no-intercept single-regressor model are $h_{ii}=x_i^2/14$, namely $1/14$, $4/14$, and $9/14$. HC3 replaces the three residual squares with $1/(1-1/14)^2$, $4/(1-4/14)^2$, and $1/(1-9/14)^2$ before multiplying by the corresponding $x_i^2$. The last point has high leverage $9/14$, so its correction is large. An analyst who sees the robust standard error jump should inspect design geometry rather than automatically dismissing the adjustment as too conservative.

For time-series data, the covariance "meat" must include dependence between different dates, not merely the diagonal terms. A heteroskedasticity-and-autocorrelation-consistent estimator estimates a long-run score variance, with choices about lag bandwidth and kernel weights. For clustered data, the sum of cluster-level score outer products plays the analogous role. None of these corrections changes the fact that the fitted coefficient may be biased if regressors respond to the outcome shock.

**Solved decision exercise.** A wage regression returns coefficient 1.5, conventional SE .2, HC3 SE .5, and city-clustered SE .8. The corresponding approximate normal $z$ values are 7.5, 3, and 1.875. These are *alternative uncertainty calculations* for a fixed point estimate; they do not show which one is valid. Investigate assignment, spatial dependence, cluster count and leverage before choosing the inferential procedure.


## 7. What a sandwich covariance does not license

Robust standard errors describe repeated-sampling uncertainty under a chosen mean model and sampling design. A causal policy claim needs separate identification: random assignment, a credible comparison group, or defensible covariate control. When unobserved productivity influences both treatment and wages, changing the estimated variance does not make the conditional mean restriction true. Present coefficient estimates, identification assumptions, and uncertainty calculations separately so readers can distinguish three logically different claims.

**Additional solved check:** If an estimated coefficient equals $1.5$ and the standard error is $0.8$, an approximate normal interval uses $1.96(0.8)=1.568$ and gives $[-0.068,3.068]$. If the outcome is thousands of dollars, interval endpoints use the same units. With few clusters, that normal interval may have incorrect coverage and should not be labeled valid merely because a software option included the word `robust`. Under a misspecified causal mean model, even a correctly calculated confidence interval can be centered on the wrong policy parameter.
