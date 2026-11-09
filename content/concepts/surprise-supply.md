---
slug: surprise-supply
title: "Surprise supply: expected prices and temporary output deviations"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1995, 2004]
---

# Surprise supply: expected prices and temporary output deviations

## Core idea and its limits

A **surprise-supply** relation links short-run real output or employment to unexpected changes in the aggregate price level, typically written as output above its natural level when actual prices exceed prices anticipated at the time firms and workers made decisions. It is closely associated with Lucas-style imperfect information and natural-rate rational expectations. The same algebraic curve can also be used to summarize alternative frictions, but its causal interpretation then changes. A slope relating output to inflation *surprises* is not a permanent tradeoff between inflation and unemployment.

In a fully anticipated monetary expansion, wage bargains, contracts and prices may adjust so that inflation rises without a lasting output gain in a rational-expectations equilibrium. A surprise can cause transitory output changes, but policymakers cannot repeatedly exploit the same predictable mistake if agents correctly learn their incentives. Other business-cycle theories generate short-run real changes through sticky prices, wealth, credit or adjustment costs; a reduced-form relation alone cannot distinguish among them.

## Lineage and scope

Lucas (1972) developed a model in which dispersed agents observe local prices and infer aggregate nominal shocks imperfectly; his 1973 work studied international output–inflation evidence. Kydland and Prescott (1977) later analyzed optimal-plan inconsistency when expectations respond endogenously to announced policy. Barro and Gordon (1983) supplied a particularly tractable policy inflation-bias application. None of these sources establish that a single estimated supply coefficient is invariant across historical monetary systems. See [Lucas signal extraction](lucas-signal-extraction.md), [time consistency](time-consistency.md) and the [1995 chapter](../chapters/1995.md).

## Formal aggregate supply benchmark

Let $y$ be log real output, $y^n$ its natural log level, $p$ the log price level, and $p^e$ the price expectation formed before the shock. A simplified surprise-supply equation is

$$
y-y^n=\alpha(p-p^e)+u,\quad\alpha>0,
$$

where $u$ is an independent real supply disturbance. Holding $u=0$, actual prices 2 log percentage points above previously expected prices raise output by $2\alpha$ in corresponding log units. The coefficient $\alpha$ can reflect how agents interpret price signals or another specified adjustment mechanism. It should not be treated as a universal technology constant.

If monetary policy determines aggregate nominal demand through $m=p+y$ in a simple quantity identity with velocity normalized and held fixed, substitute $p=m-y$ into supply:

$$
(1+\alpha)y=y^n+\alpha(m-p^e)+u,\quad
 y=\frac{y^n+\alpha(m-p^e)+u}{1+\alpha}.
$$

This form shows the short-run response of $y$ to *unexpected nominal demand* when $p^e$ is predetermined. If the entire $m$ increase is expected and private agents adjust $p^e$ consistently, the output effect disappears in the simplified long-run equilibrium. The accounting $m=p+y$ is a normalization for teaching, not an assertion that real-world velocity is constant.

## Solved example 1: surprise-price response

Take $\alpha=0.5$, $u=0$, expected price-level log $p^e=4.00$ and observed $p=4.04$. Then $p-p^e=0.04$ and $y-y^n=0.02$ log points. Relative to its natural level, output is approximately 2% higher (exactly $e^{0.02}-1\approx2.020\%$). If price inflation had been fully expected so $p^e=4.04$, the same realized price level would generate no surprise-driven output gap. Do not confuse the price level $p$ with the inflation rate $\pi=\Delta p$.

## Solved example 2: a nominal demand shock

Let $y^n=0$, $\alpha=1$, $p^e=0$, $u=0$. If nominal demand innovation is $m=0.06$, the reduced form gives $y=0.06/2=0.03$ and the identity implies $p=m-y=0.03$. Thus output and the price level each rise 0.03 log points. If the same permanent 0.06 shift becomes fully anticipated, the rational-expectations benchmark has $y=0$, $p^e=p=0.06$. The difference is *information timing*, not an arbitrary distinction between good and bad money creation.

## A counterexample: supply shocks and policy changes

