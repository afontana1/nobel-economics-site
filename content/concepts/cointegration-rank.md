---
slug: cointegration-rank
title: "Cointegration rank: counting shared trends in a multivariate system"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011]
---

# Cointegration rank: counting shared trends in a multivariate system

**Definition.** The cointegration rank $r$ is the dimension of the space of stationary linear combinations of a vector of $n$ integrated variables. For a regular $I(1)$ system, the number of common stochastic trends is $n-r$. The rank is about the dimension of stationary equilibrium errors; it does not count causal channels, shocks from an SVAR, or independent economic theories.

## 1. From a VAR in levels to the VECM

Consider a $p$-lag VAR $z_t=A_1z_{t-1}+\cdots+A_pz_{t-p}+u_t$. Subtract $z_{t-1}$ and rearrange to obtain a vector error-correction model:

$$
\Delta z_t=\Pi z_{t-1}+\sum_{i=1}^{p-1}\Gamma_i\Delta z_{t-i}+u_t,
$$

where $\Pi=\sum_{i=1}^{p}A_i-I_n$. If $\operatorname{rank}(\Pi)=r$ with $0<r<n$, write $\Pi=\alpha\beta'$, where $\alpha$ and $\beta$ are $n\times r$ full-column-rank matrices. Columns of $\beta$ span stationary long-run restrictions, while $\alpha$ contains adjustment loadings. The decomposition is not unique: $\alpha Q$ and $\beta(Q^{-1})'$ give the same product for an invertible $r\times r$ matrix $Q$. Economic identification requires restrictions beyond the rank.

If $r=0$, no stationary level combination enters this VECM and first differences dominate the representation. If $r=n$ for a standard stable VAR, the entire level vector is stationary; the system is no longer an $n$-variable $I(1)$ system with common trends. Intermediate ranks imply both stationary equilibrium relations and shared stochastic trends. Deterministic trends and intercepts have to be assigned to the proper spaces; different choices change rank-test reference distributions.

## 2. A concrete three-variable example

Let $x_t$ and $w_t$ be independent random walks and let $y_t=2x_t-w_t+v_t$, where $v_t$ is stationary. Then $z_t=(y_t,x_t,w_t)'$ has one stationary combination

$$
\beta'z_t=y_t-2x_t+w_t=v_t,
$$

so the cointegration rank is one and there are $3-1=2$ common stochastic trends. A valid normalized $\beta$ is $(1,-2,1)'$. Multiplying it by 7 produces the same cointegrating *space*. A second independent stationary vector would require another restriction among the two independent random walks, which is absent from the construction.

Suppose the error-correction loading is $\alpha=(-0.3,0,0)'$. Then only the $y$ equation directly responds to disequilibrium, while the other two levels are weakly exogenous for the long-run coefficients under the specified likelihood assumptions. With equilibrium error $e_{t-1}=5$ and zero short-run innovation, the expected change in $y$ from the correction term is $-1.5$, while the other two correction terms vanish. These values are **synthetic**; the economic direction must be justified in an actual application.

## 3. Johansen's rank tests and what their values mean

Johansen's likelihood method estimates canonical correlations or generalized eigenvalues associated with residualized lagged levels and first differences in a Gaussian VAR. Its trace statistic tests rank at most $r$ against larger rank; in a common presentation,

$$
LR_{trace}(r)=-T\sum_{i=r+1}^{n}\log(1-\widehat\lambda_i),
$$

with ordered sample eigenvalues $\widehat\lambda_i$. The reference critical values are not generic chi-squared ones; they depend on dimension and deterministic specification. A maximum-eigenvalue test focuses on the next root and has a different alternative. Sequential rank selection is sensitive to lag order and structural breaks. Failing to reject a rank threshold does not prove the true rank; finite-sample power can be weak.

**Worked synthetic trace arithmetic.** With $T=100$, $n=2$, eigenvalues $(0.20,0.05)$, the trace statistic for $r=0$ is $-100[\log(0.8)+\log(0.95)]\approx27.444$. For $r=1$ it is $-100\log(0.95)\approx5.129$. These are computed statistics, not decisions; a valid test requires the critical values for the actual deterministic and lag assumptions.

## 4. Numerical rank is not economic rank

