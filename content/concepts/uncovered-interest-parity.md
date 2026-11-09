---
slug: uncovered-interest-parity
title: "Uncovered interest parity: exchange-rate expectations and risk"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2013]
---

# Uncovered interest parity: exchange-rate expectations and risk

## Definition and the central distinction

**Uncovered interest parity (UIP)** is an equilibrium benchmark linking the interest-rate differential to the expected percentage change in the exchange rate when investors are willing to hold domestic and foreign *unhedged* one-period assets without an expected return premium. The word *uncovered* matters: investors do not lock in the final conversion rate with a forward contract. UIP is an economic hypothesis requiring expectations and risk assumptions, whereas covered interest parity is a contract-arbitrage relation subject to funding frictions. Neither says that high-yield currencies must appreciate or depreciate with certainty.

Let $E_t$ denote domestic currency per unit of foreign currency. Thus an increase is domestic depreciation. A domestic one-period deposit pays $1+i_t$. A foreign deposit, converted initially at $E_t$, pays $(1+i_t^*)E_{t+1}/E_t$ in domestic currency next period. The foreign return is uncertain when $E_{t+1}$ is not hedged. Under risk neutrality and comparable credit, tax and liquidity characteristics, equality of **expected arithmetic gross domestic-currency returns** gives

$$
1+i_t=(1+i_t^*)\frac{\mathbb E_t[E_{t+1}]}{E_t}.
$$

Therefore, $\mathbb E_t[E_{t+1}]/E_t=(1+i_t)/(1+i_t^*)$. For small rates and small exchange-rate changes, expected depreciation is approximately $i_t-i_t^*$. Taking logs without approximation does not generally permit swapping expectation and logarithm: $\mathbb E[\log E_{t+1}]\ne\log\mathbb E[E_{t+1}]$. Risk aversion adds covariance terms and an endogenous currency risk premium; adding a generic wedge without defining its sign convention is a frequent source of errors.

## Research lineage and empirical puzzle

International asset pricing and early interest-parity scholarship motivate the benchmark. Fama (1984) decomposed forward exchange-rate movements into expected future spot movements and premiums, highlighting that forward exchange rates poorly predict subsequent spot rates in many samples. Modern work studies carry-trade premia, intermediary constraints and state dependence. Those findings do not contradict pure no-arbitrage with **hedged** contracts, because the unhedged payoff contains exchange-rate risk. Link to [1999 Nobel economics chapter](../chapters/1999.md), [2013 finance chapter](../chapters/2013.md), and [impossible trinity](impossible-trinity.md).

## Solved example 1: exact expected depreciation

Suppose domestic one-year interest is 8%, foreign interest is 3%, and today's spot quote is $E_t=2$ domestic units per foreign unit. The risk-neutral UIP benchmark yields $\mathbb E_t E_{t+1}=2(1.08/1.03)\approx2.09709$. Expected depreciation is $4.854\%$, not exactly 5%, because the simple-rate approximation neglects the foreign gross return in the denominator. A single realized outcome at $E_{t+1}=1.9$ or $2.2$ does not by itself refute the hypothesis; the restriction concerns the forecast distribution and conditional expected payoff.

## Solved example 2: exchange-rate risk changes returns

An investor initially exchanges $100$ domestic units at $E_t=2$ and obtains 50 foreign units. At 3% foreign interest, the investor holds 51.5 foreign units next year. If $E_{t+1}=2.2$, the domestic payoff is $113.30$, a realized return of 13.3%; if $E_{t+1}=1.8$, payoff is $92.70$, a realized loss of 7.3%. A domestic 8% deposit would instead yield $108$ under the assumed absence of default. There is no riskless way to infer the superior future asset from today's nominal yields. Expected returns and risks must be jointly evaluated.

## How tests work and why naive regressions fail

