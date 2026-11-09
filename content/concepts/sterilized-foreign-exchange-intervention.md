---
slug: sterilized-foreign-exchange-intervention
title: "Sterilized foreign-exchange intervention: balance sheets and signaling"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2004]
---

# Sterilized foreign-exchange intervention: balance sheets and signaling

## What the policy does

**Sterilized foreign-exchange intervention** occurs when a monetary authority buys or sells foreign-currency assets while offsetting the initial effect of that transaction on its domestic monetary base or other chosen liquidity aggregate. For example, buying foreign currency with newly created domestic reserves adds central-bank foreign assets and domestic monetary liabilities; selling domestic assets or issuing sterilization bills can absorb the new liquidity. A bank may instead conduct intervention through derivatives or another public institution, making the consolidated balance sheet more complicated.

Sterilization separates two questions: has the central bank changed domestic base money, and has it changed the relative supply or information content of assets held by the market? Keeping base money constant does **not** imply that all yields, risk premia, expectations and exchange rates remain constant. Nor does an announced intervention by itself prove any durable exchange-rate effect. The ability and cost of sterilization depend on market depth, policy credibility, currency exposures and the interest earned on reserves relative to sterilization liabilities.

## Historical debate and research lineage

Earlier frictionless models with perfectly substitutable assets suggest that a sterilized swap of domestic for foreign securities has little independent effect when it conveys no information. Dominguez and Frankel (1993) studied intervention data and emphasized portfolio and information channels; Sarno and Taylor (2001) reviewed evidence of potential effectiveness, especially for signals about policy intentions and coordinated public operations. These are conditional empirical findings, not proof of a universal effect size. [Exchange-rate regimes](exchange-rate-regimes.md) and the [1999 chapter](../chapters/1999.md) provide the open-economy setting.

## Accounting and a portfolio-balance illustration

Let the central bank hold foreign assets $R$ and domestic assets $D$, financed by monetary liabilities $H$, with equity and other positions omitted. Its simplified identity is

$$
H=R+D,\qquad \Delta H=\Delta R+\Delta D.
$$

A foreign-asset purchase $\Delta R=+50$ initially raises the base by 50 if $D$ is unchanged. Sterilizing it with a sale of 50 domestic assets gives $\Delta D=-50$, so $\Delta H=0$. The private sector's portfolio changes: it holds fewer foreign assets and more domestic assets after the transaction, all else equal. In a stylized mean–variance setting with imperfectly substitutable currencies, required expected excess return might respond to the net risk exposure $B$ through $\rho(B)=\gamma B$, $\gamma>0$. Then reducing private exposure by 50 changes the required premium by $-50\gamma$ in the chosen units. The premium response is a **functional assumption**, not an accounting implication.

A second proposed mechanism is signaling. If private agents believe an intervention predicts future domestic monetary tightening, the exchange rate can react immediately even though today's base remains unchanged. A third mechanism uses coordination: intervention may resolve dispersed beliefs about a desired rate or help a disorderly market find liquidity. Each mechanism has different observables and is therefore testable in principle.

## Solved example 1: the sterilization transaction

Suppose $R=400$, $D=600$, $H=1,000$. The bank buys $80$ of foreign assets. Before sterilization, $R=480$, $D=600$, $H=1,080$. It then sells $80$ of domestic assets, leaving $R=480$, $D=520$, $H=1,000$. Domestic base money is unchanged. Gross foreign-currency exposure and interest-income composition have changed. A simple claim that sterilization must be costless is unwarranted because domestic liabilities and foreign assets can earn different interest rates and change in value.

## Solved example 2: a presumed portfolio wedge

Suppose the constructed premium rule is $\rho(B)=0.0002B$ (rates in decimal units) and private foreign-currency risk exposure falls from $B=200$ to $B=150$. Before intervention $\rho=0.04$ (4 percentage points); afterward it is $0.03$ (3 points). The 1-percentage-point change follows the chosen linear rule, **not** a parameter estimated from Dominguez–Frankel or any particular market. If investors instead treat domestic and foreign assets as perfect substitutes and intervention reveals no information, one can set $\gamma=0$ and the same accounting swap generates no premium effect.

