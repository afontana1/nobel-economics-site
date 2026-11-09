---
slug: structural-credit-risk
title: "Structural credit risk: default, leverage and corporate debt as contingent claims"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1997]
---

# Structural credit risk: default, leverage and corporate debt as contingent claims

**Central idea.** A structural credit model begins with the total economic value of a firm and the contractual claims against it. Default occurs when the value available for creditors is insufficient under the specified debt and default rules. In Merton's 1974 model, shareholders' limited-liability payoff is economically identical to a European call on the firm's assets. This connects corporate credit spreads to option pricing, but the result is conditional on an unusually simplified liability structure; it is not a ready-made model of every real corporate bankruptcy.

## 1. Build a balance sheet with state-contingent payoffs

Suppose the firm's assets have market value $V_0$. There is one issue of zero-coupon debt promising face amount $F$ at maturity $T$. Shareholders have limited liability, no intermediate coupons, no new financing, no bankruptcy expenses, and a well-defined terminal settlement rule. At maturity the shareholders receive

$$
E_T=(V_T-F)^+,\qquad D_T=\min(V_T,F).
$$

The accounting payoff identity is $E_T+D_T=V_T$, state by state. A firm's asset value is not the same as its observed equity market capitalization. Financial leverage makes equity a nonlinear residual claim. Below face value, shareholders receive zero while debtholders receive the available assets. Above face value, debtholders receive $F$ while shareholders claim the residual.

Rewriting debt as a risk-free bond minus a put on asset value gives

$$
D_T=F-(F-V_T)^+.
$$

This *put interpretation* reveals the credit guarantee hidden in risky debt. If the firm had a sufficiently capitalized external guarantor promising full face repayment, the guarantee's payoff would be $(F-V_T)^+$ in the idealized benchmark. Real collateral, priority structure and guarantees are more complex.

## 2. Derive the Merton pricing benchmark

Assume $V$ follows risk-neutral geometric Brownian dynamics $dV_t=rV_tdt+\sigma_V V_tdW_t^Q$ under a constant risk-free rate $r$, with frictionless trading and a tradable or spanned asset portfolio. Equity is the Black–Scholes value of a call struck at $F$:

$$
E_0=V_0\Phi(d_1)-Fe^{-rT}\Phi(d_2),
$$

$$
d_1=\frac{\log(V_0/F)+(r+\sigma_V^2/2)T}{\sigma_V\sqrt T},
\qquad d_2=d_1-\sigma_V\sqrt T.
$$

Debt follows from the balance sheet:

$$
D_0=V_0-E_0,
\quad s=-\frac{\log(D_0/F)}{T}-r.
$$

The spread $s$ is the continuously compounded *promised-yield* spread implied by the modeled price. It should not be called the expected excess return earned by debt investors: expected returns depend on default probabilities, recoveries and the physical pricing measure. The risk-neutral default probability in this simple model is $Q(V_T<F)=\Phi(-d_2)$. This is not necessarily the *real-world* probability of default under the physical probability measure $P$.

The model assumes default only at maturity. Many observed defaults occur before the final date, and actual debt has covenants, coupons, multiple maturities and strategic restructuring. Structural models with first-passage barriers, endogenous bankruptcy and multiple claim classes extend the benchmark but require different mathematics.

## 3. Worked corporate-balance-sheet example

Consider a **synthetic** firm with $V_0=120$, one-year promised face debt $F=100$, risk-free rate $r=3\%$ continuously compounded, and asset volatility $\sigma_V=25\%$. Then

$$
d_1=\frac{\log(1.2)+0.03+0.25^2/2}{0.25}\simeq0.97429,
\quad d_2\simeq0.72429.
$$

Using standard-normal cumulative probabilities gives equity $E_0\simeq25.9122$ and debt $D_0\simeq94.0878$. The asset value is recovered: $25.9122+94.0878=120$. A default-free promise of $100$ due in one year would be worth $100e^{-0.03}\simeq97.0446$; the risky debt is worth less. The promised continuously compounded debt yield is approximately 6.094%, giving spread $s\simeq3.094$ percentage points. The risk-neutral probability of terminal default is $\Phi(-0.72429)\simeq23.44\%$.

