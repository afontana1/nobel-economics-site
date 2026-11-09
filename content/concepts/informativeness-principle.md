---
slug: informativeness-principle
title: "Informativeness principle"
status: deep-revision-unreviewed
related_prize_years: [2016]
last_revised: 2026-11-08
---

# Informativeness principle: when extra performance signals improve a contract

## 1. The principle and its domain

Suppose an employee's observed sales are affected by effort, regional demand and random luck. The employer can base compensation on sales alone or also observe a peer's performance, an input-price index or a regional shock. The **informativeness principle**, associated with Holmström (1979), asks whether an extra observable statistic can improve an incentive contract by revealing information about the agent's hidden action **conditional on the signals already in the contract**. If a statistic adds useful information about effort under the relevant distribution, it can improve contracting. But an indicator's unconditional correlation with effort is not sufficient, and not every easily measured variable should receive a bonus weight.

A highly informative signal can filter luck rather than respond positively to effort. In particular, a *peer's* output may be valuable because it reveals common market conditions. Compare [principal–agent](principal-agent.md), [moral hazard](moral-hazard.md), [multitask incentives](multitask-incentives.md), [contract theory](contract-theory.md), and the [2016 Nobel chapter](../chapters/2016.md).

## 2. Why conditioning matters

Let hidden effort be $e$, observed output signal $Y$, and potentially additional public statistic $Z$. Under a family of likelihoods $f(y,z\mid e)$, the full likelihood score (where densities are smooth and supported appropriately) is

$$
\frac{\partial}{\partial e}\log f(y,z\mid e).
$$

Informally, $Z$ offers no *additional* incentive information when its conditional distribution given $Y$ does not vary with effort. A useful sufficient condition for **redundancy** is $f(z\mid y,e)=f(z\mid y)$ for all relevant $e,y,z$. In this case the full score decomposes into $\partial_e\log f(y\mid e)$ plus zero from $Z$. In more general models, whether using $Z$ improves an optimal contract depends on participation, risk preferences, permitted transfers and the global incentive constraints, not just a local statistical score.

This is a statement about the marginal value of an extra contractible signal. If a performance measure is observable by managers but not contractible in court, it may still inform discretionary rewards, reputation or promotion but cannot simply be inserted into the mathematical enforceable wage function.

## 3. Worked example A: peer output filters a common shock

Assume the worker's output is $Y=e+C+\varepsilon$ and a peer's result is $Z=C+\eta$, where $C$, $\varepsilon$, $\eta$ are independent mean-zero normal random variables with variances $4,1,1$ respectively. The peer's effort is exogenous and does not change with our worker's $e$. Then $E[Y\mid e]=e$, $E[Z]=0$, and

$$
\mathrm{Var}(Y)=5,\quad \mathrm{Var}(Z)=5,
\quad\mathrm{Cov}(Y,Z)=4.
$$

Consider a linear relative-performance statistic $T=Y-\beta Z$. Its mean is still $e$, and variance is

$$
\mathrm{Var}(T)=5+5\beta^2-8\beta.
$$

Differentiating gives $10\beta-8=0$, so the minimum-variance projection coefficient is $\beta^*=4/5=.8$. The residual variance equals $5+5(.8)^2-8(.8)=1.8$. Thus the peer statistic removes **3.2 units of unrelated variance**, without reducing the direct response of $E[T]$ to effort. This is a clean case where an additional performance measure improves the precision of the incentive-bearing component.

This is not a theorem that peers should always be negatively weighted. If worker effort affects peer production, or peer signals contain strategic sabotage, the optimal weight and incentive consequences can differ.

## 4. Worked example B: quantify the change in incentives

Retain the CARA–normal linear-contract model from [principal–agent](principal-agent.md). Let effort cost be $e^2/2$ (so $k=1$), risk aversion $r=.5$, and zero outside certainty equivalent. Paying $w=a+bT$ yields agent effort $e=b$, and optimal incentive slope

$$
b^*=\frac{1}{1+r\mathrm{Var}(T)}.
$$

Without peer information ($T=Y$), $\mathrm{Var}(T)=5$, hence $b_0=1/(1+2.5)=2/7\approx .285714$. With the optimally filtered statistic, $\mathrm{Var}(T)=1.8$, hence $b_1=1/(1+.9)=10/19\approx .526316$. Expected effort rises in this particular simple model, while the agent's exposure to irrelevant market fluctuations falls for any fixed slope.

