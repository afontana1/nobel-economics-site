---
slug: unit-values
title: "Unit values: household expenditure, quality choice and spatial price identification"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2015]
---

# Unit values: household expenditure, quality choice and spatial price identification

## The deceptively simple ratio

A household survey may record total spending $e_{ih}$ on commodity group $i$ and the physical quantity $q_{ih}$ bought by household $h$. Their ratio, $v_{ih}=e_{ih}/q_{ih}$, is a **unit value**—often described informally as a price. But the ratio may average purchases of different qualities, varieties, shops and package sizes. It can vary with income, preferences, geography and measurement error even where identical items carry a common market price. The distinction matters when estimating food-price elasticities and household welfare from surveys. See [Almost Ideal Demand System](almost-ideal-demand-system.md), [consumer welfare](consumer-welfare.md), [poverty measurement](multidimensional-poverty-measurement.md), and the [2015 chapter](../chapters/2015.md).

Angus Deaton's 1987 and 1988 work addresses this identification problem in geographically clustered survey data. By exploiting variation **between** local clusters and the pattern of variation **within** clusters, it is possible under specific assumptions to separate common local prices from components of household quality choice and reporting error. This does not turn raw unit values into experimentally assigned prices. The procedure relies on assumptions about how widely true market prices vary among households in the same location and how demand and quality choices respond to income and prices.

## Why aggregation introduces a choice margin

For a narrowly defined homogeneous item sold at a common posted price, expenditure divided by purchased quantity can approximate the price if units and reporting are accurate. For a broad group like rice, a household may purchase quantities $q_{kh}$ of different qualities $k$, each at price $p_{kh}$. Total expenditure is $e_h=\sum_k p_{kh}q_{kh}$ and total measured quantity is $q_h=\sum_k q_{kh}$. Therefore

$$
v_h=\frac{e_h}{q_h}=\sum_k\left(\frac{q_{kh}}{\sum_\ell q_{\ell h}}\right)p_{kh}.
$$

This is a quantity-weighted average of prices **of the qualities chosen**. A richer household can have a higher unit value without facing a higher common price schedule. A household can also respond to an overall price shock by choosing lower quality, muting the movement of observed unit value relative to the posted prices of unchanged products. Unless data identify exact goods, $v_h$ may be partly an outcome of consumer choice rather than a pure exogenous price regressor.

Survey error compounds the difficulty. Quantity may be recalled in inconsistent measures, food could be home produced, expenditures may be rounded, and small denominators amplify errors. The ratio is undefined for $q_h=0$, so analyses of purchasers alone may be selected on participation. Analysts need to specify how nonpurchase and seasonal stocks are treated.

## Worked example 1: quality changes without a spatial price change

Imagine every store in a country sells basic rice at 2 per kilogram and premium rice at 5. Household A buys 4 kilograms basic and 1 kilogram premium, paying $4(2)+1(5)=13$ for 5 kilograms. Its rice unit value is $13/5=2.6$ per kilogram. Household B buys 1 kilogram premium and no basic rice, so its unit value is 5. Despite identical price schedules at both locations, the unit values differ by $5-2.6=2.4$. A regression interpreting this as a local price gap would misattribute quality selection to market geography.

Even if both households purchased the same total kilograms, different mixes would produce different ratios. Household expenditure also differs because of quantity, so an apparent income–unit-value correlation may partly represent preference for higher quality or different packaging. The true welfare cost of a tax depends on actual price changes, available substitutions and the quality choice response, not only the observed ratio.

## Worked example 2: denominator measurement error

Suppose a household actually spends 15 on 6 kilograms of an identical good, so the true average price is $15/6=2.5$. An interviewer mistakenly records only 5 kilograms but the correct 15 expenditure. The computed unit value is $15/5=3$, a **20% overstatement** relative to the true price. If households in one survey cluster systematically misreport kilograms as another unit, the between-cluster difference could be measurement bias rather than a genuine market-price effect.

