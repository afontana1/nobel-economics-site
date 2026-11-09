---
slug: monetary-policy-transmission
title: "Monetary-policy transmission: real rates, credit and expectations"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [1995, 2011, 2022, 2026]
---

# Monetary-policy transmission: real rates, credit and expectations

## 1. What transmission means

**Monetary-policy transmission** is the set of mechanisms through which central-bank instruments and communication alter financing conditions, spending, production, labor markets and inflation. Key channels involve expected short rates, longer-term yields, exchange rates, asset prices, bank balance sheets, external finance premia and beliefs about future income. A policy-rate increase is not automatically contractionary to the same extent in every economy; market expectations, credit conditions and the shock causing the rate change all matter.

For research purposes distinguish a predictable *policy response* to economic news from an exogenous *policy innovation*. If a central bank raises rates because it forecasts unexpectedly strong growth, subsequent output may remain high; observing that correlation does not show tightening increases output. Structural identification is essential. Bernanke and Gertler (1995) clarified how information frictions can amplify conventional interest-rate effects; Christiano, Eichenbaum and Evans reviewed identification of monetary shocks, and later New Keynesian models make the expectations channel explicit.

## 2. The real-rate demand channel

An elementary intertemporal demand equation is

$$
x_t=E_tx_{t+1}-\sigma^{-1}\bigl(i_t-E_t\pi_{t+1}-r_t^n\bigr),\quad\sigma>0,
$$

where $x_t$ is the output gap, $i_t$ nominal policy-rate equivalent, $E_t\pi_{t+1}$ expected inflation, and $r_t^n$ the natural real rate. The expression is a log-linearized Euler relation under specific household preferences, capital markets and approximation assumptions. The term $i_t-E_t\pi_{t+1}$ is an *ex ante* real rate, not simply the nominal rate minus last month's observed inflation.

If $E_tx_{t+1}=0$, $r_t^n=1\%$, $i_t=5\%$, expected inflation is 2%, and $\sigma=2$, then the real rate is 3%, the gap relative to the natural rate is 2 points and $x_t=-1$ in this model's normalized output-gap units. Lower expected inflation to 1% while keeping nominal rates at 5% and the natural rate at 1%: the real gap becomes 3 points, and output gap falls to $-1.5$. Lower inflation expectations can be contractionary *unless* the nominal path or other expectations adjust simultaneously.

## 3. Expected future rates and long yields

Under a simplified expectations hypothesis for one-year rates, a two-year yield approximately satisfies

$$
i^{(2)}_t\approx\frac{i_t+E_t i_{t+1}}{2}+TP_t,
$$

where $TP_t$ is a term premium. With current one-year rate 4%, expected next-year rate 2%, and term premium .5%, the approximate two-year yield is 3.5%. A central-bank announcement that lifts the *expected* next-year rate to 4% raises the implied two-year yield to 4.5%, even if today's short rate does not change. In practice, convexity, risk premia, maturity mismatches and financial-market segmentation complicate this approximation.

This mechanism helps explain why forward guidance, balance-sheet operations and surprise changes in expected future policy can move current financial prices. But announcement surprises also reveal information about economic prospects. Event studies must separate news about policy stance from news about growth and inflation fundamentals.

## 4. The credit channel and financial amplification

In frictionless capital markets, a firm may borrow at the relevant risk-adjusted market rate. With asymmetric information and collateral constraints, its borrowing rate can instead equal a reference rate plus an *external finance premium*. Tightening may lower asset values and cash flows, worsen borrower net worth and increase the premium. If the reference lending rate rises from 5% to 6% and the premium from 2% to 3.5%, the all-in borrowing cost rises from 7% to 9.5%, greater than the policy-rate change alone.

