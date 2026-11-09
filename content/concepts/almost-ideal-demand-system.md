---
slug: almost-ideal-demand-system
title: "Almost Ideal Demand System: prices, total expenditure and demand restrictions"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2015]
---

# Almost Ideal Demand System: prices, total expenditure and demand restrictions

## What the system explains

The **Almost Ideal Demand System (AIDS)** developed by Angus Deaton and John Muellbauer (1980) models the shares of a consumer's total spending allocated to multiple commodity groups. Rather than estimating a separate food-demand equation without considering other purchases, it derives a linked system of budget shares from a flexible expenditure function. The framework facilitates tests of adding-up, symmetry and homogeneity restrictions associated with consumer theory. Its name is historical and should not be confused with the medical acronym. Related library entries include [unit values](unit-values.md), [consumer welfare](consumer-welfare.md), [CES preferences](ces-preferences.md), and the [2015 Nobel chapter](../chapters/2015.md).

The core observable is $w_i=p_iq_i/x$, where $p_i$ is a price index for commodity group $i$, $q_i$ its quantity index and $x$ the household's nominal expenditure over all modeled groups. Budget shares, rather than physical quantities alone, are particularly useful when different categories have incompatible units. The model's elegance does not mean all empirical surveys supply exogenous prices or that actual preferences always conform to the restrictions.

## Equations and the integrability structure

A common form of the demand system is

$$
w_i=\alpha_i+\sum_{j=1}^{n}\gamma_{ij}\ln p_j+\beta_i\ln(x/P),
$$

where the exact translog price aggregator satisfies

$$
\ln P=\alpha_0+\sum_i\alpha_i\ln p_i+\tfrac12\sum_i\sum_j\gamma_{ij}\ln p_i\ln p_j.
$$

Here $\alpha_i$ describes a baseline share, $\gamma_{ij}$ measures how log prices move shares, $\beta_i$ captures Engel responses, and $P$ is a price aggregator, **not** necessarily an observed CPI. Parameters are restricted to make demands consistent with an expenditure function: $\sum_i\alpha_i=1$, $\sum_i\beta_i=0$, $\sum_i\gamma_{ij}=0$ for each $j$, $\sum_j\gamma_{ij}=0$ for each $i$, and $\gamma_{ij}=\gamma_{ji}$. The first three ensure budget shares sum to one; row-sum zero imposes homogeneity, and symmetry follows the Slutsky restrictions under maintained regularity conditions. Nonnegative shares and concavity are not automatically guaranteed at every possible price and expenditure level; they need empirical and domain checks.

The translog formula is obtained from a PIGLOG-class expenditure function rather than added merely as a statistical convenience. Researchers frequently use the *linear approximate* AIDS (LA/AIDS) with a Stone price index for estimation. That convenience can introduce index-number dependence and approximation error, especially when price changes are large. A careful study reports which index was used and whether coefficients are estimated under the exact or approximate specification.

## Worked example 1: Engel responses with two groups

Take two groups—food and nonfood—with baseline shares $\alpha_F=.6$ and $\alpha_N=.4$, price terms zero, and $\beta_F=-.1$, $\beta_N=.1$. At $\ln(x/P)=1$, predicted shares are $w_F=.6-.1=.5$ and $w_N=.4+.1=.5$. At $\ln(x/P)=2$, shares become $.4$ and $.6$. Food's budget share declines as real total expenditure increases, an illustrative Engel pattern rather than a universal empirical law.

At the first point, the expenditure elasticities of quantities can be derived from $q_i=w_ix/p_i$: differentiate $\ln q_i=\ln w_i+\ln x-\ln p_i$ with respect to $\ln x$ at fixed prices. Since $\partial w_i/\partial\ln x=\beta_i$, the elasticity is $\eta_i=1+\beta_i/w_i$. Hence $\eta_F=1-.1/.5=.8$ and $\eta_N=1+.1/.5=1.2$. Both are positive in this constructed example: food is a necessity by elasticity classification, while the composite nonfood good is more expenditure-responsive. Negative beta does **not** by itself imply demand falls as income increases.

## Worked example 2: a local price effect and Slutsky adjustment

Now choose the symmetric $\gamma$ matrix with diagonal entries $.08$ and off-diagonals $-.08$. At baseline log prices zero and $\ln(x/P)=1$, food's share is $.5$. Holding *real expenditure's log term* constant for a conditional comparative static, a $.1$ increase in $\ln p_F$ contributes $.08(.1)=.008$ directly to $w_F$ and $-.008$ to $w_N$. Shares become $.508$ and $.492$ if that real-expenditure term is artificially fixed. This is **not** the total effect of an actual nominal-price shock with fixed $x$: the price index $P$ changes, changing the real-expenditure term too.

