---
slug: ces-preferences
title: "CES preferences: substitution, differentiated varieties and markups"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2008]
---

# CES preferences: substitution, differentiated varieties and markups

## The preference restriction

**Constant-elasticity-of-substitution (CES) preferences** are a class of aggregators in which the elasticity of substitution between any pair of varieties is the same over the modeled range. For an interior differentiated-goods problem, CES yields simple conditional demand and a transparent connection between substitutability, price indices and firms' pricing incentives. The simplification helped make theories of monopolistic competition and intra-industry trade analytically workable; it should not be read as a claim that every real pair of products has the same substitution elasticity. Follow the linked [CES price index](ces-price-index.md), [love of variety](love-of-variety.md), [increasing returns](increasing-returns.md) and [2008 Nobel chapter](../chapters/2008.md).

Dixit and Stiglitz's 1977 model treated product variety and increasing returns in a tractable welfare environment; Krugman's 1979 and 1980 contributions connected differentiated varieties and scale economies to trade. Earlier CES work in production theory has its own lineage, so these papers should not be credited with inventing the mathematical CES functional form. Separating a preference aggregator from the full equilibrium model is vital: preferences alone do not determine number of firms, wages, entry, or the distribution of trade gains.

## Utility, substitution and conditional demand

For $n$ symmetric varieties indexed by $i$, define

$$
U(c_1,\ldots,c_n)=\left(\sum_{i=1}^n c_i^{\rho}\right)^{1/\rho},\qquad \rho=\frac{\sigma-1}{\sigma},\quad \sigma>1.
$$

Here $\sigma=1/(1-\rho)$ is the elasticity of substitution. This normalization uses unit variety weights; weighted variants exist, and those weights alter the level and interpretation of the associated index. To maximize $U$ subject to $\sum_i p_ic_i=E$, consider a monotone transformation and the Lagrangian of $\sum_i c_i^\rho$. Its first-order condition is $\rho c_i^{\rho-1}=\lambda p_i$. Dividing conditions for goods $i$ and $j$ yields

$$
\frac{c_i}{c_j}=\left(\frac{p_i}{p_j}\right)^{-\sigma}.
$$

Holding the relevant expenditure bundle and other prices appropriately fixed, relative demand responds with constant elasticity $\sigma$ to the relative price. The condition requires positive consumption of the varieties under the specified model and no binding constraints beyond expenditure. This is not an unconditional elasticity of aggregate consumption to income or a guaranteed market demand curve when the whole economy changes.

Let the unit-expenditure index be $P=(\sum_i p_i^{1-\sigma})^{1/(1-\sigma)}$. Hicksian and Marshallian demands coincide for the homothetic CES subutility after scaling: $c_i=E P^{\sigma-1}p_i^{-\sigma}$. Shares satisfy $s_i=p_ic_i/E=(p_i/P)^{1-\sigma}$, and $\sum_i s_i=1$. The derived quantities automatically respect the budget constraint, something a collection of unrelated own-price elasticities may fail to do.

## Worked example 1: substituting between two varieties

Set $\sigma=4$, prices $p_A=10$, $p_B=20$, and total expenditure $E=90$. The demand ratio $c_A/c_B=(10/20)^{-4}=16$, but **expenditure** shares depend on prices times quantities, so $s_A/s_B=(10/20)^{1-4}=8$. Thus $s_A=8/9$ and $s_B=1/9$. Spending is 80 on A and 10 on B, producing quantities $c_A=8$ and $c_B=.5$; their ratio is indeed 16. Confusing share ratios with quantity ratios would give the wrong answer. A rise in $\sigma$ makes relative demand more sensitive to relative prices, conditional on the specification.

If prices were equal, equal variety weights imply equal quantities. That does not mean consumers are indifferent between the presence of one variety and two: with this aggregator, a larger feasible set of distinct, positively consumed varieties raises attainable utility for a given spending level. The economic meaning of this gain depends on whether the varieties represent truly differentiated options and whether the model keeps their weights stable.

## Worked example 2: CES demand and a firm's markup

