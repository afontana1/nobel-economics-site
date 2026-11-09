---
slug: taylor-principle
title: "Taylor principle and monetary equilibrium determinacy"
status: deep-concept-revision-unreviewed
related_prize_years: [2026, 2004, 2011]
revision: v2.8
---

# The Taylor principle: active interest-rate responses and equilibrium stability

**Definition.** In a standard linearized New Keynesian economy, the Taylor principle is the intuition that the nominal policy rate should respond **more than one-for-one to a sustained increase in inflation**, when other policy responses are held fixed, so the expected real rate rises. Under precise structural conditions, an active interest-rate rule helps select a unique bounded rational-expectations equilibrium. It is not a theorem that central banks should always raise interest rates by the same number of basis points regardless of shocks or the lower bound.

## 1. Policy rules are conditional strategies

Consider a central-bank policy rule $i_t=\bar r+\pi^*+\phi_\pi(\pi_t-\pi^*)+\phi_xx_t$, with long-run real rate $\bar r$, inflation target $\pi^*$, output gap $x_t$, and coefficients $\phi_\pi,\phi_x$. If $\phi_\pi=1.5$, a one-percentage-point increase in inflation above target raises the nominal rate by 1.5 points, **if the output gap and intercept stay fixed**. When expected inflation moves proportionately, the ex ante real rate increases by about half a point. This raises the intertemporal price of current consumption, depressing demand in the simplest model.

It is misleading to treat a fitted rule as a prescription without asking whether central-bank behavior responds to expected inflation, lagged data, the exchange rate, financial conditions or an effective lower bound. Actual policy rules can also be inertial: $i_t$ depends on the previous instrument. The difference between a simultaneous rule and a forecast-based rule can change equilibrium dynamics.

## 2. Why the dynamic system matters

The canonical textbook economy contains an intertemporal IS relation and a forward-looking Phillips curve:

$$
\begin{aligned}
x_t&=E_tx_{t+1}-\sigma^{-1}(i_t-E_t\pi_{t+1}-r_t^n),\\
\pi_t&=\beta E_t\pi_{t+1}+\kappa x_t+u_t.
\end{aligned}
$$

These are expectational **difference equations**; without a suitable policy rule and boundary conditions, the model can admit multiple paths that satisfy households' and firms' conditional choices. Under familiar timing, positive parameters and a contemporaneous instrument rule, one benchmark active-policy condition is:

$$
\kappa(\phi_\pi-1)+(1-\beta)\phi_x>0.
$$

This is a simplified expression for one conventional case, not the complete set of characteristic-root and admissibility restrictions for every extension. If $\phi_x=0$ and $\kappa>0$, the expression reduces to $\phi_\pi>1$. The exact equilibrium analysis examines eigenvalues, the number of forward-looking variables and admissible bounded trajectories. Readers should not infer determinacy from the inequality without checking these conditions.

## 3. Worked comparison

Let $\beta=.99$, $\kappa=.1$, $\sigma=1$, $\phi_x=0$. With $\phi_\pi=1.5$, the benchmark expression is $.1(.5)=.05>0$; with $\phi_\pi=.8$, it is $.1(-.2)=-.02<0$. In the canonical equilibrium these correspond to active and passive responses under the standard determinacy analysis. The negative sign is **not** a statistical prediction of inflation exploding at a known rate. It means the benchmark model may not have a unique bounded equilibrium selected by the policy rule.

If instead $\phi_\pi=.95$ and $\phi_x=.6$, the expression becomes $.1(-.05)+.01(.6)=.001>0$. This shows why it is wrong to apply a bare one-for-one criterion without recognizing the output response and the exact model specification. All values are synthetic; no central bank's actual coefficient has been estimated.

## 4. Distinguish determinacy, optimality and credibility

A determinate equilibrium is not necessarily welfare optimal. A very aggressive inflation response can create undesirable output volatility with supply shocks, even if it rules out self-fulfilling paths. A desirable optimal rule can involve history dependence, interest-rate smoothing, state contingency, and responses to forecasts rather than current inflation alone. A **credible rule** is one agents believe will be implemented under different contingencies; a mechanically specified rule with no institutional enforcement may not shape expectations in practice.

