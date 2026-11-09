---
slug: maximum-likelihood
title: "Maximum likelihood: fitting statistical models from their data distribution"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2000, 2003, 2013]
---

# Maximum likelihood: fitting statistical models from their data distribution

## 1. Meaning and connection to economics

**Maximum likelihood estimation (MLE)** chooses parameters that assign the observed sample high probability or density under an explicit model. It differs from minimizing squared errors only in special cases, such as homoskedastic normal linear regression; it also underlies choice models, conditional volatility, state-space macroeconomics and Bayesian DSGE measurement systems. Fisher's early statistical work established likelihood methods; later economic applications include McFadden's discrete-choice research, ARCH/GARCH inference and macroeconomic state-space estimation. Likelihood conditions do **not** certify economic causality or model correctness.

If observations $y_1,\ldots,y_T$ have joint density $f_\theta(y_{1:T})$, then $L_T(\theta)=f_\theta(y_{1:T})$ and $\ell_T(\theta)=\log L_T(\theta)$. Under independence the joint likelihood factorizes, but a time-series model generally needs its **conditional** or **full** dependence structure:

$$
\ell_T(\theta)=\sum_{t=1}^T\log f_\theta(y_t\mid y_{1:t-1})+\log f_\theta(y_1),
$$

when this factorization is available. The conditional likelihood may treat initial states as fixed; exact likelihood integrates or specifies their distribution. A careless independence likelihood under serial correlation can give invalid standard errors and an inappropriate estimator.

## 2. Score, information, and asymptotics

An interior maximizer solves $s_T(\widehat\theta)=\partial\ell_T/\partial\theta=0$. The negative expected Hessian and the score outer product coincide at the correctly specified model under regularity:

$$
\mathcal I(\theta_0)=E[s_t(\theta_0)s_t(\theta_0)']=-E\left[\frac{\partial^2\ell_t(\theta_0)}{\partial\theta\partial\theta'}\right].
$$

With identification and suitable sampling conditions, $\sqrt T(\widehat\theta-\theta_0)$ is approximately normal with covariance $\mathcal I(\theta_0)^{-1}$. If the likelihood is misspecified, the estimator may converge to a **pseudo-true** parameter minimizing a Kullback–Leibler discrepancy, and inference generally needs the sandwich form $H^{-1}JH^{-1}/T$, not just the inverse Hessian. Boundary parameters (such as zero volatility), mixtures, highly persistent processes and weakly identified shock variances can violate standard asymptotic formulas.

A high maximized value of $L$ is not a model-comparison measure across incompatible data definitions or different normalizations. Nested likelihood-ratio tests and information criteria require their own conditions; larger models almost always fit in-sample likelihood at least as well but can forecast worse.

## 3. Bernoulli example and logit interpretation

For independent Bernoulli outcomes $y_t\in\{0,1\}$ with success probability $p$, let $n_1=\sum y_t$ and $n_0=T-n_1$. Then

$$
\ell(p)=n_1\log p+n_0\log(1-p),\qquad
\ell'(p)=\frac{n_1}{p}-\frac{n_0}{1-p}.
$$

Setting the derivative to zero gives $\widehat p=n_1/T$. With 8 successes in 10 observations, $\widehat p=0.8$, and the log likelihood excluding the binomial combinatorial constant is $8\log(.8)+2\log(.2)\approx-5.004$. The observed-data likelihood for the unordered count includes ${10\choose8}$; the MLE remains the same because that factor does not depend on $p$. If successes were correlated, $p=0.8$ might remain the mean estimate in some models while the standard binomial confidence interval would no longer be justified.

In binary logit, $p_t=\Lambda(x_t'\beta)=1/(1+e^{-x_t'\beta})$. Its log likelihood is $\sum_t[y_t\log p_t+(1-y_t)\log(1-p_t)]$, and the score is $\sum_t x_t(y_t-p_t)$. For one covariate coefficient, a positive estimate indicates an increase in log odds under the model; it is not a causal effect without the appropriate exogeneity or design. Marginal probability effects are $p_t(1-p_t)\beta$, which vary across observations even with a constant log-odds coefficient.

## 4. Gaussian conditional time-series likelihood

Consider $y_t=\rho y_{t-1}+\varepsilon_t$, $\varepsilon_t\sim N(0,\sigma^2)$ independently. Conditional on $y_0$,

$$
\ell(\rho,\sigma^2)=-\frac{T}{2}\log(2\pi\sigma^2)-\frac1{2\sigma^2}\sum_{t=1}^T(y_t-\rho y_{t-1})^2.
$$

For fixed $\sigma^2$, maximizing likelihood in $\rho$ minimizes squared errors, yielding

$$
\widehat\rho=\frac{\sum_t y_{t-1}y_t}{\sum_t y_{t-1}^2},\qquad
\widehat\sigma^2_{ML}=\frac1T\sum_t(y_t-\widehat\rho y_{t-1})^2.
$$

