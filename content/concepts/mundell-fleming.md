---
slug: mundell-fleming
title: "Mundell–Fleming model: policy in a small open economy"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2004]
---

# Mundell–Fleming model: policy in a small open economy

## Purpose, lineage and scope

The **Mundell–Fleming model** extends the Keynesian IS–LM framework to an open economy, combining goods demand, money demand, international capital mobility and an exchange-rate adjustment rule. Its classic short-run result is that, with highly mobile capital and sticky goods prices, monetary expansion is relatively potent under a float while fiscal expansion is relatively potent under a credible fixed exchange rate. These are **conditional comparative statics**, not timeless empirical multipliers. Fleming's 1962 treatment and Mundell's 1963 capital-mobility analysis were complementary contributions; neither asserted that modern central banks must mechanically target money quantities.

A small open economy takes the world interest rate $i^*$ as given. Let $Y$ be real output, $i$ the domestic nominal short interest rate, $E$ the domestic-currency price of foreign currency, $P$ and $P^*$ sticky price levels. Exports improve with a real depreciation $q=EP^*/P$; imports rise with domestic income. The short-run analysis assumes idle capacity, stable goods-demand slopes, and sufficiently credible financial arbitrage. These assumptions matter especially for countries with foreign-currency debt, large imported intermediate inputs and binding credit constraints.

## Formal reduced-form system

Use a toy linear IS schedule and money-market condition,

$$
Y=A-b i+gG+xq-mY,\qquad \frac{M}{P}=kY-hi,
$$

with $b,g,x,m,k,h>0$. $A$ collects other autonomous demand, $G$ is fiscal demand, $M$ the nominal money supply and $q$ the real exchange rate. Rearranging goods-market clearing yields

$$
(1+m)Y=A-b i+gG+xq.
$$

Under perfect capital mobility with no expected depreciation, arbitrage pins $i=i^*$. Under a **float**, $M/P=kY-hi^*$ fixes $Y$ for a given money stock while $q$ adjusts to satisfy goods demand. Under a **peg**, $q$ is fixed in the short run and foreign-exchange intervention makes $M$ adjust endogenously to maintain $i=i^*$. These are closures for different policy systems, not simultaneous independent choices.

For a floating rate, total differentiation with $M,P,i^*$ fixed yields $dY/dG=0$ and $dq/dG=-g/x$: fiscal demand appreciates the real currency enough to displace net exports. With $G$ fixed but $M$ rising, $dY/d(M/P)=1/k$; the implied depreciation adjusts net exports to support the higher output. Under a peg, $dq=0$ and $i=i^*$ give $dY/dG=g/(1+m)$, while independent permanent $dM$ is ruled out by reserve flows. The signs reverse or weaken under different capital mobility, timing or expectations assumptions.

## Solved example 1: fiscal expansion under a peg

Choose hypothetical $A=100$, $b=10$, $g=1$, $x=20$, $m=0.25$, $i^*=0.05$, $G=20$ and $q=1$. Goods demand implies $1.25Y=100-0.5+20+20=139.5$, so $Y=111.6$. Raise spending to $G=30$ while maintaining the same peg and world rate. Then $Y=149.5/1.25=119.6$, an increase of 8. The implied fiscal multiplier is $1/1.25=0.8$. If $k=0.5$ and $h=10$, required real money balances rise by $0.5\times8=4$, which the peg's foreign-exchange operations accommodate in the model.

## Solved example 2: monetary expansion under a float

Suppose $P=1$, $k=0.5$, $h=10$, $i^*=0.05$ and initial $M=55.3$. Money clearing gives $Y=(55.3+0.5)/0.5=111.6$. Increase $M$ to $59.3$: output becomes $119.6$. Holding $G=20$ and all other IS parameters as above, the required exchange-rate variable rises from $q=1$ to $q=1.5$, since $1.25(119.6)=100-0.5+20+20q$. This is a *large constructed change*, not an empirical elasticity or plausible policy forecast. Under a credible peg the same nominal money increase could not remain independently imposed after full reserve adjustment.

## Failure cases and distributional reversals

