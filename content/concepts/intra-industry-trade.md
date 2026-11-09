---
slug: intra-industry-trade
title: "Intra-industry trade: two-way flows, variety and measurement"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2008]
---

# Intra-industry trade: two-way flows, variety and measurement

## Definition and puzzle

Intra-industry trade means a country simultaneously imports and exports products classified within the same industry. It is distinct from *inter*-industry trade, in which trade patterns are separated across sectors, such as exporting textiles while importing machinery. Two-way trade can occur because consumers value different varieties, firms exploit increasing returns, goods differ by quality, or production is fragmented across borders. An observed sector label does not establish which explanation is correct: broad statistical categories can group economically very different products.

Grubel and Lloyd (1975) developed influential measures of trade overlap. Krugman (1979, 1980) offered theoretical models where internal scale economies and product differentiation generate exchange between countries with similar factor endowments. Their results complement rather than refute comparative advantage. Modern multinational production, intermediate inputs, heterogeneous firms and quality differentiation add mechanisms beyond the original symmetric models.

## A standard measure of two-way trade

Let $X_i\geq0$ and $M_i\geq0$ be exports and imports within industry $i$ over the same period, geography, valuation basis and currency. The Grubel–Lloyd index is

$$
GL_i=1-\frac{|X_i-M_i|}{X_i+M_i}
=\frac{2\min(X_i,M_i)}{X_i+M_i},\quad X_i+M_i>0.
$$

Its value lies in $[0,1]$. Zero means trade only in one direction for the defined industry; one means equal recorded values of exports and imports. The index measures overlap in *gross trade values*, not directly product quality, scale economies, specialization gains, net welfare or the share of trade attributable to the Krugman mechanism. An index is undefined when both flows are zero; such industry-periods should be treated separately rather than assigned a fabricated score.

## Solved example 1: overlap within one industry

Assume a hypothetical car industry exports $X=100$ monetary units and imports $M=60$. Then $GL=1-|100-60|/(100+60)=1-40/160=0.75$. Equivalently, $2\min(100,60)/160=120/160=0.75$. Three quarters of recorded gross two-way trade is matched by trade in the opposite direction under the index. It does not mean that exactly 75% of the vehicle models are identical or that 75% of consumers gained; the measure is based on trade values.

## Solved example 2: pooling can hide specialization

Suppose industry A exports 100 and imports 60, while industry B exports 10 and imports 50. Both have gross trade 160 and 60 respectively, with opposite net balances of $+40$ and $-40$. The trade-weighted cross-industry index is

$$
GL_{weighted}=1-\frac{|100-60|+|10-50|}{100+60+10+50}
=1-\frac{80}{220}=\frac{7}{11}\approx0.6364.
$$

If the two industries were inappropriately collapsed into one category, total exports and imports would both equal 110 and the pooled index would be one. Thus category aggregation can artificially inflate measured two-way overlap by canceling opposing net trade balances. This is a measurement issue, not new trade created by aggregation.

## A theoretical mechanism: firms, scale and trade

Consider a world of differentiated varieties. Every new product involves fixed setup cost $F$ and marginal cost $c$. Consumers like distinct varieties with imperfect substitutability, and each producer has some pricing power. Without international trade, each country's market supports a limited number of viable firms. Opening trade can let each firm reach more buyers, spread fixed costs over more output and give consumers access to differentiated foreign goods. Similar countries may both export and import cars, machinery or chemicals while specializing in different brands or models.

This mechanism does not require one country to be technologically superior in every good. It does require a theory of product differentiation and entry; simply asserting that similar countries exchange products provides no derivation. Transport costs, border frictions, sunk exporting costs and firm productivity heterogeneity affect which firms actually serve foreign markets. The standard model is more informative when read alongside [monopolistic competition](monopolistic-competition.md), [increasing returns](increasing-returns.md), and [love of variety](love-of-variety.md).

## Horizontal and vertical differentiation

Horizontal differentiation means customers prefer different varieties at similar quality levels: two otherwise comparable vehicles may differ by design or features. Vertical differentiation ranks products along quality dimensions that many buyers agree upon, even though their willingness to pay differs. Countries can simultaneously export premium goods and import budget goods within one industry; the aggregate index cannot distinguish that pattern from exchanges of similarly priced horizontal varieties. Researchers sometimes use unit values as proxies for quality, but unit values mix product composition, transport cost and the measurement of quantities. See [unit values](unit-values.md), which itself requires further development.

Intermediate goods and cross-border production networks create another complication. Components may cross borders repeatedly before a final good is sold. Gross export and import values can count different production stages and value added more than once; this should not be interpreted as independent consumption of distinct final varieties. Value-added trade analysis and matched firm-product data help identify the economic mechanism but demand more detailed information.

## Counterexamples and policy consequences

A high index can arise simply because a statistical industry groups together unrelated subproducts, even without differentiated-variety gains. A low index can arise because a country exports only one specialized variety to a partner while importing other varieties from third countries; bilateral and multilateral measures need not coincide. Cross-border re-exports and merchanting can further contaminate customs records. In a setting of homogeneous goods, seasonal supply shocks can also generate two-way trade without the standard love-of-variety mechanism.

Trade can increase aggregate choice and productive scale while creating uneven adjustment costs. Some incumbent firms exit when exposed to foreign competitors, and local workers may experience wage or employment disruption. Policy should assess consumption gains, producer responses, logistics, environmental effects and adjustment assistance rather than equating an increase in a Grubel–Lloyd index with a welfare gain. Tariff reductions may increase two-way trade only if trade costs, scale and product demand permit it.

## Empirical implementation and identification

Consistent product classifications, bilateral reporter conventions, a common valuation basis, stable time windows and careful treatment of processing trade are prerequisites. Researchers should report sensitivity to aggregating from narrow to broad industry codes and separate price changes from quantity changes. A longitudinal rise in $GL$ can be driven by exchange-rate movements or changing product classification even if underlying specialization barely changes. Testing scale or variety channels requires plant-level fixed costs, product entry, export market access and buyer substitution, not the index alone.

An independent evaluation could combine customs transactions with product attributes, firm entry and exit, and information on tariff or transport shocks. Difference-in-differences comparisons must consider anticipatory sourcing and spillovers across partner countries; a simple pre/post change in trade values does not identify gains from integration.

## Sources and Nobel-year context

- [Grubel and Lloyd (1975), *Intra-Industry Trade*](https://books.google.com/books?id=qOQiAQAAMAAJ): original measurement tradition; the index is applied here to new hypothetical examples.
- [Krugman (1979), *Increasing Returns, Monopolistic Competition, and International Trade*](https://doi.org/10.1016/0022-1996(79)90017-5): differentiated-product trade mechanism.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://ideas.repec.org/a/aea/aecrev/v70y1980i5p950-59.html): further scale and product-pattern theory.

Read the [2008 Nobel research chapter](../chapters/2008.md) for wider contributions and limitations.

## Exercises with solutions

**Exercise 1.** For $X=50$, $M=50$, compute $GL$. **Solution:** $1-|50-50|/100=1$.

**Exercise 2.** For $X=100$, $M=0$, compute $GL$. **Solution:** $1-100/100=0$.

**Exercise 3.** Why should an analyst avoid classifying a zero-trade sector as having $GL=1$? **Solution:** the denominator is zero and overlap is not observed; inserting one would falsely describe an industry with no transactions as perfectly balanced trade.

## Editorial boundary

Every number is hypothetical. This manuscript is **not peer-reviewed** and does not replicate historical trade statistics or research estimates. Classification, unit-value and quality models, original-paper derivations and welfare assessments all require external scholarly verification.
