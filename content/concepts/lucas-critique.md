---
slug: lucas-critique
title: "Lucas critique: policy evaluation when behavior adapts"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [1995, 2004, 2011]
---

# Lucas critique: policy evaluation when behavior adapts

## 1. The policy-evaluation problem

The **Lucas critique** (Lucas, 1976) observes that estimated relationships among aggregates may incorporate expectations and decision rules formed under a particular policy regime. If policymakers change the regime, those decision rules can change and so can the supposedly stable regression coefficients. The critique targets naive counterfactual use of reduced-form econometric equations; it does not say every correlation is unstable or that every structural model is immune to misspecification.

Let a policy rule be indexed by $\phi$ and individual decisions satisfy $a_t=h(s_t,E_tX_{t+1};\theta)$. Aggregate outcomes satisfy $Y_t=G(a_t,s_t;\theta)$, so the resulting distribution of the observed data depends on both structural behavior $\theta$ and rule $\phi$. A regression $Y_t=b_0+b_1P_t+e_t$ estimates coefficients that can be functions $b(\theta,\phi)$, even if the underlying preferences and technology are unchanged. One cannot generally plug a never-observed counterfactual policy $P_t$ into this historical equation while holding $b$ fixed.

## 2. A concrete model of coefficient change

Suppose output responds to *unanticipated* monetary growth:

$$
y_t=\bar y+\alpha(m_t-E_{t-1}m_t)+u_t,\qquad \alpha>0,
$$

where $m_t$ is nominal growth in percentage points, $u_t$ a non-policy disturbance, and $\bar y$ the benchmark. Let the central bank follow a publicly known feedback rule

$$
m_t=\phi z_{t-1}+v_t,
$$

with $z_{t-1}$ observable to households, $E_{t-1}v_t=0$, and $u,v$ mean-independent of the dated information. Rational agents forecast $E_{t-1}m_t=\phi z_{t-1}$. Substituting yields

$$
y_t-\bar y=\alpha v_t+u_t.
$$

The predictable rule component $\phi z$ has **no surprise effect** in this specific model, although an unanticipated innovation $v$ does. If a researcher fits a regression of output on *total* monetary growth but omits $z$, and $z$ and $v$ are independent with variances $\sigma_z^2$ and $\sigma_v^2$, the population OLS slope is

$$
b(\phi)=\frac{\operatorname{Cov}(y,m)}{\operatorname{Var}(m)}=
\frac{\alpha\sigma_v^2}{\phi^2\sigma_z^2+\sigma_v^2}.
$$

It therefore depends on the policy coefficient $\phi$ even though $\alpha$ has not changed. With $\alpha=2$, $\sigma_z^2=\sigma_v^2=1$, and $\phi=1$, the slope is 1; when $\phi=2$ it falls to $2/5=.4$. Extrapolating the old slope of 1 to the new regime is wrong. The model is deliberately stripped down: contemporaneous identification, fiscal interactions, monetary non-neutrality, and signaling complicate actual economies.

## 3. Structural versus reduced-form coefficients

A reduced-form coefficient summarizes correlations induced by the equilibrium rules and shock distribution. A structural parameter aspires to characterize preferences, technology, information or constraints that remain stable under a specified class of interventions. That distinction is not semantic: changing a tax rule may change labor supply elasticities measured along a non-linear budget constraint, while the underlying utility curvature can remain fixed. Conversely, a preference parameter estimated using wrong functional form may shift when the policy environment changes; labeling it structural supplies no guarantee.

Policy-invariant counterfactuals require modeling the full intervention: who learns the new rule, whether announcements are credible, whether contracts can be rewritten, how agents form expectations, and whether institutions themselves adapt. A surprise, unanticipated once-off policy and a perfectly anticipated permanent rule generally do not produce the same equilibrium responses.

## 4. Forward-looking consumption counterexample

In a two-period risk-free model, households choose $c_1,c_2$ to maximize $\log c_1+\beta\log c_2$ subject to $c_1+c_2/R=W$, where $W$ is present-value resources. The Euler condition implies $1/c_1=\beta R/c_2$, or $c_2=\beta R c_1$. Substitution gives

$$
c_1=\frac{W}{1+\beta},\qquad c_2=\frac{\beta R W}{1+\beta}.
$$

A credible tax change that raises lifetime resources by 10 increases date-one consumption by $10/(1+\beta)$ even if *current* disposable income does not change. With $\beta=.95$, the increase is about $5.128$. A rule estimated from historical correlations of current spending with current income can misforecast this reform because people respond to lifetime resources and future taxes. Liquidity constraints can reverse or weaken this result, which is why it is only a model illustration.

## 5. Historical attribution and boundaries