A depreciation may worsen a foreign-currency-debt burden, forcing indebted firms to cut investment. Sticky import prices and dominant-currency invoicing may also delay export responses while immediately raising imported input costs. If households expect a future devaluation under a peg, interest parity includes a risk or expected-depreciation wedge and $i=i^*$ fails. At the zero lower bound or with a modern interest-rate instrument, the original quantity-money closure becomes inappropriate. It is thus possible for the sign of a short-run response to diverge from the classic textbook diagram.

Measured output movements after fiscal packages are not clean tests of this model unless their announcement, financing, recession status and accompanying monetary response are identified. Countries choose fiscal responses in the face of shocks, so naive correlation between $G$ and $Y$ exaggerates or understates causal multipliers. Modern open-economy work uses dynamic stochastic models, local projections, external instruments or natural experiments, each with nontrivial identification assumptions. The Mundell–Fleming framework is valuable as a map of transmission channels, not as a license to ignore expectations, balance sheets and adjustment costs.

## Where the model fits in a research library

Exchange rate movements distribute gains between exporters, importers, foreign-currency debtors, workers and asset owners. Fiscal expansions redistribute tax burdens across generations and regions. The theoretical gain from policy autonomy can be offset by inflation risk or fiscal vulnerability; the model has no built-in political decision process or welfare metric. These questions connect the [impossible trinity](impossible-trinity.md), [exchange-rate regimes](exchange-rate-regimes.md), [Marshall–Lerner condition](marshall-lerner-condition.md), [policy assignment](policy-assignment-problem.md), and the [1999 chapter](../chapters/1999.md).

## Source-to-claim record

- [Fleming (1962), *Domestic Financial Policies Under Fixed and Under Floating Exchange Rates*](https://doi.org/10.5089/9781451968873.024.A004): early regime-specific demand-policy mechanisms.
- [Mundell (1963), *Capital Mobility and Stabilization Policy Under Fixed and Flexible Exchange Rates*](https://doi.org/10.2307/139336): perfect-capital-mobility benchmark and policy adjustment.
- [Obstfeld, Shambaugh and Taylor (2005), *The Trilemma in History*](https://www.nber.org/papers/w10396): historical relevance of the monetary/exchange-rate trade-off, not a direct empirical estimate of the toy IS slope.

## Assessment with solutions

**Exercise 1.** In the peg example, raise $G$ by 5. **Solution:** $\Delta Y=5/(1.25)=4$; with $k=0.5$, desired real balances increase by 2.

**Exercise 2.** Under a float, increase real money balances by 3 when $k=0.5$ and $i=i^*$ unchanged. **Solution:** $\Delta Y=3/0.5=6$. The IS curve then requires the exchange rate to adjust.

**Exercise 3.** Why is the floating fiscal multiplier zero in this special closure? **Solution:** the money market fixes $Y$ because $M/P$ and $i^*$ are fixed; $q$ adjusts to offset demand. Finite capital mobility, price adjustment or a rate-targeting central bank changes the result.

## Policy experiments depend on the closure

The reduced form uses an exogenous money stock as an analytical device. Many modern central banks announce an interest-rate path and supply reserves elastically to support that path; then the money-market identity determines $M$ instead of $Y$. If $i$ is independently set rather than pegged to $i^*$, the floating fiscal response need not be exactly zero. Under a managed float the central bank may intervene, moving the system between textbook closures without fully matching either. A researcher must therefore specify whether monetary policy is described by a quantity rule, interest-rate feedback rule or exchange-rate commitment *before* computing policy multipliers.

For the model's floating closure, one useful check is

$$
q=\frac{(1+m)Y-A+bi-gG}{x},\quad
Y=\frac{M/P+hi^*}{k}.
$$

The equations show why a fiscal increase is accompanied by a decline in $q$ (real appreciation) when output is money-market pinned. They do not tell us whether a real exchange rate of 1.5 is plausible or how quickly its movement occurs. Expectations, imported inflation and balance-sheet constraints may make the adjustment slow or destabilizing.

## Editorial and verification status

The numerical equilibrium is original and synthetic; it is **not peer reviewed**. The model does not predict actual policy effects, especially in large economies. Its equations should be checked against alternative quotation conventions and modern balance-sheet formulations before public instruction.
