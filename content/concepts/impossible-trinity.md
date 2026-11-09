---
slug: impossible-trinity
title: "Impossible trinity: capital mobility, monetary autonomy and exchange-rate stability"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2004]
---

# Impossible trinity: capital mobility, monetary autonomy and exchange-rate stability

## The constraint, not a slogan

The **impossible trinity** or open-economy trilemma states that, under sufficiently strong capital mobility and arbitrage, policymakers cannot simultaneously maintain a credibly fixed exchange rate, independent domestic monetary policy and unrestricted cross-border capital flows. The three corners describe policy objectives, not three discrete, directly observed variables. A country can choose a hard peg and free capital mobility, sacrificing independent short-rate setting; a float and open capital markets, preserving some domestic monetary discretion; or a peg and capital controls, permitting partial monetary autonomy.

It does **not** follow that every floating country controls its real economy, that every capital control works perfectly or that all pegs inevitably collapse. Risk premiums, imperfect substitution among assets, macroprudential rules, political commitments and international spillovers complicate practical autonomy. The theorem-like statement is clean only once the asset-pricing and enforcement assumptions are stated.

## Derive the arbitrage restriction

Quote $E_t$ as domestic currency per foreign unit. A domestic one-period deposit yields gross interest $1+i_t$. Converting to foreign currency, investing abroad and converting back at a **contractual forward rate** $F_t$ yields domestic gross return $F_t(1+i_t^*)/E_t$, ignoring transaction costs and default. Covered interest parity under no arbitrage is therefore

$$
1+i_t=\frac{F_t}{E_t}(1+i_t^*).
$$

This equality is about a hedged position; it is not the uncovered expectation relation. If a **credible, riskless** fixed parity applies both today and to the forward settlement date, $F_t=E_t=\bar E$ and the equation collapses to $i_t=i_t^*$. If instead the foreign/domestic forward price is expected to move or there is counterparty, capital or convertibility risk, the equality does not imply identical observed rates. In practice covered-interest-parity bases arise with balance-sheet costs, collateral and market segmentation.

With open capital markets and a credible peg, a central bank that tries to choose $i_t$ below the world rate encourages capital outflow or demand for foreign assets, making defense costly. A float lets the spot rate respond, while capital restrictions drive a wedge between marginal returns. The mechanism is part of the [Mundell–Fleming framework](mundell-fleming.md) but is analytically distinct from domestic goods-market multipliers.

## Research lineage and historical tests

Mundell (1963) formalized the consequences of capital mobility for policy under exchange arrangements; Fleming (1962) analyzed fiscal and monetary transmission across regimes. Obstfeld, Shambaugh and Taylor (2005) investigated the trilemma in interest-rate comovements over more than a century, finding broad historical support while recognizing deviations. Their study does not prove that every exchange-rate peg creates identical interest rates at every instant. See the [1999 Nobel chapter](../chapters/1999.md) and [exchange-rate regimes](exchange-rate-regimes.md).

## Solved example 1: an open peg

Suppose domestic and foreign one-year deposits are equally safe and perfectly tradable, $E_t=F_t=2.0$, and $i_t^*=4\%$. Covered parity gives $1+i_t=(2/2)(1.04)$, hence $i_t=4\%$. An announced domestic target of $2\%$ is inconsistent with the assumptions: a hedged investor could borrow domestically and invest abroad, earning a 2-percentage-point gross spread before costs. The example assumes unlimited arbitrage, no collateral wedges and an enforceable forward market; actual spreads are not a riskless public cash machine.

## Solved example 2: the exchange-rate wedge

Instead assume $E_t=2$, $F_t=2.1$ and $i_t^*=4\%$. Then $1+i_t=1.05(1.04)=1.092$, so the domestic covered-parity rate is $9.2\%$. A 5% forward premium in the domestic-currency quote is compatible with a much higher domestic nominal rate without violating covered parity. The calculation does not say that the spot rate *will* depreciate 5%: a forward rate is a contract price, and risk and funding premia can separate it from expected spot.

## Counterexample: measured autonomy versus usable autonomy