With the agent's certainty equivalent held at zero, the principal's expected payoff is $b-(1+r\sigma_T^2)b^2/2$. Substituting the optimal slope yields $\Pi^*=b^*/2$. That gives profit $1/7\approx.142857$ without peer information and $5/19\approx.263158$ with it. The profit improvement equals $5/19-1/7=16/133\approx.12030$. This *constructed* comparison shows the value of a better signal within a linear Gaussian contract; it is not a welfare estimate from an actual company.

## 5. Example C: adding a statistic that contributes no information

Let a new statistic $Z$ be an independent coin toss unrelated to $e$ and to current output $Y$. Conditioning on $Z$ cannot sharpen the distribution of $Y$ with respect to effort. A wage bonus contingent on $Z$ alone can increase worker income risk without improving effort incentives, so a risk-averse worker demands compensation to bear it. In a simplified CARA–normal analog, appending an independent mean-zero random pay term $\gamma Z$ increases variance but not $\partial E[w]/\partial e$; an employer free to choose $\gamma$ optimally sets it to zero when the agent dislikes risk.

This illustrates why more observed data are not always better data for contract *incentives*. A statistic can help predict future demand or worker well-being without helping identify the agent's marginal effort; those are different decision problems. Conversely a variable need not be highly correlated with raw output to be informative conditional on other signals.

## 6. The risk of inappropriate performance adjustment

Relative performance schemes may induce sabotage, knowledge hoarding or discouragement among workers if a peer's success lowers one's own pay. An industry-wide price index might be manipulable by large firms; a school-comparison metric may penalize teachers who accept disadvantaged students. If peer production is causally affected by the employee, subtracting peer output can blunt the incentive to cooperate. Measurement error and strategic data reporting create additional moral-hazard problems.

The original theoretical logic concerns a correctly specified signal distribution and feasible incentive contract. A manager's claim that “the model says reward everyone based on rankings” skips the crucial information and behavioral assumptions. Pay policies should also satisfy legal, ethical and privacy constraints, even if a signal offers statistical information.

## 7. Empirical workflow

An empirical study should distinguish correlation with measured output from incremental information about **effort**. That effort is usually latent, so researchers may need exogenous task assignments, randomized incentives, credible instrumented shocks, or observable effort proxies. One must check whether workers alter effort, cooperation, peer composition or manipulation once the new metric becomes salient. Regressing worker output on a new indicator before the policy changes does not identify the causal incentive response after adoption.

A robust evaluation records the distribution of wages, effort, turnover, quality and peer effects; examines subgroup impacts; and tests whether the metric remains informative under adaptive behavior. The resulting evidence need not establish a universal contract form, but it can establish whether a specific metric performs better than an alternative in a documented institution.

## 8. Exercises and solutions

**Exercise 1.** For $\operatorname{Var}(Y)=10$, $\operatorname{Var}(Z)=8$, $\operatorname{Cov}(Y,Z)=4$, find the minimum-variance weight in $Y-\beta Z$. **Solution:** differentiate $10+8\beta^2-8\beta$ to obtain $\beta^*=4/8=.5$, and residual variance $10-4^2/8=8$.

**Exercise 2.** Why might a signal statistically predicting output provide no incremental effort information? **Solution:** it may explain luck already perfectly summarized by other contractible measures; conditional on those measures, its distribution need not depend on hidden effort.

**Exercise 3.** In example B, what happens if agent risk aversion is zero? **Solution:** $b^*=1$ with and without peer signal, so variance reduction has no risk-sharing benefit in this narrow CARA-normal objective. Other features of the institution could still make information valuable.

## 9. Sources, boundaries and cross-reading

- [Holmström (1979), *Moral Hazard and Observability*](https://ideas.repec.org/a/rje/bellje/v10y1979ispringp74-91.html): statistical information and feasible contracts; bibliographic record and abstract reviewed.
- [Holmström and Milgrom (1987)](https://ideas.repec.org/a/ecm/emetrp/v55y1987i2p303-28.html): incentives, aggregation and linearity under a richer environment.
- [Holmström and Milgrom (1991), *Multitask Principal–Agent Analyses*](https://web.stanford.edu/~milgrom/publishedarticles/Multitask%20Principal%20Agent.pdf): why performance measurement can distort tasks, author-hosted copy consulted.

The normal-signal example is illustrative, not the exact theorem-proof environment in the 1979 paper. All calculations are synthetic and require checking; no original empirical data were reconstructed and no expert peer review has taken place.
