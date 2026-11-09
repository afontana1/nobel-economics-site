---
slug: new-keynesian-is
title: "New Keynesian dynamic IS equation"
status: deep-concept-revision-unreviewed
related_prize_years: [2026, 1995, 2004, 2011]
revision: v2.8
---

# The New Keynesian IS equation: why expected future real rates influence demand today

**Definition.** The dynamic IS relation is an intertemporal demand equation derived from optimizing household choices in a particular macroeconomic equilibrium. It connects the current **output gap** to expected future gaps and the difference between the actual expected real interest rate and the rate consistent with flexible-price equilibrium. It is neither the old Keynesian cross nor a law that every future policy announcement must boost current GDP.

## 1. Objects, timing and assumptions

Let $x_t$ denote the log deviation of output from the model's natural output level, $i_t$ a one-period nominal policy rate deviation, $E_t\pi_{t+1}$ expected inflation over the same period, and $r_t^n$ the corresponding natural real rate. The substitution parameter is $\sigma>0$, usually the inverse intertemporal elasticity in a representative-household CRRA model. The basic equation is:

$$
x_t=E_tx_{t+1}-\frac{1}{\sigma}\big(i_t-E_t\pi_{t+1}-r_t^n\big).
$$

The term in parentheses is an expected **real-rate gap**. Real rates must be measured over the same horizon as the nominal rate, and the natural rate is an equilibrium object—not a survey observation nor the nominal policy target. In this normalization, a positive real-rate gap depresses current demand compared with the expected next-period gap.

## 2. Derivation from the consumption Euler equation

Take an optimizing representative consumer with log utility or more general CRRA preferences, access to one-period nominal bonds, rational expectations and an interior optimum. The nominal-bond condition is:

$$
1=\beta(1+i_t)E_t\left[\frac{u'(c_{t+1})}{u'(c_t)}\frac{P_t}{P_{t+1}}\right].
$$

Log-linearizing under standard approximations gives $\widehat c_t=E_t\widehat c_{t+1}-\sigma^{-1}(\widehat i_t-E_t\pi_{t+1}-\widehat r_t^{\mathrm{pref}})$. To turn a consumption equation into an *output-gap* equation, one additionally needs assumptions about market clearing, consumption's share of demand, government purchases, investment, equilibrium labor supply, and shocks. Subtracting the flexible-price counterpart yields the gap form above. Not every representative-consumer economy has exactly that reduced form; investment and fiscal shocks often introduce additional terms.

Iterating $H$ periods forward gives:

$$
x_t=E_tx_{t+H}-\frac1\sigma\sum_{j=0}^{H-1}E_t\big(i_{t+j}-\pi_{t+j+1}-r^n_{t+j}\big).
$$

The equation shows *where forward guidance enters*: the expected path of real rate gaps matters today. It does **not** establish that policymakers can change one future rate while holding future inflation, output and beliefs fixed. All expectations are jointly determined in an equilibrium, and terminal conditions are substantive assumptions, not bookkeeping.

## 3. Worked two-period example

Assume $\sigma=2$, a terminal expected output gap of zero and two expected real-rate gaps of 100 basis points (0.01). Then $x_t=-\frac12(.01+.01)=-.01$: current demand is 1% below the natural benchmark in the linear approximation. If credible news reduces only the second gap to zero, the new current gap is $-.005$. The predicted shift is **+0.5 percentage point**, conditional on a controlled expectations exercise. It is not a quantitative statement about actual Federal Reserve guidance. If the same news raises expected future inflation or alters the natural rate, those reactions must also enter the calculation.

A related one-period example sets $E_tx_{t+1}=0$, $r_t^n=0$, $\sigma=1$ and real policy gap $+0.02$. The predicted gap is $-0.02$. If an output gap were already negative due to a separate financial shock, additional spread or credit terms might be required; treating the policy rate as the household's actual borrowing rate would fail.

## 4. What an empirical test would require

A central bank's announced rate path is endogenous to its forecast of inflation and activity. A recession may produce **both** a rate cut and weak demand; regressing GDP on rates without a shock-identification strategy can yield the wrong sign. High-frequency surprises around announcements, survey expectation revisions and structural VARs provide different pieces of evidence, but each comes with limits. The natural interest rate and output gap are unobserved, estimates may be revised, and household expectations need not match a representative model's conditional expectations.

