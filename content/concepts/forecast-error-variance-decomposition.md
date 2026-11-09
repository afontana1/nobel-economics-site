---
slug: forecast-error-variance-decomposition
title: "Forecast-error variance decomposition: attributing a model's forecast uncertainty"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2011]
---

# Forecast-error variance decomposition: attributing a model's forecast uncertainty

## 1. Meaning and scope

A **forecast-error variance decomposition (FEVD)** allocates the model-implied mean-squared uncertainty of a variable's $H$-step forecast among identified structural disturbances. It answers: *conditional on this fitted dynamic system and identification, which shocks account for forecast uncertainty at a given horizon?* It does **not** answer how much welfare harm a shock causes, the contribution of a historical recession, or the effect of abolishing a policy. This distinction is essential when reports summarize a shock as explaining “60% of the business cycle.” The percentage is relative to the selected system, variable, sample, transformation and horizon.

Let the stationary moving-average solution be

$$
y_t-\bar y=\sum_{k=0}^\infty\Psi_kB\varepsilon_{t-k},\qquad E\varepsilon_t\varepsilon_t'=I.
$$

The $H$-step forecast excludes *future* shocks. Its error, conditional on information through $t$, is

$$
e_{t+H\mid t}=\sum_{k=0}^{H-1}\Psi_kB\varepsilon_{t+H-k}.
$$

Different-date orthogonal shocks have zero cross-covariance, so the error covariance is

$$
V(H)=\sum_{k=0}^{H-1}\Psi_kBB'\Psi_k'.
$$

