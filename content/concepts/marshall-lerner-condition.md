---
slug: marshall-lerner-condition
title: "Marshall–Lerner condition: elasticities and trade-balance adjustment"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2008]
---

# Marshall–Lerner condition: elasticities and trade-balance adjustment

## Definition with its assumptions

The **Marshall–Lerner condition** is a textbook condition under which a real depreciation improves the trade balance *in domestic-currency value* near an initially balanced trade position, given specified pass-through, foreign and domestic currency pricing and demand responses. Under a standard partial-equilibrium setup with export and import demand elasticities $\eta_X>0$ and $\eta_M>0$ in absolute value, the commonly cited condition is $\eta_X+\eta_M>1$. That short expression is **not universal**: starting trade imbalances, supply constraints, imported inputs, invoicing currency, exchange-rate pass-through and the horizon of adjustment change the criterion.

A depreciation means more domestic currency per unit of foreign currency in the convention $E$; it can make domestically produced exports cheaper to foreign customers and imports more expensive to domestic buyers. However, the *import bill* can rise even while physical imports fall because each remaining unit costs more. The sign of the value change depends on both price and quantity movements. A nominal depreciation that is immediately offset by domestic inflation may produce no real competitiveness gain.

## Derive the benchmark value expression

Let the domestic export price be $P_X$, and let the foreign-currency import price be $P_M^*$, both initially fixed in their respective currencies. Export receipts in domestic currency are $P_X X$, while import payments are $E P_M^*M$. Set the domestic-currency trade balance to

$$
TB=P_XX(E)-EP_M^*M(E).
$$

Assume domestic exporters set a constant domestic-currency price, so the foreign export price is $P_X/E$. Define export quantity elasticity $\eta_X=d\ln X/d\ln E>0$ and import quantity elasticity $\eta_M=-d\ln M/d\ln E>0$. Differentiating with respect to $\ln E$ gives

$$
\frac{dTB}{d\ln E}=P_XX\eta_X-EP_M^*M(1-\eta_M).
$$

At an initially balanced trade position, $P_XX=EP_M^*M=V$, so this simplifies to

$$
\frac{dTB}{d\ln E}=V(\eta_X+\eta_M-1).
$$

Hence a *small* depreciation raises the trade balance in the chosen units if the elasticity sum exceeds one. This result assumes prices stay fixed in the currencies specified, no endogenous income feedback and full relevant pass-through to customers. For a large change, the local derivative alone does not sign the final balance; elasticities may vary with prices and quantities.

## Worked example 1: elastic volumes

Suppose exports and imports are each worth 100 domestic currency units initially, $\eta_X=0.8$, and $\eta_M=0.5$. The sum equals 1.3. For a 1% depreciation, the first-order predicted change is $V(1.3-1)(0.01)=100(0.3)(0.01)=0.30$ domestic units. The contributions are approximately +0.8 from export receipts, +0.5 from lower import quantities, and -1.0 from the higher unit price of imports. These are *differential approximations*, not exact finite-change forecasts; they make no claim that a real country's exchange rate causes a 0.30-unit improvement.

## Worked example 2: an inelastic short-run response

Now take $\eta_X=0.2$, $\eta_M=0.3$ with the same initial values. The sum is only 0.5 and the derivative is $100(-0.5)=-50$ units per unit $\ln E$. A 1% depreciation predicts an approximately 0.50-unit *deterioration* in the trade balance. Existing import contracts, low short-term substitution and imported fuel can make such a case plausible. As contracts expire and buyers change suppliers, elasticities may rise. This possible timing pattern contributes to the so-called J-curve, but an eventual rebound is not guaranteed.

## Failure cases and richer trade structure

If initial export receipts are 60 and import payments 100, the derivative is $60\eta_X-100(1-\eta_M)$; there is no automatic reduction to the unit-sum test. If domestic exporters use imported components, a depreciation raises their marginal costs and may prevent an export price reduction in foreign currency. If imports are invoiced in a dominant third currency and domestic retail prices respond sluggishly, the assumed import elasticity may apply only after a delay. Production capacity, supply bottlenecks and marketing relationships also constrain rapid export expansion.