Suppose $u=-0.03$ because productive capacity falls. With $\alpha=0.5$ and no price surprise, output falls by 0.03 log points. The model can generate declining output without any monetary surprise. Similarly, nominal price rigidity can lead output to change after a perfectly observed monetary policy innovation, because contracts prevent immediate adjustment. Neither phenomenon is explained by agents mistaking local prices for aggregate inflation. The model therefore requires competing explanations and cannot simply be labeled proven by the existence of a Phillips curve.

A credible policy rule changes the stochastic process people forecast. Under the Lucas critique, parameters of a reduced-form output-inflation regression can shift when the policy environment changes and agents alter pricing decisions. Estimating $\alpha$ from one period and using it uncritically to simulate permanent new policy will generally mix structural and policy-sensitive quantities. The actual impact can also depend on unemployment rates, financial distress and asymmetric information across firms.

## Empirical identification and policy relevance

A good empirical design measures expectations *before* shocks become public, separates supply shocks from nominal demand surprises and tests whether forecasts use available information. Common proxies include survey forecasts, market surprises around policy announcements, sectoral prices and revisions to official data, each with limitations. The forecaster surveyed may not be the firm adjusting production; published price indexes are revised; policy surprises may carry information about future fundamentals. Therefore even a strong regression between surprise inflation and output does not by itself establish the Lucas information mechanism.

Welfare effects depend on distribution. Workers locked into nominal wages, borrowers with fixed debt and exporters with foreign receipts experience different effects of inflation surprises. Surprise inflation can redistribute wealth without creating a lasting aggregate output benefit; conversely, stabilizing real activity in a recession can matter in models with nominal rigidity. The natural output level is also latent and may change after technology, population or financial shocks.

## Sources linked to claims

- [Lucas (1972), *Expectations and the Neutrality of Money*](https://doi.org/10.1016/0022-0531(72)90142-1): local information and monetary nonneutrality from unexpected nominal changes.
- [Lucas (1973), *Some International Evidence on Output–Inflation Tradeoffs*](https://www.aeaweb.org/aer/top20/63.3.326-334.pdf): evidence and dependence of behavior on nominal variability.
- [Kydland and Prescott (1977), *Rules Rather than Discretion*](https://doi.org/10.1086/260580): policy incentives and private expectations, distinct from the purely reduced-form supply slope.

## Assessment with complete solutions

**Exercise 1.** If $\alpha=0.4$, $p-p^e=0.05$ and $u=0$, what is $y-y^n$? **Solution:** $0.4(0.05)=0.02$ log points.

**Exercise 2.** With $y^n=p^e=u=0$, $\alpha=2$, $m=0.09$, solve for output and prices. **Solution:** $y=2(0.09)/3=0.06$ and $p=m-y=0.03$.

**Exercise 3.** If expected and actual inflation both rise permanently by 2 points, does this relation predict permanently higher output? **Solution:** no; with zero surprise and unchanged real shock, output returns to $y^n$ in this benchmark.

## A rule-based forecast and rational expectations

Let aggregate nominal demand innovations be $m=m^e+\varepsilon$, with $\mathbb E_{t-1}\varepsilon=0$, and let $u=0$. Under the normalized identity $m=p+y$ with predictable natural output $y^n$, a rational prior that anticipates $m^e$ gives $p^e=m^e-y^n$. Substituting into the reduced form yields

$$
y-y^n=\frac{\alpha}{1+\alpha}\varepsilon,\qquad
p-p^e=\frac{1}{1+\alpha}\varepsilon.
$$

Only the innovation $\varepsilon$ changes real output in this particular closure. If $\alpha=1$ and a zero-mean nominal demand shock realizes at $0.04$, output rises $0.02$ log points and prices surprise by $0.02$. Importantly, an activist policymaker who tries to generate a predictable positive $\varepsilon$ each period contradicts the assumption that it is a rationally unforecastable innovation. The distinction between forecastable levels and genuinely unexpected disturbances is central to interpreting historical monetary-policy regressions.

## Editorial limitations

The model and all numbers are original synthetic teaching examples, **not peer-reviewed** empirical results. Checking policy invariance, dynamics, monetary transmission and welfare requires deeper original-paper analysis and contemporary evidence before public publication.