Imagine a small open country with a floating currency and substantial foreign-currency household debts. Its central bank may technically set a domestic policy rate, yet large depreciation would undermine bank balance sheets, so it responds to foreign tightening to protect stability. The trilemma formally permits monetary autonomy but financial dollarization may narrow the feasible policy choices. Likewise, strict legal controls may permit domestic-rate divergence while encouraging off-book flows and rationing. Policy independence should be measured by choices, constraints and outcomes rather than by declaration alone.

Research must separate correlations of policy rates from causal independence. Domestic rates may move with foreign rates because both respond to common inflation or risk shocks, not solely because capital can flow freely. Dynamic event studies should distinguish monetary-policy surprises from anticipated movements, examine currency expectations and controls, and allow for country-specific risk and credibility. Official capital-control indexes measure statutes imperfectly; actual enforcement and loopholes are relevant.

## Applications, welfare and distribution

A peg can anchor expectations for importers and borrowers, but it also transmits foreign monetary conditions even when local unemployment needs an offsetting response. Capital controls can create room for domestic stabilization while also rationing foreign credit, burdening small firms and encouraging rent-seeking. Floats permit nominal adjustment but can destabilize foreign-currency borrowers and raise imported inflation. The trilemma alone cannot rank social welfare: ranking requires explicit objectives, distributional weights, financing structures, risk premia and political institutions.

In a currency union the relevant short rate is jointly set, not independently chosen by each member. Internal fiscal transfers, labor migration and financial union can soften costs but do not reverse the identity of the nominal policymaker. Nor does sterilized intervention mechanically circumvent trilemma: its potential effects rest on imperfect asset substitutability, signaling or temporary liquidity frictions. Compare [sterilized FX intervention](sterilized-foreign-exchange-intervention.md) and [optimum currency areas](optimum-currency-areas.md).

## Sources mapped to claims

- [Mundell (1963), *Capital Mobility and Stabilization Policy*](https://doi.org/10.2307/139336): foundational model and regime-dependent policy implications.
- [Obstfeld, Shambaugh and Taylor (2004 working paper; 2005 journal article), *The Trilemma in History*](https://www.nber.org/papers/w10396): long-run empirical analysis of interest-rate coherence.
- [Obstfeld and Rogoff (1995), *The Mirage of Fixed Exchange Rates*](https://doi.org/10.1257/jep.9.4.73): credible commitment and costs of defending parities.

## Assessment and fully worked answers

**Exercise 1.** $E=1.5$, $F=1.5$, and $i^*=3\%$. **Solution:** $i=(F/E)(1+i^*)-1=3\%$ under exact covered parity.

**Exercise 2.** $E=2$, $F=1.98$, and $i^*=5\%$. **Solution:** $i=(1.98/2)(1.05)-1=3.95\%$. The forward discount lowers the domestic covered return relative to the foreign interest rate.

**Exercise 3.** Does a floating rate prove immunity from overseas monetary shocks? **Solution:** no. Foreign discount rates, commodity prices and international bank funding transmit shocks even when domestic policymakers retain an instrument choice.

## How a wedge changes the interpretation

A more realistic covered-parity comparison can include a proportional funding or collateral wedge $\kappa_t$, with the explicit convention that domestic deposits must compensate an extra cost to arbitrageurs:

$$
1+i_t=\frac{F_t}{E_t}(1+i_t^*)+\kappa_t.
$$

A positive $\kappa_t$ means domestic gross return exceeds the simple hedged foreign gross return by that number in this stylized model. It is not necessarily a sovereign-risk premium, and its sign can differ according to which balance sheet and currency funding market define the trade. If $\kappa_t=0.01$ and the covered foreign return is $1.04$, the domestic rate consistent with this specified wedge is 5%. Evidence of a 1-point cross-country difference therefore cannot, by itself, distinguish an abandoned peg from a market-friction wedge. A full empirical assessment needs swaps, transaction costs and forward contract enforceability—not just a comparison of advertised policy rates.

## Editorial boundary

This is an **unreviewed synthetic teaching explanation**, not a replication of historical data. Formal covered parity can deviate when swaps, collateral or counterparty risk are costly. The empirical claims require specialist checking against country and period definitions before public release.