Heterogeneous-agent New Keynesian research highlights distributional transmission: mortgagors, renters, liquid savers, indebted firms and unemployed workers may react through different channels. In complete markets the simple Euler relation is coherent; in incomplete markets the aggregate consumption response may involve transfers, earnings and wealth changes not summarized by a single $\sigma$.

## 5. Misconceptions, extensions and source map

The relation is sometimes called a “demand curve,” but a positive nominal rate need not mean contraction if expected inflation and the natural rate are even higher. Nor does a low interest rate prove monetary policy is loose. A credible policy rule is a function of economic conditions, not necessarily a fixed future interest-rate promise. An effective lower bound changes which expected rate paths are feasible. The forward-guidance puzzle concerns excessive effects of distant rate changes in some representative-agent calibrations, not a mathematical error in the one-period Euler condition.

**Exercises.** (1) With $\sigma=2$, $E_tx_{t+1}=.01$ and a real-rate gap of .02, calculate $x_t=0$. (2) With a five-quarter horizon and each real rate gap .004, terminal output gap zero, the naive path sum gives $x_t=-.01$ when $\sigma=2$. What condition makes this exercise misleading? Future real-rate gaps must be consistent with inflation, income, credibility and policy equilibrium, rather than set independently.

**Sources:** Woodford, [*Interest and Prices*](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices) (2003); Giannoni and Woodford, [NBER 9419](https://www.nber.org/papers/w9419); the [2026 research chapter](../chapters/2026.md). See [intertemporal Euler equation](euler-equation.md), [New Keynesian Phillips curve](new-keynesian-phillips.md), [Taylor principle](taylor-principle.md) and [forward guidance](forward-guidance.md). All calculations are synthetic; exact aggregation requires specialist review.


## 6. Solving a joint policy-and-demand equilibrium

To see why expectations cannot be treated as arbitrary inputs, combine a one-period terminal IS equation $x=-\sigma^{-1}(i-r^n)$ with a Phillips curve $\pi=\kappa x+u$ and policy rule $i=r^n+\phi_\pi\pi+\phi_xx$. Expected next-period gaps and inflation are set to zero as an explicit terminal condition. Substituting the rule into IS gives $x=-\sigma^{-1}(\phi_\pi\pi+\phi_xx)$. Using $\pi=\kappa x+u$ yields:

$$
x=-\frac{\phi_\pi u}{\sigma+\phi_x+\phi_\pi\kappa},\qquad
\pi=\frac{(\sigma+\phi_x)u}{\sigma+\phi_x+\phi_\pi\kappa}.
$$

This illustrates a complete small equilibrium conditional on the terminal simplification. With $u=.02$, $\sigma=1$, $\phi_\pi=1.5$, $\phi_x=.5$ and $\kappa=.5$, output is $-1.333\%$ and inflation is $+1.333\%$ in the log-gap normalization. Changing $\phi_\pi$ affects both the policy instrument and private-sector quantities. The real experiment is not changing $i$ holding $\pi$ forever fixed; the expected nominal/real decomposition changes endogenously.

This closed-form solution is *not* a proof of determinacy in an infinite-horizon rational-expectations economy. The terminal exercise eliminates the forward-looking roots by assumption. A complete multi-period model solves the expectation system and imposes suitable boundary and monetary/fiscal conditions.

## 7. Demand shocks, fiscal disturbances and imperfect pass-through

In a more realistic specification, household preferences can introduce an autonomous demand disturbance, government purchases change private consumption's share of total output, and credit spreads create a wedge between policy rates and rates paid by borrowers. If a policy announcement lowers the short rate while bank lending spreads rise, the effective intertemporal price for constrained households may not fall at all. A model with investment also requires a capital Euler equation and adjustment costs; GDP and consumption gaps need not move identically.

**Policy-design exercise.** Suppose the nominal policy rate falls one percentage point, but expected inflation also falls one point, with the natural rate unchanged. The approximate real-rate gap is unchanged; the simple IS equation by itself predicts no direct substitution effect. Explain how an adverse economic-information signal could still lower demand through expected future income. This is a counterexample to the slogan “lower rates always stimulate.”