The common empirical regression relates ex post exchange-rate depreciation to the prior interest differential, sometimes using a forward premium. Under appropriate expectation and orthogonality assumptions, the benchmark slope is near one. But realized depreciation equals expected depreciation plus a forecast error; a time-varying risk premium enters the same regression and may correlate with interest differentials. Overlapping forecast horizons produce serially correlated errors; regime changes, crisis tails and measurement conventions also complicate inference. A negative estimated coefficient often called the forward-premium puzzle does not logically prove arbitrage profit after trading costs and tail risk.

Good practice states whether the dependent variable uses the domestic-per-foreign or inverse quote, whether observations are arithmetic or log changes, and whether interest rates match currencies, maturities, credit risk and tax treatments. Instruments and survey expectations have their own measurement problems. The forward rate is not generally a direct observation of market expected future spot: pricing also embeds risk, hedging demand and collateral constraints.

## Failure case, distribution and policy

Consider a high-interest currency with rare but severe depreciation in crises. Investors may earn carry income for years, then lose it rapidly when funding tightens. A one-year average may conceal exposure to precisely those global states in which marginal utility is highest. Risk premiums compensate some investors for bearing this tail exposure; realized profits do not demonstrate an exploitable free lunch. Currency mismatches also make a UIP-motivated portfolio strategy risky for firms borrowing in foreign money and earning domestic revenues.

For monetary policy, an interest-rate increase can be associated with immediate currency appreciation followed by expected depreciation, depending on how future policy and risk premiums are revised. Observing contemporaneous appreciation after a surprise hike is not a denial of UIP. Policy analysis must specify the full expected exchange-rate path, the surprise component and how the price of risk changes. See [exchange-rate regimes](exchange-rate-regimes.md), [sterilized intervention](sterilized-foreign-exchange-intervention.md), and [Mundell–Fleming](mundell-fleming.md).

## Source-to-claim map

- [Fama (1984), *Forward and Spot Exchange Rates*](https://doi.org/10.1016/0304-3932(84)90046-1): empirical decomposition of exchange-rate forecasts and forward premia.
- [Mundell (1963), *Capital Mobility and Stabilization Policy*](https://doi.org/10.2307/139336): open-economy policy context, distinct from a complete modern currency-risk model.
- [Obstfeld, Shambaugh and Taylor (2005), *The Trilemma in History*](https://www.nber.org/papers/w10396): historical interest-rate integration, not direct proof of UIP.

## Three solved checks

**Exercise 1.** $E=5$, $i=6\%$, $i^*=2\%$. **Solution:** $\mathbb E E'=5(1.06/1.02)\approx5.19608$ under risk-neutral UIP.

**Exercise 2.** The spot rate moves from 5 to 4.5. What happened to the domestic currency? **Solution:** it appreciated by 10% in the domestic-per-foreign quotation; a log-change would be $\log(4.5/5)\approx-10.536\%$.

**Exercise 3.** Is a 4-percentage-point interest advantage guaranteed as profit? **Solution:** no. Future conversion is uncertain, and expected excess returns may reflect risk or credit/liquidity characteristics.

## Explicit risk-premium bookkeeping

If currency risk matters, define a premium $\rho_t$ as the domestic interest rate minus the expected simple domestic-currency return on the foreign deposit. This fixes the sign by definition:

$$
\rho_t=i_t-\left[(1+i_t^*)\frac{\mathbb E_tE_{t+1}}{E_t}-1\right].
$$

UIP in its zero-premium form is the special case $\rho_t=0$. With $i=8\%$, $i^*=3\%$ and a 2% expected domestic depreciation, expected unhedged foreign return is $1.03(1.02)-1=5.06\%$. The defined premium is $8-5.06=2.94$ percentage points. That difference may reflect compensation for currency risk, imperfect comparability of deposits or expectations measured with error. It is not automatically the profit available to a trader: the promised domestic return and realized foreign-currency conversion have different risk exposures. Any empirical estimate should report whether it uses arithmetic returns, log returns or futures prices and why.

## Editorial boundary

This is an **unreviewed teaching article** using synthetic examples. It does not claim that UIP is empirically true at every horizon or that particular currency investments are suitable. Academic review should confirm definitions of expected returns, sample-dependent empirical descriptions and the distinction between covered and uncovered parity.
