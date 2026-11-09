---
slug: lucas-signal-extraction
title: "Lucas signal extraction: local prices and aggregate inflation"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1995, 2004]
---

# Lucas signal extraction: local prices and aggregate inflation

## The information problem behind the supply response

**Lucas signal extraction** describes a producer who observes a local nominal price but cannot perfectly tell whether its movement reflects an attractive change in the *relative* price of the product or an economy-wide movement in the aggregate price level. If the producer mistakes a general nominal price rise for improved relative demand, supply can respond temporarily even when anticipated aggregate nominal changes ultimately leave real output unchanged. It is an informational model of aggregate supply, not a claim that all recessions arise from confused firms or that nominal rigidities are irrelevant.

Robert Lucas's 1972 monetary-neutrality model and his 1973 empirical study emphasized how an agent can use partial information rationally. The central idea is Bayesian inference from noisy observations. The textbook Gaussian filtering representation below is a simplified teaching adaptation; it does not replicate every market, timing or monetary specification in Lucas (1972). Connect it to [surprise supply](surprise-supply.md), [rational expectations](rational-expectations.md), and the [1995 Nobel chapter](../chapters/1995.md).

## Formal Gaussian filtering derivation

Let a producer observe a local log-price deviation $s=p+z$. Here $p$ is the aggregate nominal price-level deviation from the producer's prior expectation, and $z$ is the idiosyncratic relative-price component. Assume the two innovations have independent zero-mean normal distributions with variances $\sigma_p^2$ and $\sigma_z^2$. The agent observes $s$ but not $p$ and $z$ separately. Standard normal signal extraction gives

$$
\mathbb E[z\mid s]=\frac{\sigma_z^2}{\sigma_z^2+\sigma_p^2}s,
\qquad
\mathbb E[p\mid s]=\frac{\sigma_p^2}{\sigma_z^2+\sigma_p^2}s.
$$

Define the relative-price signal weight $\theta=\sigma_z^2/(\sigma_z^2+\sigma_p^2)\in[0,1]$. A producer whose supply deviation responds to perceived relative prices might choose $y_j-y_j^n=\beta\mathbb E[z\mid s]$, with $\beta>0$. If the economy normally experiences very volatile aggregate nominal prices, a given local increase receives less weight as a relative-price opportunity. If local relative prices are much noisier, the same increase is more likely to be idiosyncratic.

The expression follows either from the conditional mean of jointly Gaussian variables or linear least-squares projection: $\operatorname{Cov}(z,s)=\sigma_z^2$ and $\operatorname{Var}(s)=\sigma_z^2+\sigma_p^2$, so the projection coefficient is their ratio. The derivative with respect to $\sigma_p^2$ is negative when $\sigma_z^2>0$. This is an inference result, not a direct estimate of an aggregate Phillips-curve slope.

## Solved example 1: a modest relative-price signal

Suppose the nominal price signal is $s=0.10$ log points, aggregate variance is $\sigma_p^2=9$ and local variance is $\sigma_z^2=1$ in common arbitrary variance units. Then $\theta=1/10=0.1$, so the producer's conditional expectation of its relative-price innovation is $0.01$ log points. If $\beta=2$, supply rises by $0.02$ in the model's output units. Most of the nominal increase is interpreted as aggregate inflation because aggregate nominal shocks are comparatively common in this prior distribution.

## Solved example 2: a noisy local market

Keep $s=0.10$ and $\beta=2$ but swap the variances: $\sigma_z^2=9$, $\sigma_p^2=1$. Then $\theta=9/10=0.9$ and expected relative price is $0.09$, implying output response $0.18$ units. The same observed price signal now has a much larger real effect. These numbers illustrate the filtering mechanism; variance magnitudes are not a historical estimate for a country or an industry.

## Counterexample and where inference fails

If the producer directly observes the aggregate price level or receives a perfectly informative monetary-policy announcement before choosing quantity, there is no reason to confuse aggregate inflation with a relative price change in this simplified model. With $\sigma_z^2=0$, every local price movement is aggregate and $\theta=0$. In contrast, sticky nominal wages, contracts or imperfect competition can generate short-run monetary nonneutrality even when firms fully know aggregate inflation; such mechanisms are conceptually distinct from Lucas's signal-extraction channel.

