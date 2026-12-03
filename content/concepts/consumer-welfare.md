---
slug: consumer-welfare
title: "Consumer welfare: expenditure functions, price changes and money metrics"
related_prize_years: [2015, 1998]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Consumer welfare: expenditure functions, price changes and money metrics

**Definition.** Consumer welfare analysis asks how prices, access, product characteristics and policies change the attainable satisfaction of consumers, and how to express some of those changes in monetary units. Standard money-metric measures include compensating variation (CV) and equivalent variation (EV). These measures depend on a preference representation, accessible goods and an expenditure function; they are not automatically identical to observed happiness, rights, capabilities or a social welfare judgment. A decline in market prices can improve measured money-metric welfare while excluding some people from nonmarket goods.

## Expenditure minimization and duality

Let preferences be represented by $u(x)$ and market prices by vector $p\gg0$. A consumer's indirect utility at income $m$ is $v(p,m)=\max_{p\cdot x\le m}u(x)$. The expenditure function solves the dual problem of attaining a target utility at minimum cost:

$$
 e(p,\bar u)=\min_{x\ge0}\{p\cdot x:u(x)\ge\bar u\}.
$$

The expenditure function is nondecreasing in the targeted utility and homogeneous of degree one in prices under standard conditions. For regular interior solutions, Shephard's lemma relates price derivatives to compensated Hicksian demands: $\partial e(p,\bar u)/\partial p_j=h_j(p,\bar u)$. This is the link between observable demand behavior and exact welfare calculations; it requires assumptions on consumer optimization and stable preferences. In real data, taxes, rationing, quality change, credit constraints and households with heterogeneous members complicate this interpretation.

## Compensating and equivalent variation

For a price increase from $p^0$ to $p^1$, with the same nominal income $m$, define $u^0=v(p^0,m)$ and $u^1=v(p^1,m)$. A positive **compensating variation**, interpreted as the extra resources required at new prices to restore original welfare, is

$$
 CV=e(p^1,u^0)-e(p^1,u^1)=e(p^1,u^0)-m.
$$

A positive **equivalent variation**, the amount of money at original prices that would induce the same welfare loss, is

$$
 EV=e(p^0,u^0)-e(p^0,u^1)=m-e(p^0,u^1).
$$

These two values can differ because the cost of achieving a utility level depends on prices and substitution. The sign convention is essential: under a welfare gain, it is common to reverse the interpretation or state signed variation explicitly. An informal consumer-surplus triangle often approximates the monetary change for small price variations; it is not a universally exact measure when income effects matter.

## A fully worked Cobb–Douglas example

Suppose a household has preferences $u(x,y)=x^{0.4}y^{0.6}$, constant income $m=\$2{,}000$, and initial prices $p_x=p_y=1$. The cost-minimizing Hicksian shares equal $0.4$ and $0.6$, and the exact expenditure function has the form $e(p,u)=K u p_x^{0.4}p_y^{0.6}$ for constant $K$. If the price of $x$ rises by 10% with $p_y$ fixed, the exact cost-of-living multiplier is $(1.1)^{0.4}$.

$$
 CV=2000[(1.1)^{0.4}-1]\approx\$77.72,
$$

while $EV=2000[1-(1.1)^{-0.4}]\approx\$74.81$. This is a synthetic utility-based measure; it is not a measured welfare loss of actual consumers. Demand for $x$ changes: the initial Marshallian demand is $0.4(2000)/1=800$ units and the new demand is $0.4(2000)/1.1\approx727.27$ units. Ignoring substitution would misstate the welfare cost. The price-index formula reflects fixed Cobb–Douglas expenditure shares, not a universal elasticity.

## Gains from product quality or new goods

When a policy changes product attributes, measuring a price difference alone is insufficient. A bus may become cheaper but less frequent, or an internet connection may become faster at the same price. A quality-adjusted demand model can estimate willingness to pay, but identification requires credible variation in prices and attributes, plus assumptions about unobserved quality and substitution. New goods introduce a missing pre-introduction price; the welfare gain cannot be inferred solely from expenditures because the item was initially unavailable.