## Identification, secrecy and confounding

Authorities commonly intervene in response to extreme exchange-rate moves, so a naive correlation between intervention and subsequent appreciation is confounded by reverse causality and mean reversion. Public announcements and secret transactions may have different information effects, but secret intervention is harder to observe. Other central banks' actions, interest-rate signals, sovereign funding conditions and concurrent capital rules also change currency prices. High-frequency event studies can exploit precise timestamps, yet news released near the intervention can remain an alternative explanation.

Research should document transaction amount, instrument, currency pair, settlement date, whether the operation was preannounced, and the sterilization offset. Reserve changes alone are a weak proxy because valuation shifts, interest receipts and debt service move official reserves without spot-market intervention. Derivatives can shift exposure with little change in headline reserves. A proper causal claim compares an intervention with a credible counterfactual path for both market liquidity and the anticipated monetary-policy stance.

## Risks, distribution and why this is not a fourth trilemma option

A central bank that issues high-yield domestic bills while holding low-yield foreign reserves may record quasi-fiscal losses; a depreciation can instead produce valuation gains in domestic currency. Accounting gains are not identical to social gains, and central-bank losses can have fiscal consequences even if they do not mechanically force insolvency. If intervention stabilizes currency markets, importers and foreign-currency borrowers may benefit; exporters or holders of foreign assets can face offsetting costs. Political support depends on these distributional effects.

Sterilized operations do not make the [impossible trinity](impossible-trinity.md) vanish. Sustained defense of a strong peg with free capital flows and independent rates requires durable market segmentation, credible policy convergence or some other adjustment; a one-time portfolio swap cannot guarantee such compatibility. The theoretical effect of intervention can be nonzero under imperfect substitutes while still being too small to defend a fundamentally inconsistent regime. The sign can also change across episodes as risk premia and credibility shift.

## Research sources and what they support

- [Dominguez and Frankel (1993), *Does Foreign Exchange Intervention Work?*](https://www.piie.com/bookstore/does-foreign-exchange-intervention-work): empirical analysis using intervention records and information mechanisms.
- [Sarno and Taylor (2001), *Official Intervention in the Foreign Exchange Market*](https://doi.org/10.1257/jel.39.3.839): literature survey of signaling, portfolio and coordination channels.
- [Obstfeld and Rogoff (1995), *The Mirage of Fixed Exchange Rates*](https://doi.org/10.1257/jep.9.4.73): limitations of defending fixed rates against credibility problems.

## Assessment with solutions

**Exercise 1.** $\Delta R=-30$, $\Delta D=+30$. **Solution:** $\Delta H=0$; a reserve sale has been fully sterilized.

**Exercise 2.** $\Delta R=+20$, $\Delta D=-12$. **Solution:** $\Delta H=+8$; intervention is only partially sterilized.

**Exercise 3.** If $\gamma=0$ in the portfolio rule and no information is conveyed, what is the modeled premium change? **Solution:** zero, despite a nonzero change in the central-bank asset mix.

## The separate question of carrying cost

Sterilization often swaps foreign-currency assets for domestic bills. If the central bank earns foreign yield $i^*$ on an incremental stock $R$ and pays domestic rate $i$ on financing of equal size, a stripped-down annualized carry measure is

$$
C_{\mathrm{carry}}\approx(i-i^*)R.
$$

For $R=100$ domestic-currency-equivalent units, $i=6\%$ and $i^*=3\%$, that measure is $3$ units annually. Actual realized profit can differ sharply because foreign principal must be revalued as $E$ changes, bills roll over, and asset duration differs. If domestic currency depreciates, foreign assets can generate a valuation gain in domestic units; that is not a social free lunch because private agents' currency exposures and consolidated public debt matter. Clear fiscal reporting should distinguish expected carry, realized valuation and liquidity support. An intervention can be effective yet expensive, ineffective yet profitable by luck, or effective only when accompanied by communication.

## Editorial limitations

Every balance-sheet number and premium coefficient here is hypothetical. The article is an **unreviewed teaching manuscript**, not an assessment of an ongoing central-bank operation. Cross-check instrument-specific market mechanics and local institutional rules before practical application.