The $1/T$ MLE variance differs from an unbiased regression variance that divides by residual degrees of freedom. If $\rho$ is near one, the standard stationary asymptotics require caution. In multivariate Gaussian VARs, covariance determinants enter the likelihood, and identifying a structural impact matrix $B$ still requires additional restrictions beyond fitting $\Sigma_u$.

## 5. Computation, diagnostics, and caution

A serious application records the parameter domain, initial values, optimization method, convergence diagnostics, Hessian conditioning, and multiple starts for nonconvex likelihoods. Numerical optimization can return a local mode or a boundary solution. Quasi-maximum likelihood for GARCH may produce useful estimates under distributional misspecification but requires robust inference conditions. Hidden-state DSGE estimation relies on transition and measurement equations; a fitted Kalman-filter likelihood does not independently validate the model's causal structure.

Out-of-sample log predictive scores, residual analyses, sensitivity to data vintages and alternative distributions are more informative than simply reporting that an optimizer converged. During regime shifts the full-sample likelihood may average incompatible parameters. For welfare and policy decisions, connect statistical fit to economically identified mechanisms separately.

### A deliberate comparison with method of moments

For the simple Bernoulli example, the probability parameter's first population moment is $E[y_t-p]=0$. Method of moments sets $\bar y-p=0$, yielding $\widehat p=\bar y$, the same estimator as maximum likelihood. This agreement is special: in richer latent-state or non-Gaussian models the full likelihood imposes joint distributional restrictions beyond a selected set of moments. It can be more statistically efficient if the distribution is correct, but more sensitive to misspecification. GMM can be attractive when only moments are justified and a full likelihood is not credible.

As a computational check, the Bernoulli observed information is $-\ell''(p)=n_1/p^2+n_0/(1-p)^2$. At $n_1=8$, $n_0=2$, $\widehat p=.8$, this equals $8/.64+2/.04=12.5+50=62.5$. Its inverse is $0.016$, giving a textbook approximate standard error $\sqrt{.016}\approx0.1265$. The same familiar expression is $\sqrt{\widehat p(1-\widehat p)/10}$. For a sample of only 10 and a probability near the boundary, a naive symmetric normal interval can be poor; score, exact or profile-likelihood intervals may be preferable.

A macroeconomic state-space model typically combines transition equations for hidden states with measurement equations for recorded aggregates. The Kalman filter supplies a convenient Gaussian prediction-error likelihood, but its fit depends on how measurement error, initial conditions and economic shocks are specified. Nearly observationally equivalent shocks can lead to a flat likelihood ridge. Posterior precision in a Bayesian version can be driven by the prior, an issue to disclose rather than dismiss as computational uncertainty.

## 6. Problems and solutions

**A.** For 12 independent Bernoulli observations with 3 successes, calculate $\widehat p$. **Solution:** $3/12=0.25$. A likelihood-ratio interval may differ from a symmetric Wald interval near the boundary.

**B.** In a normal AR(1) conditional regression, $\sum x_ty_t=6$ and $\sum x_t^2=10$ with $x_t=y_{t-1}$. Find the ML autoregressive coefficient. **Solution:** $\widehat\rho=6/10=0.6$, conditional on the model and given initial state.

**C.** Why might inverse-Hessian standard errors be unreliable after fitting a misspecified distribution? **Solution:** score variance need not equal expected negative Hessian; a sandwich or otherwise robust long-run variance estimator may be necessary.

### Attribution and model checking

The historical likelihood program is connected to [Fisher (1922), *On the Mathematical Foundations of Theoretical Statistics*](https://doi.org/10.1098/rsta.1922.0009), and a foundational application to economic choice appears in [McFadden (1974), *Conditional Logit Analysis of Qualitative Choice Behavior*](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf). The model links distinguish these original contributions from subsequent macroeconomic state-space applications. A coherent empirical report should inspect residual distributions and score forecasts, not infer validity from a successful optimizer. For example, a fitted normal volatility model may predict an average well while badly understating tail losses. When optimizing a policy rule, misspecified tail behavior can matter far more than a marginal improvement in average log likelihood.

## 7. Research connections

Read [2000 Nobel chapter](../chapters/2000.md) for discrete-choice likelihood, [2003 chapter](../chapters/2003.md) for volatility models, and [2013 chapter](../chapters/2013.md) for empirical asset pricing. See [GMM](generalized-method-of-moments.md), [calibrated DSGE](calibrated-dsge.md), [structural breaks](structural-break.md), and [ARCH](arch-model.md). For a verified application of Bayesian likelihood in macroeconomics see [Smets and Wouters (2007)](https://doi.org/10.1257/aer.97.3.586).

**Provenance:** illustrations are synthetic and rechecked. General MLE theory is summarized, not independently proved under every possible data process; the article is unreviewed.