Bernanke and Gertler distinguish the balance-sheet channel (borrower net worth changes the premium) from bank-lending mechanisms (banks' funding and ability to supply loans change). Neither implies an observed fall in bank lending is necessarily a supply contraction: firms may demand fewer loans because sales and investment plans weaken. Identification can use bank-level heterogeneity, borrower-firm matches and policy surprises, but selection and regulatory changes remain concerns.

## 5. Asset prices, exchange rates and distribution

Tighter expected real discount rates can reduce the present value of long-duration assets, although cash-flow news may dominate. Exchange rates may appreciate after an unexpected domestic rate increase under certain uncovered-interest-parity and risk-premium assumptions, weakening net exports; exchange-rate reactions are not deterministic. Borrowers with floating-rate debt experience faster payment changes than those with fixed-rate debt. Depositors, financial intermediaries and firms with foreign-currency liabilities can experience gains or losses in opposite directions.

Transmission lags are heterogeneous. Financial markets reprice quickly, but household consumption, construction, corporate investment and contractual prices move at different speeds. Central-bank objectives depend on inflation expectations and financial stability as well as headline GDP. An interest-rate path that controls inflation may still create concentrated employment or debt-service burdens; the aggregate output gap does not report the distributional impact.

## 6. From demand to inflation

Combine the demand equation with a forward-looking Phillips relation $\pi_t=\beta E_t\pi_{t+1}+\kappa x_t+u_t^{cost}$. A monetary tightening that lowers $x_t$ tends to reduce inflation relative to the model baseline when expectations and cost shocks are fixed. Yet a simultaneous adverse supply shock can increase inflation despite lower output. The policy regime, shock timing and expectations are jointly determined in an equilibrium solution; adding an interest-rate coefficient to a static inflation equation does not establish causality.

Real-world central banks also operate under lower bounds, reserve and banking regimes, asset-purchase programs and fiscal constraints. Changes in the policy instrument need not translate one-for-one into private lending rates. Treat the textbook chain as a framework for tracing restrictions and identifying shocks, not an empirically calibrated forecast for all episodes.

## 7. Worked questions

**A. Real-rate gap.** If $i=4$, $E\pi=1.5$, $r^n=1$, $E x_{t+1}=0$, $\sigma=1.5$, what is $x_t$? **Solution:** ex ante real gap $4-1.5-1=1.5$; $x_t=-1$.

**B. Yield expectations.** Current one-year rate 3%, next expected 5%, term premium .25%; approximate two-year yield? **Solution:** $(3+5)/2+.25=4.25\%$.

**C. Credit spread.** Reference rate rises by 1 point and the external-finance premium rises by 1.5 points. What is the all-in borrowing-rate change? **Solution:** $2.5$ percentage points, assuming simple addition and no offsetting contract terms.

**D. Causal inference.** Policy rates and unemployment both rise in a sample. Can the rate coefficient in a simple regression identify a policy shock? **Solution:** No. The bank's endogenous response, expectations, credit demand and supply shocks need to be distinguished.

## 8. Duration and delayed transmission

Present value offers a separate view of the interest-rate channel. For a claim to receive $100$ in five years, under a constant annual discount rate $r$ its simple price and sensitivity are

$$
P(r)=\frac{100}{(1+r)^5},\qquad \frac{dP}{dr}=-\frac{500}{(1+r)^6}.
$$

At 3%, $P\approx86.26$; at 4%, $P\approx82.19$. A one-percentage-point increase in the discount rate lowers this fixed payoff's value by about $4.07$, or 4.7% of its initial value. This stylized duration effect differs from the valuation of an equity share whose expected cash flows may improve simultaneously with growth news.

A basic dynamic response can be represented by $x_{t+1}=\rho x_t-\gamma(r_t-r_t^n)$, with $|\rho|<1$ and $\gamma>0$. With $x_0=0$, $\rho=.6$, $\gamma=.5$, and a one-period real-rate gap of 2 points, $x_1=-1$. If future gaps are zero, $x_2=-.6$ and $x_3=-.36$. This lag structure is a fabricated reduced-form propagation mechanism, not a derived central-bank model; its value is to demonstrate why rate changes and output effects may peak at different times.

Asset prices can move on announcements long before consumption and employment adjust. Any empirical transmission analysis should specify which outcome, horizon, interest-rate maturity, policy regime and information surprise it is estimating.

## 9. Source audit and conceptual links

- [Bernanke and Gertler (1995), *Inside the Black Box*](https://www.nber.org/papers/w5146): identified credit-channel hypotheses; NBER record and journal abstract checked.
- [Christiano, Eichenbaum and Evans (1999), monetary policy shock review](https://www.nber.org/papers/w6400): shock-identification evidence and limitations; original NBER version verified.
- [Woodford (2003), *Interest and Prices*](https://press.princeton.edu/books/hardcover/9780691010496/interest-and-prices): reference for forward-looking monetary framework; publisher route (book not bundled).

Read [new Keynesian IS](new-keynesian-is.md), [forward guidance](forward-guidance.md), [credit crunch](credit-crunch.md), [structural shock identification](structural-shock-identification.md), [uncovered interest parity](uncovered-interest-parity.md), and the [2011 chapter](../chapters/2011.md). The rate changes and outputs are hypothetical calculations, not current policy forecasts. No historical impulse response or causal estimate was replicated. **Status: substantive teaching revision, unreviewed.**