The [2015 Nobel chapter](../chapters/2015.md), following Deaton's work on demand and consumption, links flexible demand systems to empirical welfare analysis. The underlying expenditure-function tradition predates this work; it would be incorrect to credit all money-metric welfare concepts to the authors of one demand system. The [1998 chapter](../chapters/1998.md) provides a broader comparison with capabilities and social choice.

## Incidence, distribution and externalities

Aggregate consumer surplus is not a complete social welfare objective. A price reduction may benefit wealthy households more because they buy more, while a targeted subsidy reaches poorer households. Adding one household's dollar CV to another's implicitly uses equal money weights; a distribution-sensitive evaluation may use different weights or report groups separately. Externalities, producer costs, public finance and tax distortions also matter. [Cost–benefit analysis](cost-benefit-analysis.md) makes these accounting choices transparent; [social welfare functions](social-welfare-function.md) formalize distributional priorities.

Supply effects matter: if a subsidy raises demand and prices, observed recipients may receive less benefit than the face value. An empirical demand curve from one city may not transport to another with different substitutes, income distribution or credit access. Sensitivity analysis should vary elasticity, income effects, product quality and behavioral assumptions rather than report a single precise welfare number.

## Behavioral limits: when revealed preference fails

Reference dependence, defaults and information problems can make observed choices context-dependent. This does not automatically invalidate all demand estimation, but it means the interpretation of money-metric values depends on how preferences are identified. [Behavioral welfare](behavioral-welfare.md) examines cases where inconsistent choices do not reveal one clear welfare ordering. [Capability approach](capability-approach.md) considers opportunities and social constraints even when a market-based money measure is difficult to calculate. A policymaker should distinguish a *preference-based calculation* from a *moral or legal justification*.

## Recovering welfare from demand is an empirical problem

Estimating compensated demand from observational purchase data requires distinguishing a price effect from correlated quality or supply shocks. A city's expensive groceries may reflect higher income, higher quality, limited competition or supply scarcity. Regressing quantities on prices without addressing such confounding need not recover a structural demand curve. Scanner data, randomized discounts, credible cost instruments and detailed product characteristics can help; each design has assumptions and may apply to only certain consumers or periods.

For a budget-constrained household, the money-metric interpretation also depends on whether the consumer can borrow, shop elsewhere or access the goods being priced. A large estimated willingness to pay for reliable water can be accompanied by low observed market spending when income is very limited. Likewise, household demand may disguise unequal intrahousehold allocations. A publication-quality welfare estimate should report model uncertainty, out-of-sample fit, effective choice sets and distribution across households, not simply one average consumer-surplus figure. Comparing it with capability and poverty measures reveals distinct policy questions rather than one 'correct' universal ranking.

## Exercises and complete solutions

**1. Exact price index.** A Cobb–Douglas good with expenditure share $0.5$ doubles in price. Find the exact cost multiplier. **Solution:** $2^{0.5}=\sqrt2\approx1.4142$; at $m=100$, CV is about $41.42$.

**2. EV versus CV.** For the same 10% price increase and 40% share as above, explain their difference. **Solution:** CV is about $77.72$ at new prices, EV about $74.81$ at original prices; they use different price vectors to evaluate the welfare displacement.

**3. Identification.** A city reports more trips after a transit fare cut, but service frequency increased simultaneously. **Solution:** passenger changes cannot be attributed to price alone without a design or model separating frequency and price effects.

## Research sources and links

- Deaton and Muellbauer, [*An Almost Ideal Demand System* (1980)](https://deaton.scholar.princeton.edu/publications/almost-ideal-demand-system): flexible demand-system estimation; not the original invention of CV/EV.
- [2015 chapter](../chapters/2015.md), [1998 chapter](../chapters/1998.md); [behavioral welfare](behavioral-welfare.md), [cost–benefit analysis](cost-benefit-analysis.md), [gini coefficient](gini-coefficient.md), [capability approach](capability-approach.md).

**Status:** The functional form, money values and exercises are synthetic. No original expenditure data or full demand-system estimation was independently replicated.