For the uncompensated price elasticity at the baseline, differentiating with nominal $x$ fixed gives

$$
\epsilon^u_{ij}=-\mathbf{1}\{i=j\}+\frac{\gamma_{ij}-\beta_i\left(\alpha_j+\sum_k\gamma_{jk}\ln p_k\right)}{w_i}.
$$

At zero log prices, $\epsilon^u_{FF}=-1+[.08-(-.1)(.6)]/.5=-.72$. The Slutsky relation gives the compensated own-price elasticity $\epsilon^c_{FF}=\epsilon^u_{FF}+w_F\eta_F=-.72+.5(.8)=-.32$. These are local analytical values for an invented, restricted two-good parameterization, not estimates of consumer behavior. The compensated result is negative here, consistent with local concavity.

## From equations to survey evidence

A full application needs sufficiently distinct price variation across households, regions or dates; comparable definitions of commodity groups; household demographic controls; and care with zero expenditures. If a good is not purchased, its share is zero but this may reflect corner choices, infrequent shopping or reporting. Measurement error in $x$ affects every equation simultaneously. Household prices may respond to brand or quality selection, so survey **unit values** should not be inserted as market prices uncritically. Endogeneity may arise if richer consumers select more expensive qualities or if vendors respond to neighborhood demand.

The expenditure variable is not identical to household income. Households can borrow, save, smooth consumption or receive transfers. AIDS is a within-period demand framework and generally does not itself estimate lifetime welfare, liquidity constraints or social norms. Deaton's broader research agenda investigated how carefully measured demand and expenditure patterns inform poverty and welfare; this is one tool within that larger program. The distinction matters when translating elasticity estimates into projected tax incidence.

## Identification and failure cases

A model may fit budget shares closely while violating economic restrictions out of sample. If prices are nearly collinear across time, individual cross-price responses are difficult to identify. If expenditures are allocated to durables or infrequently bought goods, short survey windows can misstate preferences. In a changing economy, goods enter and exit the product universe, and category composition shifts. The system's derivatives are only meaningful within the observation and regularity domain where shares remain feasible and the estimated cost function is well behaved.

For policy counterfactuals, it is not enough to multiply an elasticity by a proposed tax rate. One must consider tax pass-through, consumer substitution, quality responses, substitution toward untaxed sellers, nonparticipation and household heterogeneity. Compensating variation is computed from the fitted expenditure function under the maintained model, with uncertainty from price data and estimated parameters. A budget share is not automatically a welfare weight: a poor household may spend a larger fraction on necessities and face larger welfare losses for the same percentage price increase.

## Source-to-claim map

- [Deaton and Muellbauer (1980), *An Almost Ideal Demand System*](https://deaton.scholar.princeton.edu/publications/almost-ideal-demand-system): original AER article, authorship, expenditure-function basis and model provenance.
- [RePEc publication record (1980)](https://ideas.repec.org/a/aea/aecrev/v70y1980i3p312-26.html): bibliography, volume, issue and page verification; not a substitute for checking full derivations.
- [Deaton (1988), *Quality, Quantity, and Spatial Variation of Price*](https://ideas.repec.org/a/aea/aecrev/v78y1988i3p418-30.html): separate identification challenges when prices are inferred from survey unit values, not an extension automatically solved by AIDS.

## Exercises and worked solutions

**Exercise 1.** With $w_1=.3$, $\beta_1=.06$, find the expenditure elasticity. **Solution:** $1+.06/.3=1.2$, holding modeled prices fixed.

**Exercise 2.** If $\beta_1=-.07$ and $\beta_2=.07$, do these satisfy the beta adding-up restriction? **Solution:** Yes, they sum to zero; they do not establish the other symmetry and homogeneity restrictions.

**Exercise 3.** Why is a difference in rice unit values not sufficient to identify $\gamma_{ij}$? **Solution:** Unit values change with package choice, quality and reporting error as well as underlying prices; price variation and quality adjustments must be identified separately.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** All parameters and numerical outcomes are synthetic. The source record and model form were checked for consistency, but the article has not passed independent original-paper, numerical-estimation or expert scholarly review. Full empirical implementation requires handling survey design, restrictions, zero demand and price identification.