A real policymaker also confronts the effective lower bound, natural-rate uncertainty, structural changes, measurement error, fiscal solvency and exchange-rate spillovers. If the inferred output gap is wrong, reacting to it can worsen stabilization. If the real natural rate falls sharply, a low nominal rate may still be restrictive. These complications make welfare-based model comparisons and robust policy design necessary.

## 5. Questions and sources

**Exercise A.** If inflation rises by 1 percentage point while $\phi_\pi=1.25$, by how much does the nominal rate change when other inputs are fixed? Answer: 1.25 percentage points. If expected inflation also rises by one point, the anticipated real-rate change is roughly 0.25 points, ignoring other effects.

**Exercise B.** For $\beta=.98$, $\kappa=.2$, $\phi_\pi=.9$, find the minimum $\phi_x$ that makes the benchmark expression positive. Solve $.2(-.1)+.02\phi_x>0$, so $\phi_x>1$. The strict bound applies only to the stated simple model and coefficient convention.

**Sources:** Taylor (1993), [*Discretion versus Policy Rules in Practice*](https://doi.org/10.1016/0167-2231(93)90009-L) (original 1993 publication DOI; publisher access may be restricted); Woodford, [*Interest and Prices*](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices); Giannoni and Woodford, [*Optimal Interest-Rate Rules*](https://www.nber.org/papers/w9419). See the [2026 chapter](../chapters/2026.md), [New Keynesian IS](new-keynesian-is.md) and [New Keynesian Phillips](new-keynesian-phillips.md). Editorial state: substantially revised teaching note, not an independent theorem audit.


## 6. Deriving the forward-looking system rather than relying on a slogan

Use the disturbance-free system with $\sigma>0$, $\kappa>0$, and a contemporaneous instrument rule $i_t=\phi_\pi\pi_t+\phi_xx_t$. Rearrange the IS equation to isolate expected next-period activity and inflation:

$$
E_tx_{t+1}=(1+\phi_x/\sigma)x_t+(\phi_\pi/\sigma)\pi_t-\sigma^{-1}E_t\pi_{t+1}.
$$

The NKPC implies $E_t\pi_{t+1}=(\pi_t-\kappa x_t)/\beta$. Substitution gives a transition matrix $E_tz_{t+1}=Az_t$ for $z_t=(x_t,\pi_t)'$:

$$
A=\begin{pmatrix}
1+\phi_x/\sigma+\kappa/(\sigma\beta)&(\phi_\pi-1/\beta)/\sigma\\
-\kappa/\beta&1/\beta
\end{pmatrix}.
$$

Both output and inflation are forward-looking variables in this simple formulation. A unique bounded solution around steady state requires an appropriate configuration of the eigenvalues of $A$ (outside the unit circle under the usual forward-solution convention and regularity assumptions), not just an inspection of a nominal-rate response coefficient. This matrix also clarifies why adding lagged interest-rate adjustment, capital or fiscal variables changes the problem's dimension and characteristic roots.

**Numerical check.** For $\sigma=1$, $\beta=.99$, $\kappa=.1$, $\phi_\pi=1.5$ and $\phi_x=0$, the approximate matrix is $((1.1010,.4899),(-.1010,1.0101))$. Its eigenvalues are complex with modulus approximately $\sqrt{\det A}\approx\sqrt{1.1616}\approx1.0778$, illustrating an active rule in this elementary configuration. Determinacy still depends on correct classification of state and jump variables and on excluding explosive paths.

## 7. A rule in a changed economic regime

The policy coefficient is not a sufficient statistic for stabilization across regimes. At a nominal lower bound, the actual rule can be piecewise: the rate cannot respond freely in every state. If expected inflation becomes unanchored because fiscal backing is doubtful, the price level may depend on fiscal valuation of nominal liabilities. When policymakers use a real-time estimate of the output gap, data revisions can make a seemingly “optimal” contemporaneous response act on mistaken information. A good policy-rule study therefore includes measurement noise, regime switching, fiscal consistency, and robustness to parameter uncertainty rather than using one parameter threshold as a policy scorecard.