**Interpretation:** this 23.44% is a model-implied $Q$ probability, not an independently estimated historical default frequency. A claim that such a firm has a 23.44% real-world default probability would require assumptions on the asset risk premium and a separate mapping to the physical process. Likewise the 3.094-point promised spread is not solely expected loss: it reflects state-pricing and model-specific recovery.

## 4. Comparative statics and a counterexample

Holding $V_0,F,r,T$ fixed, higher asset volatility generally raises equity's call value because shareholders have limited downside but retain upside. Then $D_0=V_0-E_0$ falls, widening the promised debt spread. This result is a classic incentive problem: levered owners may prefer riskier projects even when creditors lose value. It is not a universal claim that more observed stock volatility always causes a wider spread; financing, covenants, capital injections, asset growth and market-wide risk prices can change at the same time.

As maturity approaches, a healthy company may have very little short-term credit risk; a distressed company can have a very different term structure. Even in Merton's benchmark, comparing credit spreads at different maturities without considering leverage and asset volatility is not straightforward. In real markets, short-term liquidity squeezes and early-default risk can make term structures qualitatively different from the one-barrier terminal model.

**Counterexample to asset-price observability.** Suppose the firm has traded equity worth $25$ but privately held assets and multiple layers of debt. One cannot set $V_0=25$ in the Merton asset formula: $25$ is the value of a nonlinear claim *on* the assets, not the asset value. Joint inference from equity value and observed equity volatility solves a nonlinear system; it may be unstable when the firm is deeply distressed and may not uniquely identify the asset process.

## 5. Research interpretation, measurement and limits

A research implementation must specify the debt maturity mapping, secured versus unsecured priorities, interest-rate term structure, dilution, asset payouts, covenants, market-value measurement, and the default event used for evaluation. Corporate-bond spreads also price taxes, liquidity, collateral, risk appetite and market microstructure. A spread larger than a model prediction is not conclusive evidence of mispricing or an inaccurate default rate.

Credit-risk model evaluation should compare both prices/spreads and realized default or recovery outcomes on a truly out-of-sample panel. Holdout validity is threatened by changing leverage, refinancing, sample survival and selection into bond trading. Stress testing may require jumps and correlated default shocks. Distinguish the *risk-neutral* and *physical* laws before reporting calibration accuracy. The historical publication is the 1974 Merton credit-risk paper; some simplified textbook exercises differ from its broader analyses of bond risk.

## 6. Solved exercises

**Exercise 1.** At maturity, assets are worth $70$ and promised debt is $100$. Identify equity, debt and guarantor-shortfall payoffs in the benchmark. **Solution:** $E_T=0$, $D_T=70$, and the missing promised payment is $(100-70)=30$. The payoffs reconcile: $0+70=70$.

**Exercise 2.** Using the synthetic firm above, how much value does the default put cost relative to risk-free promised debt? **Solution:** The risk-free claim is about $97.0446$ and risky debt $94.0878$, so the embedded put has value $2.9567$. This is its *current risk-neutral option value*, not an observed bankruptcy loss.

**Exercise 3.** Suppose a bond sells for $95$ and promises $100$ in one year, with a risk-free rate of 2% continuously compounded. Find the promised yield spread. **Solution:** $y=-\log(0.95)\simeq5.1293\%$ and $s=y-2\%\simeq3.1293$ percentage points. Without a loss-severity model this cannot be translated into a default probability.

## Sources, links and status

- Merton (1974), [*On the Pricing of Corporate Debt: The Risk Structure of Interest Rates*](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x): original structural credit-risk framework.
- Black and Scholes (1973), [*The Pricing of Options and Corporate Liabilities*](https://doi.org/10.1086/260062): option-based corporate-claim valuation antecedent.
- Fama and French (1993), [*Common Risk Factors in the Returns on Stocks and Bonds*](https://doi.org/10.1016/0304-405X(93)90023-5): empirical factor interpretation for bond returns, a distinct framework from structural default timing.

See [contingent claims](contingent-claims.md), [risk-neutral pricing](risk-neutral-pricing.md), [implied volatility](implied-volatility.md), [factor pricing](factor-pricing.md) and the [1997 Nobel chapter](../chapters/1997.md). This is an **unreviewed teaching reconstruction**; all numerical firm values and calculations are synthetic, and no actual corporate-default dataset is replicated.
