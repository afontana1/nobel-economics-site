---
slug: stochastic-discount-factor
title: "Stochastic discount factors: intertemporal marginal rates of substitution and priced risk"
status: substantial-first-pass-unreviewed
revision: v3.8
related_prize_years: [1997, 2013]
---

# Stochastic discount factors: intertemporal marginal rates of substitution and priced risk

**Definition and scope.** A stochastic discount factor (SDF), or pricing kernel, is a random variable $m_{t+1}$ that values a payoff $X_{t+1}$ through $P_t=E_t[m_{t+1}X_{t+1}]$, using an expectation conditional on information at the pricing date. An SDF is not necessarily a single investor's actual consumption-growth ratio, an observed discount rate, or a probability distribution. In complete frictionless markets with strictly positive state prices a strictly positive kernel exists. In incomplete markets many kernels can price the traded payoffs, and an arbitrary fitted kernel may not be positive.

## 1. Derive the consumption-based kernel

Consider an investor choosing today's consumption $c_t$ and tomorrow's state-dependent consumption. Preferences are $u(c_t)+\beta E_t[u(c_{t+1})]$ with differentiable, increasing, concave utility. Buying one extra unit of an asset at cost $P_t$ reduces $c_t$ by $P_t$ but adds its state-contingent payoff $X_{t+1}$. The first-order condition for an interior optimal holding is

$$
-P_t u'(c_t)+\beta E_t[u'(c_{t+1})X_{t+1}]=0.
$$

Rearranging gives

$$
P_t=E_t[m_{t+1}X_{t+1}],\qquad m_{t+1}=\beta\frac{u'(c_{t+1})}{u'(c_t)}.
$$

For CRRA utility, $u'(c)=c^{-\gamma}$, hence $m=\beta(c_{t+1}/c_t)^{-\gamma}$. High marginal utility in bad consumption states means those payoffs receive greater prices. This Euler-equation interpretation requires a marginal investor, appropriate trading and interiority assumptions; it need not describe every household, and market segmentation or constraints can break the representative-agent interpretation. This is the economic rather than merely algebraic route to the kernel.

For a traded asset with gross return $R_{t+1}=X_{t+1}/P_t$, dividing the pricing equation by its price yields the central testable moment:

$$
1=E_t[m_{t+1}R_{t+1}].
$$

A risk-free gross return $R_f$ satisfies $R_f E_t[m]=1$, so the mean kernel is $1/R_f$. Subtract $E[m]E[R]$ from the risky-return equation:

$$
E_t[R]-R_f=-R_f\operatorname{Cov}_t(m,R).
$$

The expected premium is positive when the asset pays relatively poorly in states of high marginal utility (negative covariance). The result is about covariance with the *pricing kernel*, not necessarily covariance with aggregate consumption in every practical model.

## 2. A fully specified two-state market

A stock costs 100 and pays 120 in an up state or 90 in a down state one period later; a risk-free investment grows by $R_f=1.05$. The physical probabilities are $0.6$ and $0.4$. For this teaching market, no-arbitrage state prices are each $0.5/1.05=0.476190476$; the derivation appears in [state prices](state-price-density.md). Converting state prices into an SDF divides each state price by its physical probability:

$$
m_u=\frac{0.476190476}{0.6}\approx0.793651,\qquad m_d=\frac{0.476190476}{0.4}\approx1.190476.
$$

Then $E[m]=0.6(0.793651)+0.4(1.190476)=0.952381$ and $E[mS_1]=100$. The stock's gross return is 1.2 or 0.9, with $E[R]=1.08$; the premium of three percentage points is compensated by $\operatorname{Cov}(m,R)=1-E[m]E[R]\approx-0.028571$. The SDF is larger in the down state, consistent with the intuition that insurance against bad outcomes is valuable. All figures are synthetic, not estimates of an actual traded market.

## 3. Restrictions from return data

Apply Cauchy–Schwarz to the covariance identity. Writing $\sigma$ for standard deviation, the magnitude of a risk premium is bounded by $R_f\sigma(m)\sigma(R)$, so

$$
\frac{\sigma(m)}{E[m]}\geq\frac{|E[R]-R_f|}{\sigma(R)}.
$$

This Hansen–Jagannathan-style lower bound says that the market Sharpe ratio limits how *smooth* an admissible kernel can be. In our two-state market $\sigma(R)=\sqrt{0.6(0.4)}(1.2-0.9)\approx0.14697$, giving a lower bound near $0.194404$ on $\sigma(m)$, attained in this one-risky-asset two-state example. A candidate consumption model whose fitted SDF is too stable cannot price all the observed return premia. Estimating such bounds requires assumptions about sample moments, measurement errors and return availability; an algebraic lower bound is not a directly observed welfare loss.

## 4. A second example: what risk-neutral probabilities change