For variable $i$, the orthogonal contribution from shock $j$ is $\sum_{k=0}^{H-1}(e_i'\Psi_kBe_j)^2$. Therefore

$$
\theta_{ij}(H)=\frac{\sum_{k=0}^{H-1}(e_i'\Psi_kBe_j)^2}{\sum_{k=0}^{H-1}e_i'\Psi_kBB'\Psi_k'e_i},\qquad \sum_{j=1}^n\theta_{ij}(H)=1.
$$

The equality requires unit-variance mutually orthogonal structural shocks, an exhaustive shock set and nonzero denominator. Generalized/nonorthogonal decomposition methods use different definitions and need not sum to one without normalization. At $H=1$ only contemporaneous impact matters; larger horizons mix impact and propagation.

## 2. Worked example tied to the SVAR cluster

Take

$$
A=\begin{bmatrix}.5&0\\.2&.4\end{bmatrix},\quad B=\begin{bmatrix}1&0\\.3&1\end{bmatrix}.
$$

For variable 2, one-step forecast variance is $0.3^2+1^2=1.09$. Shock 1 contributes $0.09/1.09\approx8.26\%$; shock 2 contributes $91.74\%$. At two steps, the second-variable impulse responses are $0.3$ and $0.32$ to shock 1, and $1$ and $0.4$ to shock 2. The corresponding cumulative forecast-variance contributions are

$$
C_1(2)=0.3^2+0.32^2=0.1924,\qquad
C_2(2)=1^2+0.4^2=1.16.
$$

Total variance is $1.3524$, yielding a shock-1 share $0.1924/1.3524\approx14.23\%$. A greater share at two steps than one does **not** mean shock 1 is becoming physically larger over time; it means its propagated contribution accumulates relatively faster than the contribution from shock 2 over that horizon.

For variable 1 in this triangular example, shock 2 contributes zero at every horizon, hence shock 1 contributes 100% of the **modeled** variance. That extreme result is an artifact of the triangular structure and labeling, not proof that a real activity index has only one driver.

## 3. Identification sensitivity and rotation

Let $Q$ be orthogonal. Replacing $B$ by $BQ$ preserves $BB'$ and thus the entire reduced-form joint distribution in a Gaussian VAR. It does not preserve each column's contributions to the numerator. An FEVD table can therefore change sharply under an observationally equivalent shock rotation. Reporting precise decimal shares without stating the economic identifying assumptions is misleading. If the policy shock is set-identified, reporting an interval of feasible FEVD shares is more principled than selecting one rotation silently.

Forecast horizons must be defined in calendar units: an $H=8$ decomposition on quarterly data spans eight quarters, not eight years. Series choice also matters: FEVDs for output growth, detrended output and log levels are not comparable without transformation and cointegration considerations. Adding omitted variables can reallocate the contributions even when the original equations remain predictive.

## 4. Related decomposition concepts

**Historical decompositions** use estimates of realized structural shocks to assign past fluctuations to mechanisms. They depend additionally on estimated initial conditions and shock histories, and are not the same as ex ante forecast-variance shares. **Generalized FEVDs** associated with alternative innovation handling avoid dependence on recursive ordering in certain formulations but typically do not represent distinct mutually orthogonal economic shocks. **Forecast-diagnostic loss decomposition** may partition mean squared error into bias and variance; that is a different exercise.

An FEVD at a long horizon in a stationary system is a ratio of accumulated squared impulse responses, not a ratio of long-run level responses $\sum_h\Psi_hB$. Squaring after summing would inappropriately add cross-time effects. In nonstationary/cointegrated systems, certain forecast-error variances grow with $H$, requiring suitable treatment of permanent and transitory components.

## 5. Inference and policy interpretation

Both numerator and denominator depend on estimated model parameters. Bias in dynamic coefficients, changes in sample end dates, weak identification and measurement errors can yield substantial uncertainty. A principled report estimates uncertainty intervals using a procedure that carries parameter and identification uncertainty through both numerator and denominator. A narrow conditional interval that fixes the Cholesky ordering does not test whether the economic timing restriction is valid. Cross-country comparisons need harmonized data transformations, frequencies and shock normalizations.

Suppose identified demand disturbances explain 70% of quarterly forecast variance in an estimated sample. The valid statement is conditional: *within that maintained historical model, these disturbances contribute 70% of forecast uncertainty at the stated horizon*. It does not imply that 70% of an observed recession was caused by policy, that demand management could remove 70% of volatility, or that a 70% policy improvement is achievable.

### Deriving a useful long-horizon benchmark

For the two-variable triangular process, the shock-2 response in variable 2 at horizon $h$ is $0.4^h$. Its infinite-horizon squared contribution therefore equals the geometric sum $\sum_{h\ge0}0.4^{2h}=1/(1-0.16)=1.190476\ldots$. The first shock's variable-2 response is not simply $0.3(0.4)^h$: it also transmits through activity. Because the activity equation follows $0.5^h$, for $h\ge0$ the second response to shock 1 is

$$
r_h=0.3(0.4)^h+0.2\sum_{j=0}^{h-1}(0.4)^j(0.5)^{h-1-j}.
$$

The empty sum at $h=0$ is zero. This expression reproduces $r_0=0.3$ and $r_1=0.12+0.2=0.32$. The long-horizon squared sum $\sum_h r_h^2$ can be computed numerically and compared with the shock-2 sum; it should be **squared response by response before summing**. This is also a useful way to audit an FEVD implementation independently of a software package.

A forecast-uncertainty attribution is sensitive to which innovations the econometrician treats as orthogonal. Suppose two instrumented shocks are weakly correlated because of measurement error. Blindly applying the orthogonal formula can produce shares that are mislabeled “percent caused” and sum incorrectly. The analyst must either orthogonalize under an explicit identification scheme or adopt a clearly labeled generalized method with its own normalization. Reporting both the variance denominator and horizon-specific numerator makes numerical review possible and prevents percentages from hiding incompatible data units.

## 6. Problems and solutions

**Problem 1.** Verify the one-step shock-2 share for variable 2. **Solution:** $1/1.09\approx0.91743$; the share is about $91.74\%$.

**Problem 2.** Compute the horizon-two share of shock 1 for variable 2. **Solution:** $0.1924/(0.1924+1.16)\approx0.142266$. Multiplying by 100 gives about $14.23\%$.

**Problem 3.** Why is the shock-1 FEVD share generally changed by an orthogonal rotation even though total forecast variance does not change? **Solution:** the total depends on $BB'$ and is invariant; the individual shock contributions depend on the particular columns of $B$, which rotate.

## 7. Reading and interconnections

The methodological baseline is [Sims (1980)](https://doi.org/10.2307/1912017); [Stock and Watson (2001)](https://doi.org/10.1257/jep.15.4.101) surveys practical VAR interpretation. [Blanchard and Quah (1989)](https://www.nber.org/papers/w2737) illustrates how identifying assumptions affect uncertainty attribution. See [impulse responses](impulse-response.md), [structural identification](structural-shock-identification.md), [business-cycle moments](business-cycle-moments.md) and [2011 prize chapter](../chapters/2011.md).

**Status:** teaching derivations and fully synthetic numerical examples checked in Version 3.3; historical empirical FEVDs not independently replicated; specialist review pending.
