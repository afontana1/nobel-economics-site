---
slug: volatility-clustering
title: "Volatility clustering: dependence in financial risk without mean predictability"
status: substantial-first-pass-unreviewed
revision: v3.7
related_prize_years: [2003, 2011]
---

# Volatility clustering: dependence in financial risk without mean predictability

**Definition.** Volatility clustering describes the tendency for periods of large absolute returns to be followed by large absolute returns and periods of small absolute returns to be followed by small absolute returns. The signed returns themselves may be nearly uncorrelated. This is a statement about the time series of second moments or absolute magnitudes, not an assertion that losses necessarily follow losses or that risk is caused by one named event.

## 1. Separate mean unpredictability from risk predictability

For return surprise $\epsilon_t=\sqrt{h_t}z_t$, suppose $z_t$ has conditional mean zero and unit conditional variance. Then

$$
E_{t-1}[\epsilon_t]=0,\qquad E_{t-1}[\epsilon_t^2]=h_t.
$$

The first equality eliminates predictable signed innovations while the second allows predictable variation in their magnitude. For a martingale difference, $E[\epsilon_t\epsilon_{t-k}]=0$ for positive lags under finite moments. But $E[\epsilon_t^2\epsilon_{t-k}^2]$ can exceed $E[\epsilon_t^2]E[\epsilon_{t-k}^2]$. That is why return and squared-return correlograms can behave differently. Volatility clustering is an empirical pattern; ARCH and GARCH are particular stochastic models that might rationalize it.

Under ARCH(1), $h_t=\omega+\alpha\epsilon_{t-1}^2$. Write $u_t=\epsilon_t^2-h_t$. Since $E_{t-1}[u_t]=0$, the squared surprise follows

$$
\epsilon_t^2=\omega+\alpha\epsilon_{t-1}^2+u_t.
$$

When a stationary fourth moment exists, squared-return autocorrelations resemble the autoregressive propagation in this equation. The strict fourth-moment condition is stronger than $\alpha<1$. For innovations with $E[z_t^4]=\kappa$, an ARCH(1) recursion has finite fourth moment under the customary sufficient condition $\alpha^2\kappa<1$. Under conditionally Gaussian innovations, $\kappa=3$, giving $3\alpha^2<1$. One can therefore have a finite unconditional variance while a fourth moment fails to exist.

## 2. Worked volatility pattern without direction forecasting

Consider an entirely **synthetic** ARCH(1) system with $\omega=0.25$, $\alpha=0.5$ and previous unexpected movement $\epsilon_{t-1}=+2$. Tomorrow's forecast variance is $0.25+0.5(4)=2.25$. Replacing that previous surprise by $-2$ leaves the predicted variance at 2.25. The conditional standard deviation is 1.5 in either case; the conditional mean surprise remains zero. If the previous movement instead has magnitude $0.5$, forecast variance becomes $0.25+0.5(0.25)=0.375$. Clustering of magnitude does not imply clustering of sign.

A second example illustrates why empirical plots can mislead. Imagine four adjacent squared returns $[4,4,0.25,0.25]$ versus the same values reordered $[4,0.25,4,0.25]$. Both samples have the same unconditional average squared return, $2.125$, but different temporal grouping. A histogram alone misses clustering; a time plot and lagged-squared diagnostics can detect it. With just four points, however, this is an illustration, not statistical evidence.

## 3. Conditional asymmetry and the news-impact curve

Standard ARCH and GARCH use squared shocks and are sign symmetric. A GJR-style volatility specification can include $\gamma\mathbf1\{\epsilon_{t-1}<0\}\epsilon_{t-1}^2$ in the variance recursion. For a shock magnitude of 2, that extra term adds $4\gamma$ only for the negative shock. If $\gamma=0.1$, the downward shock raises the forecast variance by an additional 0.4. This parameterization requires positivity and moment conditions appropriate to its full specification. In equity markets an asymmetric response may reflect leverage, changing risk premia, or institutional trading patterns; a fitted sign-bias coefficient by itself cannot distinguish these causal mechanisms.

Engle and Ng's research developed news-impact diagnostics precisely because simple symmetric specifications can miss the shape of observed risk responses. Model selection should examine negative and positive shock sizes separately. A large positive jump and a large negative crash may not have equal implications for margin calls, liquidity and future prices even if their squared returns are identical.

## 4. Measuring the pattern in actual data