Now consider two otherwise identical households within the same village, one with accurate records and one with the denominator error. If the analyst assumes both face the same price, the observed residual dispersion provides clues about reporting error and quality, but it cannot identify their exact relative contributions from this comparison alone. Additional structure, repeated observations or independent market-price measurements are required.

## A stylized clustered identification strategy

Let $c$ index survey clusters and $h$ households within them. A simplified log specification is

$$
\ln v_{hc}=\ln p_c+\theta\ln x_{hc}+z_{hc}'\delta+\varepsilon_{hc},
$$

where $p_c$ is a common cluster price, $x_{hc}$ household resources, $z_{hc}$ demographic controls and $\varepsilon$ combines unobserved quality or survey noise. Subtracting cluster means removes the common $\ln p_c$ term and helps estimate the systematic within-cluster relationship between unit value, income and demographics. Adjusting unit values for this component may reveal cross-cluster variation more closely tied to prices. But one must then match the adjusted cluster prices with quantity or budget-share demand responses; otherwise inferred elasticities remain confounded by quality or measurement error.

The real Deaton approach includes the dependence of both demand and quality choice on prices, and correction for measurement error using the clustered data structure. The equation above is a **teaching decomposition**, not the complete estimator. It would be incorrect to assert that fixed effects or detrending alone solve endogeneity, especially if households in the same cluster face materially different vendors' prices or if wealthier neighborhoods offer different product menus.

## Estimating demand and evaluating policy

A food subsidy or tax can alter both physical quantities and average quality purchased. Suppose a consumer switches from premium to basic rice after a price increase. Measured quantities could rise while total expenditure falls, or unit values could fall even as the prices of both grades rose. Such outcomes are not inconsistent: they reflect multiple decision margins. Researchers who compute an own-price elasticity from raw $\ln q$ on raw $\ln v$ may conflate quantity and quality adjustment and obtain biased policy simulations.

Survey design matters as much as functional form. Geographic clustering provides potential common-price information; repeated market-price collections can help validate it. Analysts should report crop season, units of measurement, composition of food categories, survey recall periods and treatment of missing purchases. Where the survey collects expenditures but not quantities, a unit-value estimator is unavailable. Where precise universal product barcodes and transaction prices are observed, a direct price model may be preferable.

Unit values are useful descriptive statistics for what buyers actually purchased, but they are not interchangeable with a fixed-quality market price. This is a general lesson in economic measurement: the definition of the variable determines which behavioral and statistical explanations are possible.

## Source-to-claim map

- [Deaton (1987), *Estimation of Own- and Cross-Price Elasticities from Household Survey Data*](https://doi.org/10.1016/0304-4076(87)90041-8): geographically clustered survey approach to demand estimation.
- [Deaton (1988), *Quality, Quantity, and Spatial Variation of Price*](https://ideas.repec.org/a/aea/aecrev/v78y1988i3p418-30.html): explicit quality-adjustment and measurement-error framework, with an application to Côte d'Ivoire.
- [Deaton's author manuscript of the 1988 article](https://www.princeton.edu/~deaton/downloads/Quality_Quantity_and_Spatial_Variation_in_Price.pdf): clarifies why unit values cannot directly substitute for market prices; distribution of source content is not part of this library.

## Exercises and worked solutions

**Exercise 1.** A household spends 9 on 3 kg of basic rice and 10 on 2 kg premium. What is its unit value? **Solution:** $(9+10)/(3+2)=19/5=3.8$ per kg, not either shelf price necessarily.

**Exercise 2.** A quantity denominator is understated by 10%, with expenditures accurate. By what factor is unit value overstated? **Solution:** $1/.9\approx1.1111$, or approximately 11.11%.

**Exercise 3.** If all households within a cluster face a common underlying price, what information can within-cluster unit-value differences provide? **Solution:** They may inform quality selection and measurement error, under modeling restrictions; they cannot by themselves establish the common price level.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** All household cases are synthetic. Publication records and model motivation were checked, but no survey data have been reanalyzed and no empirical elasticity or identification assumption has been independently validated.