In an idealized monopolistic-competition setting, a small firm sells a differentiated variety with perceived constant own-price demand elasticity $\sigma$ and marginal production cost $m$. Treat the firm's demand shifter as fixed as it changes its own price. Maximizing $(p-m)A p^{-\sigma}$ gives first-order condition $A p^{-\sigma}-\sigma(p-m)A p^{-\sigma-1}=0$, or

$$
\frac{p-m}{p}=\frac{1}{\sigma}\quad\Longrightarrow\quad p=\frac{\sigma}{\sigma-1}m.
$$

For $\sigma=4$ and $m=15$, the price is $p=20$: gross markup $p/m=4/3$. If elasticity rises to $\sigma=6$ with unchanged marginal cost, the price becomes 18. The calculation is a conditional *firm pricing rule*, not a claim that profit is permanently positive: fixed costs, entry and market size determine equilibrium firm numbers and long-run profits. With a few strategically interacting firms, a firm's true residual demand elasticity may not equal the primitive CES parameter.

## What the model can and cannot identify

Data on prices and quantities could identify substitution responses if variation is credibly exogenous, choices are measured consistently and firms' assortment changes are modeled. But prices respond to unobserved demand, consumer preferences may be heterogeneous, products differ in quality, and new goods alter the choice set. Substitution between brands can depend strongly on characteristics, geography and consumer identity. A single global $\sigma$ often predicts unrealistic responses to large price changes or shifts between close and distant substitutes.

A large elasticity does not mean brands are identical. A low elasticity does not uniquely measure market power either: search costs, inventories, network effects and the outside option all matter. One can use nested CES or random-coefficients demand to relax some restrictions, but then the elementary closed forms need modification. If varieties are perfectly substitutable at the limit $\sigma\to\infty$, prices dominate choice; as $\sigma\downarrow1$, the symmetric love-of-variety effect becomes particularly strong under the adopted normalization. Limit arguments are not empirically validated extrapolations.

## Welfare, variety and distribution

The CES price index translates a change in the available set of goods into a cost-of-utility calculation. This can create model-based gains from trade even when aggregate productivity and tastes are identical across trading partners. Yet real policies impose adjustment costs on workers, firms may charge different markups, and gains vary by expenditure patterns. Treating all consumers as identical can hide the fact that one household values a new imported variety while another loses employment in a domestic industry. The number of listed products should not be equated uncritically with the effective number of welfare-relevant varieties.

A useful counterexample is a market with a cheap generic and an expensive essential medicine, where substitution may be far lower than among two nearby snack brands. A second is brand choice with a highly elastic outside good; conditional substitution within the modeled sector need not capture consumers leaving the entire sector. CES is attractive precisely because assumptions are strong and derivations transparent; accurate applications demand defending those assumptions.

## Source-to-claim map

- [Dixit and Stiglitz (1977), *Monopolistic Competition and Optimum Product Diversity*](https://ideas.repec.org/a/aea/aecrev/v67y1977i3p297-308.html): differentiated-variety welfare and the scale-economies framework.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://www.jstor.org/stable/1805774): imperfect competition and intra-industry trade; the simple markup rule here is a stylized implication of the demand and firm optimization assumptions.
- [Krugman (1991), *Increasing Returns and Economic Geography*](https://doi.org/10.1086/261763): later spatial application, distinct from the original preference derivation.

## Exercises and worked solutions

**Exercise 1.** With $\sigma=2$ and prices 10 and 20, find $c_1/c_2$. **Solution:** $(1/2)^{-2}=4$; expenditure shares have ratio 2, not 4.

**Exercise 2.** If marginal cost is 12 and perceived elasticity is 3, what price follows from the constant-elasticity pricing rule? **Solution:** $p=3/(3-1)\times12=18$; the markup rate on price is $1/3$.

**Exercise 3.** Does the addition of a labeled flavor automatically show an actual increase in welfare? **Solution:** No. Distinctness, utility weights, costs, purchases and outside options must be supported by evidence; CES calculates a conditional result under a specified variety structure.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** Mathematical examples are invented and not estimates from cited papers. Original publication identities were checked; the full theory, firm equilibrium and empirical application have not undergone independent scholarly review.