Lucas's 1976 work belongs to a broader research program that made expectations central to macroeconomic policy analysis. Muth had articulated rational forecasts; Friedman and Phelps challenged a permanent inflation–unemployment trade-off; Kydland and Prescott later formalized time consistency. The critique does not prove monetarism, RE, or any particular microfounded framework correct. It specifically demands that an evaluation justify coefficient stability under the contemplated intervention rather than assume it.

There are situations where a simple reduced form is useful and stable: small changes near an existing regime, physical production constraints, or elasticities estimated from credible local experiments may travel well enough for a narrow counterfactual. A local randomized evaluation can identify a treatment effect without a complete structural model, but scaling the treatment or changing equilibrium prices can alter that effect. External validity and policy invariance are related but distinct questions.

## 6. Empirical research strategies

Useful evidence comes from comparing repeated policy-rule changes, estimating expectation reactions around announcements, exploiting quasi-experimental variation, and checking whether models predict effects across different regimes. These designs require careful separation of *news* from *surprises*. The central bank may adjust its interest rate because it privately knows the economy is weakening, so the observed rate–output covariance cannot be read as an intervention effect. Instrumenting policy surprises and comparing structural VAR results can help, but instruments have exclusion and relevance requirements of their own.

The Lucas critique sometimes motivates DSGE models with estimated preferences and frictions, but these remain testable approximations. If the shock distribution changes, institutions evolve, or rational expectations does not represent actual belief formation, even a formally derived policy function can be fragile. Sensitivity analysis should include plausible alternative expectations, fiscal responses, adjustment frictions and policy credibility.

## 7. Exercises and solutions

**A. Regime slope.** In the monetary example with $\alpha=3$, $\sigma_v^2=1$, $\sigma_z^2=4$, calculate $b$ when $\phi=0$ and when $\phi=1$. **Solution:** $b(0)=3$ and $b(1)=3/5=.6$.

**B. Identified structural effect.** Does the change from slope 3 to .6 imply private-sector structural response $\alpha$ changed? **Solution:** No. $\alpha=3$ in both regimes. The ratio of predictable to unpredictable policy variation changed.

**C. Lifetime resources.** At $\beta=1$, what is the immediate consumption response to an anticipated wealth increase of 12? **Solution:** $12/(1+1)=6$; this assumes smooth consumption and free intertemporal borrowing.

**D. Critical assessment.** A tax elasticity estimated in a previous tax bracket is used to forecast behavior under a new bracket with strong income effects. What should the analyst report? **Solution:** The maintained stability assumption, the new budget set, potential cross-bracket substitution, and sensitivity to an explicit preference model.

## 8. What the counterfactual needs beyond a coefficient

The monetary example's reduced-form slope is $b(\phi)=\alpha\sigma_v^2/(\phi^2\sigma_z^2+\sigma_v^2)$. Holding the innovation variance fixed while increasing $\phi$ changes the *relative importance* of predictable monetary movements; this produces a weaker slope of output on total money even though the surprise response $\alpha$ is constant. If the shock variances themselves react to the new policy, the reduced-form slope changes further. One cannot infer the true policy intervention solely from a change in $b$.

For an anticipated monetary announcement, households incorporate the policy rule into $E_{t-1}m_t$. For a surprise shock realized after contract formation, the same model permits a temporary output response. A model that treats every policy change as a surprise will systematically misstate permanent-rule counterfactuals; a model that ignores surprise shocks may miss genuine stabilization effects. The distinction requires precise dating of decisions and policy news.

A useful applied falsification exercise estimates the proposed structural parameters separately across periods with different rules, then asks whether one set of primitives predicts observed responses to a documented transition. Even if it succeeds, the evidence establishes credibility only over the tested regimes. The Lucas critique should encourage more carefully scoped counterfactual claims, not blanket dismissal of all empirical macroeconomics.

## 9. Research routes and linked ideas

- [Lucas (1976), original publication](https://doi.org/10.1016/S0167-2231(76)80003-6): original critique and policy-evaluation question; metadata verified.
- [Muth (1961)](https://doi.org/10.2307/1909635): model-consistent forecasting precursor.
- [Kydland and Prescott (1977)](https://doi.org/10.1086/260580): distinct but connected commitment problem; verified abstract and record.

See [policy invariance](policy-invariance.md), [rational expectations](rational-expectations.md), [structural shocks](structural-shock-identification.md), [inflation bias](inflation-bias.md), [Lucas signal extraction](lucas-signal-extraction.md), and the [1995 Nobel chapter](../chapters/1995.md). All policy examples and numbers are invented and are not retrospective estimates. Structural interpretation, original-paper fidelity and counterfactual credibility still require independent scholarly review. **Status: substantial teaching revision, unreviewed.**
