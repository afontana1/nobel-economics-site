---
slug: quality-step-growth
title: "Quality-step growth: Poisson innovation, log growth, and creative destruction"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2025, 2018]
---

# Quality-step growth: Poisson innovation, log growth, and creative destruction

## Definition and distinction from product variety

**Quality-step growth** represents technological improvement as discrete innovations that raise the productivity or quality of an existing product line by a factor greater than one. An improved product can displace its predecessor: it is a *vertical* innovation rather than an extra horizontal variety. When discoveries occur at uncertain dates, a stochastic arrival process is a convenient teaching model. It separates the *size* of each improvement from the *frequency* of discoveries.

Aghion and Howitt's creative-destruction framework explains how expected monopoly profits, research labor, and the threat of replacement can determine innovation incentives. Grossman and Helpman develop quality ladders across product sectors. The simple Poisson process below illustrates the stochastic mathematics, not the complete economic equilibrium of either paper. See the [2025 Nobel chapter](../chapters/2025.md), [creative destruction](creative-destruction.md), [expanding-variety technology](expanding-variety-technology.md), and [research appropriability](research-appropriability.md).

## The arrival process and its interpretation

Let $N_t$ count successful innovations by time $t$ and suppose innovations arrive as a homogeneous Poisson process with rate $\lambda>0$ per year. Each innovation multiplies productivity by $\gamma>1$, and the initial productivity is $A_0>0$. Then

$$
 N_t\sim\operatorname{Poisson}(\lambda t),
 \qquad A_t=A_0\gamma^{N_t}.
$$

Since $\log A_t=\log A_0+N_t\log\gamma$ and $\mathbb E[N_t]=\lambda t$, expected **log productivity** grows according to

$$
\mathbb E\left[\log\left(\frac{A_t}{A_0}\right)\right]
=\lambda t\log\gamma.
$$

Thus the expected logarithmic growth rate is $\lambda\log\gamma$. That is not generally the same as the growth rate of expected **levels**. The Poisson probability generating function gives $\mathbb E[s^{N_t}]=e^{\lambda t(s-1)}$, hence

$$
 \mathbb E[A_t]=A_0e^{\lambda t(\gamma-1)}.
$$

The level expectation therefore grows at rate $\lambda(\gamma-1)$, which exceeds $\lambda\log\gamma$ when $\gamma>1$. The difference reflects convexity and should not be hidden by calling both expressions simply 'expected growth.' If innovation steps are small, $\log\gamma\approx\gamma-1$, making the difference relatively modest.

## Solved example 1: expected log growth versus expected levels

Assume $\lambda=2$ innovations per year, $\gamma=1.05$, and $t=3$. Expected count is $\lambda t=6$. Expected log gain is $6\log(1.05)\approx0.29274$ (29.27 log points). The expected *level* multiplier is $e^{2\times3\times0.05}=e^{0.3}\approx1.34986$. These are different quantities: applying $e^{0.29274}$ to $A_0$ would describe the geometric-mean multiplier, not the arithmetic expectation of productivity levels. No claim is made that real industrial innovations have identical 5% step sizes.

## Solved example 2: likelihood of no discovery

Suppose the innovation rate is $\lambda=0.5$ per year. Over a four-year horizon the expected innovation count is 2, but the probability of *no* successful invention is $\Pr(N_4=0)=e^{-2}\approx13.53\%$. The probability of at least one invention is $1-e^{-2}\approx86.47\%$. Average arrival rates therefore do not ensure smooth year-by-year progress. A firm facing financing constraints may be unable to survive a long spell without a successful innovation even when the expected research payoff appears positive.

## How endogenous research would change the model

Taking $\lambda$ as fixed makes the Poisson process an **exogenous** statistical representation. An innovation-based growth model instead connects the arrival intensity to research effort, technology and incentives. For instance, a pedagogic relation $\lambda(r)=\eta r$ with $\eta>0$ and costly research $r$ suggests that more research increases the hazard of discovery. But the value of inventing today depends on future product-market profits and how rapidly a later innovator may replace the invention. A high future replacement hazard can shorten current monopoly rents and reduce present research incentives.