Researchers commonly compare autocorrelation functions of raw returns, absolute returns and squared returns; test remaining serial dependence with [ARCH-LM](arch-lm-test.md); then evaluate [GARCH](garch-model.md) forecasts. But overlapping returns, nonsynchronous prices, nontrading days, stock splits, outliers, crisis regime shifts and intraday seasonality can produce misleading patterns. A slowly changing unconditional variance can mimic highly persistent conditional variance. Persistence estimates are sensitive to sampling interval: five-minute returns require different data cleaning from monthly macroeconomic observations.

Volatility clustering is compatible with efficient pricing in a setting where the *direction* of innovation remains unpredictable conditional on public information. Predictable conditional risk may change rational risk compensation and option values. It does not follow that a publicly exploitable directional trading rule exists: transaction costs, risk and uncertainty about estimated parameters all matter. Distinguish forecasts of variance from forecasts of economically relevant tail probabilities, which additionally depend on standardized innovation distributions.

## 5. Diagnostic counterexample

Suppose a currency series switches permanently from variance 1 to variance 9 at a known exchange-rate regime change but is independent within both regimes. A single stationary GARCH fit may show high persistence because the estimator treats an omitted permanent change as a sequence of innovations. That fitted persistence is not evidence that a single unchanged stochastic mechanism operated throughout. Segment stability checks, regime modeling and policy-history evidence are important before interpreting the estimated dynamic law.

An academic workflow should report sample timestamps, return construction, market calendars, correction of stale observations, mean-model specification, competing variance laws, parameter uncertainty, and out-of-sample loss. The relevant test depends on intended use: portfolio construction needs economically meaningful forecast improvement, while a scientific claim about information transmission requires a separate identification design.

## 6. Assessment and solutions

**A.** An ARCH(1) model has $\omega=0.3$, $\alpha=0.4$. What follows a signed shock of $-3$? **Solution:** $h=0.3+0.4(9)=3.9$. A $+3$ shock gives the same conditional variance.

**B.** If $\alpha=0.7$ and the standardized innovation is Gaussian, does $\alpha<1$ establish a finite fourth moment? **Solution:** No. $3\alpha^2=1.47>1$ violates the usual ARCH(1) finite-fourth-moment condition.

**C.** Can a stationary mean-zero return be uncorrelated yet still exhibit strong volatility clustering? **Solution:** Yes. A martingale-difference innovation with a predictable conditional variance has zero linear predictability in sign but nonlinear dependence in its squared magnitude.

## Practical extension: distinguishing clustering from leverage and jump contagion

Volatility clustering and leverage effects describe different restrictions. Clustering concerns the predictability of absolute or squared innovations; leverage in the descriptive volatility-model sense concerns whether negative shocks predict a larger variance than positive shocks of equal magnitude. An asymmetric news-impact curve may reflect balance-sheet changes but cannot, by itself, prove a literal debt-to-equity leverage mechanism. Asymmetric investor responses, illiquidity and feedback trading may generate similar reduced-form patterns.

Suppose the symmetric part of a forecast law gives $h=1+0.2\epsilon^2$, while an asymmetric term adds $0.15\mathbf1\{\epsilon<0\}\epsilon^2$. At $\epsilon=+2$, forecast variance is $1.8$; at $\epsilon=-2$, it is $1.8+0.15(4)=2.4$. The difference of 0.6 is due entirely to the sign-specific term. By contrast, an ARCH model with only the symmetric squared innovation would give 1.8 in both cases. Reporting only average absolute-return autocorrelation would not establish this conditional asymmetry.

The empirical distinction becomes harder if a long-lasting volatility shift occurs around a market closure or a one-off crash. Outlier treatments can erase economically relevant stress observations, whereas leaving obvious data errors uncorrected can exaggerate persistence. An academic article should document both the raw return data and the cleaned version, quantify sensitivity to extreme observations, and evaluate whether the asymmetry improves forward forecasts rather than only explaining an already observed crash.

## References, links and unfinished verification

Engle's [ARCH paper](https://doi.org/10.2307/1912773) establishes a conditional-variance modeling route; [Engle and Ng (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb05127.x) examines asymmetric news impacts. Follow [ARCH](arch-model.md), [variance forecasts](conditional-variance-forecasting.md), [value at risk](value-at-risk.md) and the [2003 Nobel chapter](../chapters/2003.md). Numbers here are synthetic. Original return samples, structural shifts and the alternative mechanisms for financial-market feedback remain unreplicated.