Finite-sample estimates of $\Pi$ typically have full matrix rank algebraically even when the *population* coefficient matrix is rank deficient. A tiny sample singular value is not automatically evidence of a cointegrating restriction. The statistical procedure uses distribution theory and an explicit null model. Ordinary full-rank matrix software without time-series inference is not sufficient. Common policy trends, changing index bases, measurement error and an omitted break in equilibrium coefficients can change test behavior.

Another subtlety is normalization. If the only stationary combination is $y_t-2x_t+w_t$, one might divide it by the coefficient on $w$ and present $w_t+y_t-2x_t$; the stationary span is the same. But writing $y$ as a function of $x$ and $w$ and then declaring both coefficients causal is a major logical leap. Adjustment coefficients are correlations of growth with lagged disequilibrium conditional on the model, not identified policy multipliers.

## 5. Model-selection workflow

Plot levels and differences and document suspected unit roots; decide deterministic terms using theory and data provenance; select a credible VAR lag length; inspect residual autocorrelation; estimate the rank with suitable finite-sample considerations; impose interpretable restrictions on $\beta$ only when economically defensible; estimate the corresponding VECM; and check parameter stability and forecasting performance. Compare the resulting common trends with institutional changes and measurement breaks. A full scholarly assessment should explain how many possible cointegrating relations were searched and what restrictions were tested after rank selection.

One must also distinguish the Engle–Granger two-step method (typically a single relation with one normalization) from the Johansen system procedure (which can estimate $r>1$). Neither removes the possibility that relevant integrated variables or deterministic components were omitted. A useful robustness design reports rank sensitivity to lags and trends rather than presenting one selected rank as an immutable fact.

## 6. Problems and answers

**A.** A four-dimensional $I(1)$ VAR has rank two. How many common stochastic trends? **Solution:** $4-2=2$.

**B.** For $T=100$ and one eigenvalue $0.10$ remaining under a trace test, compute the contribution. **Solution:** $-100\log(0.90)\approx10.536$; whether this rejects depends on the relevant nonstandard distribution.

**C.** Why is $\beta$ not uniquely identified by $\Pi=\alpha\beta'$? **Solution:** Any invertible rotation $Q$ within the $r$-dimensional cointegrating space can be offset in $\alpha$, leaving the product unchanged. A normalization and economically grounded identifying restrictions are needed for interpretable individual relations.

## Identification clinic: restrictions beyond the estimated rank

Determining $r=1$ in a three-variable system leaves a one-dimensional stationary space but does not settle whether one variable is economically determined by the other two. In the synthetic system $y-2x+w=v$, rotating the variables or normalizing on $x$ instead of $y$ changes the displayed equation, not the stochastic cointegration space. A proposed structural relation therefore needs theory-driven zero or homogeneity restrictions. In systems with $r>1$, basis rotations create an even larger identification problem: individual columns of $\beta$ are not uniquely named without sufficient restrictions.

**Additional trace calculation.** If $T=80$ and the two retained sample eigenvalues under the null are $0.1$ and $0.04$, the trace statistic for rank zero is $-80[\log(0.9)+\log(0.96)]\approx11.6936$. This is an arithmetic result only. It would be incorrect to compare 11.69 to an ordinary $\chi^2_2$ cutoff without accounting for the nonstandard distribution of Johansen's test. The deterministic case and whether intercepts are restricted to the cointegration space can materially alter the reference threshold.

Reliable empirical work reports whether the same rank remains plausible after changing lag length, using different real-time data vintages and allowing structural breaks. When rank decisions change, downstream impulse-response and adjustment estimates can change as well. A rank test therefore does not replace a transparent sensitivity analysis of the full system. If the aim is a causal policy experiment, still more identification assumptions are required.

## Research attribution and neighboring concepts

[Johansen (1988)](https://doi.org/10.1016/0165-1889(88)90041-3) derives system likelihood rank estimation; [Engle and Granger (1987)](https://doi.org/10.2307/1913236) links cointegration with error correction. See [cointegration](cointegration.md), [weak exogeneity](weak-exogeneity-cointegration.md), [structural VARs](structural-vars.md), and the [2003 chapter](../chapters/2003.md). Illustrative eigenvalues and stochastic processes here are constructed, not replicated estimates. Full distributional and identification checks remain open.