In a full Schumpeterian model, the private desire to replace incumbents can create a **business-stealing** effect. At the same time, innovators may not capture benefits that their improved designs create for later research. As a result, decentralized innovation can be too fast or too slow relative to a social benchmark, depending on the model's parameters. The presence of creative destruction alone does not prove that every research subsidy improves welfare.

## Counterexample: identical quality jumps cannot describe every industry

A single identical $\gamma$ assumes every breakthrough improves productivity by the same proportion. Real innovations vary greatly in value, arrive in clusters, depend on complementary investments and sometimes fail. A medical discovery may reduce morbidity without proportionately increasing measured output; a product redesign may raise marketing quality while reducing durability. Counting every patent as one Poisson step ignores such differences. Research programs can also share common shocks that violate independent-increment assumptions.

Another boundary appears when several inventions must be combined to improve productivity. Discoveries may arrive separately but have no value until a compatible manufacturing platform exists. The simple multiplicative process overstates short-run realized growth if adoption is delayed. Industry-level quality ladders can accommodate more structure, including heterogeneity and international technology diffusion, but those extensions require additional assumptions.

## More than one sector

In a multi-industry economy, innovations need not occur at the same hazard in every product line, and improvements can differ in their quality increments. Aggregate growth then depends on how sectoral outputs are weighted and on changes in those weights through time. An average arrival intensity may hide rapid churn in software and slow advances in infrastructure. This complicates direct inference from a single national patent count or a single aggregate productivity series. Even a correctly specified Poisson model for one sector can fail when innovators enter, leave, or coordinate across technologies.

## Evidence, policy and labor-market implications

Researchers might estimate innovation hazards from product-level quality changes, patent outcomes, clinical approvals, or technological performance measures. These series require careful correction for changes in patenting rules, product classification and survivorship. Firms with greater expected growth invest more in R&D, so the correlation between spending and successful innovations is not automatically causal. Policy evaluations using research grants or tax incentives need to measure additional research and subsequent product quality, not only filings.

Quality improvements can raise consumer welfare while reducing the profits or employment of displaced producers. Labor displacement and retraining costs, intangible-asset ownership, patent rents, and competition-policy enforcement affect the distribution of benefits. A growth rate calculated from expected log productivity alone does not address those transitional welfare costs.

## Source-to-claim map

- [Aghion and Howitt (1992), *A Model of Growth Through Creative Destruction*](https://www.nber.org/papers/w3223): economic incentives, innovation rents and obsolescence in a growth model.
- [Grossman and Helpman (1991), *Quality Ladders in the Theory of Growth*](https://doi.org/10.2307/2298044): repeated vertical improvements across sectors.
- [Jones (1995), *R&D-Based Models of Economic Growth*](https://doi.org/10.1086/262002): model restrictions and long-run growth concerns relevant to R&D mechanisms.

## Exercises with worked solutions

**Exercise 1.** For $\lambda=1$ and $\gamma=1.1$, find the expected log growth per year. **Solution:** $\log(1.1)\approx0.09531$ log units, while the expected-level growth rate is $0.1$.

**Exercise 2.** With $\lambda=3$ per year, what is the probability of zero discoveries over two years? **Solution:** expected count 6, so $e^{-6}\approx0.002479$, or 0.248%.

**Exercise 3.** Why is $\lambda=\eta r$ alone not a complete endogenous-growth model? **Solution:** it lacks the researcher's cost, profit opportunity, patent life, market equilibrium, research financing, and the rule determining research effort $r$.

## Editorial provenance

This is an **unreviewed teaching article**. Its Poisson identities are textbook probability results. Hypothetical parameter values have no empirical calibration, and the economic implications of complete published growth models need separate scholarly review.