Other deviations include non-Gaussian shocks, persistent innovations, agents who learn parameters over time, common sectoral shocks, heterogeneous information and strategic interactions. Private signals may be correlated through shared suppliers or news sources. The optimal forecast then depends on more than a single variance ratio. A firm with sophisticated inventory data may infer relative demand differently from a household, so aggregating heterogeneous responses is nontrivial.

## Evidence and methodological limits

Lucas (1973) examined international output–inflation relationships, noting that parameters depend on the stochastic environment rather than only preferences and technology. The general lesson is that reduced-form supply slopes need not be policy invariant. Direct testing of signal extraction requires measuring what agents could observe at the time they decided, their forecasts, and separate aggregate and relative shocks. Ex post published inflation statistics do not reconstruct real-time information sets. Survey expectations, sector prices, announcement surprises and high-frequency data may help, but introduce response bias, measurement error and limited external validity.

Modern macroeconomic evidence often finds important roles for sticky information, nominal contracts, credit frictions and sectoral supply shocks. A successful fit of the simple filter to one relationship does not prove signal confusion is the main cause of an economy's output fluctuations. The identification question is whether changing nominal uncertainty causally changes real responses *holding other institutions fixed*—a demanding test.

## Policy interpretation and welfare

Systematic, fully anticipated monetary expansion does not generate the same informational surprise as an unanticipated aggregate shock in this rational-expectations narrative. A central bank improving the clarity and timeliness of aggregate information can reduce price confusion, but may also alter pricing strategies, risk sharing and shock transmission. Workers, small firms and borrowers differ in their information access and ability to adjust contracts. Better communication is not a universal substitute for stabilization policy when nominal prices are sticky or financial constraints bind.

## Sources to inspect

- [Lucas (1972), *Expectations and the Neutrality of Money*](https://doi.org/10.1016/0022-0531(72)90142-1): original imperfect-information monetary equilibrium.
- [Lucas (1973), *Some International Evidence on Output–Inflation Tradeoffs*](https://www.aeaweb.org/aer/top20/63.3.326-334.pdf): empirical interpretation of environment-dependent output–inflation behavior.
- [Kydland and Prescott (1977), *Rules Rather than Discretion*](https://doi.org/10.1086/260580): related but distinct issue of policy incentives and expected responses.

## Assessment and verified answers

**Exercise 1.** If both variances equal 4 and $s=0.08$, find $\mathbb E[z\mid s]$. **Solution:** $\theta=4/(4+4)=0.5$ and expectation is $0.04$.

**Exercise 2.** With $\sigma_z^2=0$, what weight is assigned to relative-price news? **Solution:** $\theta=0$, so the posterior mean relative shock is zero under these maintained assumptions.

**Exercise 3.** Why is a coefficient from a particular inflation period not automatically stable under a new monetary regime? **Solution:** the distribution of aggregate shocks and therefore the filtering weight can change when policy changes.

## Learning when the prior information changes

The filtering weight is not a universal constant. A credible inflation-targeting regime may reduce the variance of aggregate nominal shocks, changing how producers interpret a given local price increase. Conversely, a turbulent monetary environment can make common inflation movements more plausible. The sensitivity to aggregate uncertainty is

$$
\frac{\partial\theta}{\partial\sigma_p^2}=-\frac{\sigma_z^2}{(\sigma_z^2+\sigma_p^2)^2}<0
$$

when relative-price variance is positive. This inequality is a precise comparative-static result in the Gaussian model; it does not imply actual firms observe the variance parameters or update them instantaneously. Learning about the policy regime can itself take years, while published aggregate data arrive with lags and revisions. Large enterprises and small proprietors may receive different signals, so a common representative-agent filter can conceal unequal information quality. These distinctions matter if the manuscript is later used to explain international inflation volatility or forecast disagreement.

## Academic limitations

The Bayesian formulas and examples are synthetic and **not peer-reviewed**. They assume independent Gaussian disturbances, common prior information and a simple output response. An expert should check their mapping to Lucas's original equilibrium and the empirical identification claims prior to publication.