Suppose the same state prices hold but the physical up probability becomes 0.8 instead of 0.6. Risk-neutral up probability remains 0.5 under unchanged *security prices*, but $m_u=0.476190/0.8=0.595238$ and $m_d=0.476190/0.2=2.380952$. This teaches a crucial distinction: risk-neutral probabilities incorporate pricing of risk and are not ordinary frequencies. The larger SDF in the now rarer down state compensates for its greater marginal price per physical occurrence. One must not estimate the risk premium by replacing physical probabilities with the risk-neutral ones.

## 5. Model checking, empirical evidence and failures

Testing a kernel requires a declared payoff universe and an information set. Its sample pricing errors $\widehat E[mR_i]-1$ are joint moments, potentially estimated using [GMM](generalized-method-of-moments.md). Return series may have stale prices, survivorship selection, bid–ask bounce and time-varying risk exposures. Treating an estimated consumption series as the investor's marginal utility adds aggregation and preference assumptions. An unsuccessful model can reflect wrong preferences, incomplete markets, changing opportunities, measurement error, or genuinely violated equilibrium conditions: the moments alone do not distinguish these mechanisms.

The no-arbitrage theorem concerns existence of positive linear prices under particular finite-state regularity conditions; it does not claim the economic SDF must be the CRRA ratio, or that markets are efficient in Fama's informational sense. When markets are incomplete, projecting a candidate kernel onto traded-payoff space can give the same asset prices as several economically different underlying kernels. Outside finite-state settings, admissibility, integrability and trading-strategy restrictions matter.

## 6. Solved assessment and counterexample

**Problem A.** A risk-free gross return is 1.10. What is the conditional mean SDF? **Solution:** $E_t[m]=1/1.10=0.909091$. It is *not* necessarily the realized kernel in every state. A constant kernel could price the bond, but could fail to price risky assets with premia.

**Problem B.** In a two-state market $P(u)=P(d)=0.5$, state prices are 0.4 and 0.5, and the payoff is 20 in $u$, zero in $d$. **Solution:** $m=(0.8,1.0)$ and price $0.4(20)=8$. The risk-free gross return is $1/(0.4+0.5)=1.111111$. The physical expected payoff is 10, so the expected gross return is $10/8=1.25$.

**Failure case.** A proposed fitted kernel that takes negative values may reproduce some moment equations but cannot be interpreted as a positive state-price density in a finite-state frictionless economy with freely traded Arrow payoffs. Conversely, positive kernels can differ on unspanned states, so passing a short list of tests cannot establish a unique household consumption mechanism.

## Additional distinction: conditional versus unconditional restrictions

The pricing equation is conditional on the information set available at the trade date. Replacing $E_t[mR]=1$ with $E[mR]=1$ loses information: an unconditional test may fit in the aggregate while failing systematically after a recession indicator or a policy announcement. For an instrument $z_t$ measurable at $t$, the conditional restriction implies $E[z_t(mR-1)]=0$ when moments exist. This is how empirical models can generate multiple restrictions from the same return series. A researcher must choose instruments without searching over hundreds of indicators until an attractive specification appears. Overidentification checks may reject a proposed model but cannot prove an accepted SDF is uniquely correct.

In the two-state example, the SDF standard deviation is $\sqrt{0.6(0.4)}(1.190476-0.793651)\approx0.194404$; dividing by mean $0.952381$ yields a coefficient of variation of about $0.204124$. The stock's Sharpe ratio is $0.03/0.146969\approx0.204124$, consistent with the bound. Equality comes from the particular two-state spanning structure; with more independent sources of risk, the SDF may vary in ways uncorrelated with the one observed return. That unpriced-direction variation is why a single observed return cannot reveal every state price or marginal utility component.


## 7. Research lineage, provenance and further reading

The consumption Euler equation is associated with intertemporal choice and the modern asset-pricing work of Lucas; Harrison and Kreps (1979) develop rigorous no-arbitrage reasoning; Hansen and Jagannathan (1991) characterize return-implied restrictions on discount factors. These are distinct contributions. Primary publication records: [Harrison–Kreps (1979)](https://doi.org/10.1016/0022-0531(79)90043-7), [Hansen–Jagannathan (1991)](https://doi.org/10.1086/261749), and the [2013 Nobel research context](../chapters/2013.md). Related concepts are [no-arbitrage](no-arbitrage.md), [state-price density](state-price-density.md), [risk-neutral pricing](risk-neutral-pricing.md), and [present-value pricing](present-value-asset-pricing.md).

**Source-by-claim boundary:** cited research establishes its own theorem or empirical question; the numerical states, probabilities and exercises here were designed for this article. No original-paper data are replicated. Mathematical illustrations are subject to the Version 3.8 calculation checks, not independent scholarly peer review.