The trade-balance identity differs from the current account: primary income, services, remittances and intertemporal saving can move the current account even if goods trade responds as the formula predicts. A devaluation can also reduce real household purchasing power and change domestic saving; the trade-balance partial derivative does not represent complete national welfare. Do not confuse improving net exports, improving terms of trade and increasing real income.

## Evidence and identification

Estimating elasticities from observed exchange rates and trade volumes is hard because currency changes often accompany monetary crises, tariffs, global demand shifts or commodity shocks. Trade values combine prices and quantities; researchers must separate transaction-level quantities, invoice currencies, product composition and exchange-rate pass-through. A bilateral depreciation is not an experiment if exporters adjust destination, quality and markups in anticipation. Event-study comparisons require pretrends and timing, while structural trade-demand estimators need instruments and credible demand specifications.

Distribution matters: exporters and domestic suppliers may gain orders; consumers of imported food, energy and medicines may face higher prices; heavily foreign-currency-indebted firms may cut output. Policy credibility, monetary response and external financing condition the macroeconomic effect. Pair the analysis with [Mundell–Fleming](mundell-fleming.md), [exchange-rate regimes](exchange-rate-regimes.md), [intra-industry trade](intra-industry-trade.md) and [2008 international-trade chapter](../chapters/2008.md).

## Research lineage and sourcing

The condition takes its name from the demand-elasticity tradition of Alfred Marshall and Abba Lerner; the simple derivative above is a contemporary teaching derivation. The [Fleming (1962) original article](https://doi.org/10.5089/9781451968873.024.A004) treats trade responses in short-run open-economy policy analysis. [Mundell (1963)](https://doi.org/10.2307/139336) develops exchange-regime effects in the presence of capital mobility. Those papers support the policy context; neither is claimed to have estimated the specific illustrative elasticities used here. Historical priority and precise variants of the elasticity condition need expert checking before publication.

## Exercises with solutions

**Exercise 1.** Initial balanced trade value $V=200$; $\eta_X=0.7$, $\eta_M=0.6$. **Solution:** the elasticity sum is 1.3, so a 2% small depreciation predicts $200(0.3)(0.02)=1.2$ units of trade-balance improvement.

**Exercise 2.** Exports total 80, imports total 120, $\eta_X=0.6$, $\eta_M=0.7$. **Solution:** $dTB/d\ln E=80(0.6)-120(0.3)=48-36=12$, despite an initial trade deficit; do not substitute the balanced-trade formula.

**Exercise 3.** Does an elasticity sum above one prove depreciation raises GDP or welfare? **Solution:** no. The theorem addresses a partial trade-balance derivative, not imported-input effects, fiscal responses, debt or household distribution.

## General threshold away from balanced trade

When exports and imports begin at different values, denote export receipts by $V_X=P_XX$ and import payments by $V_M=EP_M^*M$. The depreciation derivative above is positive precisely when

$$
V_X\eta_X+V_M\eta_M>V_M.
$$

If $V_X=60$, $V_M=100$ and $\eta_X=0.8$, then $V_X\eta_X=48$. Improving the trade balance requires $100\eta_M>52$, or import elasticity greater than 0.52. The popular elasticity-sum-above-one rule is not sufficient to evaluate this unequal-value case without considering the actual export and import baselines. Nor is it necessarily the relevant condition in a country where export revenues are invoiced in foreign currency or where foreign sellers adjust prices. The correct derivatives must match the observed contractual prices and the chosen valuation currency. Re-estimating trade quantities after changes in tariffs, supply chains or energy prices is often necessary because the elasticities themselves can shift.

## Editorial note

All values are synthetic and not estimated. This **unreviewed** manuscript requires source verification, sensitivity to invoicing assumptions and a more complete dynamic open-economy model before being presented as an empirical or policy conclusion.
