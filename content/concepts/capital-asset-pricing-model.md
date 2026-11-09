---
slug: capital-asset-pricing-model
title: "Capital asset pricing model: market beta and the equilibrium price of risk"
status: substantial-first-pass-unreviewed
revision: v3.9
related_prize_years: [1990, 2013]
---

# Capital asset pricing model: market beta and the equilibrium price of risk

**Definition.** The capital asset pricing model (CAPM) predicts a linear relationship between an asset's expected excess return and its exposure to the aggregate market portfolio. In the classical Sharpe–Lintner benchmark, only covariance with the market's return is *priced* at the margin; an asset's idiosyncratic variance can be diversified away. CAPM is an equilibrium theory under restrictive assumptions, not a numerical law equating realized returns with fitted beta every year.

## 1. State the assumptions before the formula

A common textbook derivation assumes a single investment horizon, competitive price taking, investors who evaluate portfolios using mean and variance (supported by quadratic utility or suitable return distributions), common beliefs about expected returns and covariances, frictionless trading, and borrowing and lending at one risk-free rate. All investors can choose the same risky tangency portfolio; market clearing identifies that portfolio with the value-weighted aggregate risky wealth portfolio. Real-world indices omit private assets and human capital, so a broad equity index is a *proxy*, not the theoretical market portfolio.

Under these assumptions the expected return of asset $i$ satisfies

$$
E[R_i]-R_f=\beta_i\{E[R_M]-R_f\},\qquad
\beta_i=\frac{\operatorname{Cov}(R_i,R_M)}{\operatorname{Var}(R_M)}.
$$

$R_f$ is the risk-free simple gross or net return with consistent units; all variables must be in matching return conventions. The factor loading beta is not the probability that the asset will rise, the fraction of wealth invested, or a causal effect of market fluctuations. A beta of 1.5 means the asset's covariance with the market is 1.5 times the market variance, not that it will rise 15% when the market rises 10% in every period.

## 2. Derive the security market line from portfolio optimality

Let $w$ be the vector of risky portfolio weights funded by excess return over a risk-free asset, $\mu-R_f\mathbf1$ expected excess returns, and $\Sigma$ the return covariance matrix. A mean–variance investor solves

$$
\max_w\; w^\top(\mu-R_f\mathbf1)-\frac{\gamma}{2}w^\top\Sigma w.
$$

With unconstrained trading and positive-definite $\Sigma$, the first-order condition is

$$
\mu-R_f\mathbf1=\gamma\Sigma w.
$$

If all investors' risky demand is proportional to the same tangency portfolio, market clearing means aggregate risky demand is proportional to market weights $w_M$. Thus $\mu-R_f\mathbf1=\lambda\Sigma w_M$. The component for asset $i$ is $E[R_i]-R_f=\lambda\operatorname{Cov}(R_i,R_M)$. Apply the same relationship to the market portfolio: $E[R_M]-R_f=\lambda\operatorname{Var}(R_M)$. Dividing the asset equation by the market equation yields the CAPM beta formula, provided market variance is positive.

This derivation shows why *covariance* and not individual standard deviation appears. In a fully diversified market portfolio, an extra security's idiosyncratic shock can be nearly diversified away; a shock that reduces market wealth in bad states cannot. The derivation also reveals the assumptions behind the result: constrained holdings, heterogeneous beliefs, nontradable human capital and a different horizon may break two-fund separation.

## 3. Worked beta and alpha examples

**Synthetic example A.** Take risk-free annual expected return $R_f=3\%$, expected market return $E[R_M]=9\%$, and a stock beta of 1.2. CAPM predicts

$$
E[R_i]=3\%+1.2(9\%-3\%)=10.2\%.
$$

If its actual sample mean is 13%, the sample mean exceeds the CAPM benchmark by 2.8 percentage points. That is *not* proof of free profit. Even with a perfectly specified CAPM, realized returns deviate from their expectations. A serious alpha test needs a standard error, a documented sample and controls for data mining.

**Synthetic example B — covariance rather than volatility.** Suppose market return variance is $0.04$ and covariance between stock and market returns is $0.03$. Then beta is $0.03/0.04=0.75$. A stock can have high total volatility while beta is only 0.75 if much of its risk is idiosyncratic. By contrast, its expected CAPM premium is $0.75$ times the market premium, even when its standard deviation is large.

**Synthetic example C — zero-beta security.** An asset with beta zero has expected return $R_f$ in the classical model. This need not mean the asset has a certain payoff: it can have idiosyncratic risk but no market covariance. The zero-beta asset need not be risk-free in every individual outcome; CAPM prices only the market component of its exposure under the benchmark assumptions.

## 4. An empirical test is jointly a test of the market proxy

One standard test estimates individual-security market betas in time-series regressions, then asks whether average excess returns rise with beta in a cross-sectional design. Fama and MacBeth's 1973 procedure introduced influential repeated cross-sectional regression methods. Estimated beta is noisy and often time-varying; errors-in-variables can bias slopes. The cross section may contain correlated residuals and changing firm characteristics. Fama and French's later factor evidence documents patterns not well summarized by market beta alone, motivating alternative benchmarks.

The *Roll critique* is instructive: a test using a stock index does not test the theoretical portfolio of all marketed wealth directly, because the true market portfolio may be unobservable. A favorable beta–return fit for a proxy supports that particular model and proxy, not a universal proof of the CAPM. Likewise a rejected relation may reflect market-proxy errors, changing investment opportunity sets or omitted sources of risk rather than a failure of rational investor behavior.

In the classical CAPM, any well-diversified portfolio of risky securities can lie below the security market line if inefficient; the pricing equation is for individual securities' *expected returns* in equilibrium, while the *capital market line* describes efficient portfolios' expected return per unit of total portfolio standard deviation. Confusing beta-based pricing with total-risk portfolio efficiency produces mistaken comparisons.

## 5. Extensions and boundaries

A zero-beta version of CAPM can be derived under restrictions on risk-free borrowing, but its intercept is no longer necessarily the observed Treasury rate. Intertemporal CAPM permits additional hedging factors when expected returns or investment opportunities vary; consumption CAPM prices exposure to consumption growth rather than a market-index proxy. Taxes, leverage limits and different investment horizons can produce deviations without allowing costless arbitrage.

Asset managers sometimes estimate betas on monthly returns over a rolling window. Such estimates depend on frequency, corporate-action adjustment, nonsynchronous trading, leverage changes and sampling period. An index's realized premium is not a structural constant. Relying on a single beta to forecast next month's return is especially hazardous when the market premium itself is uncertain.

## 6. Solved exercises

**Exercise 1.** With $R_f=2\%$, market expected return 8% and beta 1.5, calculate the CAPM return. **Solution:** $2+1.5(8-2)=11\%$. This is a *conditional expected benchmark*, not an investment guarantee.

**Exercise 2.** An asset has covariance with the market of 0.012 and the market variance is 0.024. Compute beta. **Solution:** $\beta=0.5$. Even if the asset's own variance is 0.1, its market beta remains 0.5 given the specified covariance.

**Exercise 3.** A diversified portfolio has beta 1, but realized return is -15% during a crisis. Is CAPM violated by that single outcome? **Solution:** No. The model constrains an expectation, not each realized draw; evaluating it requires repeated observations and a model of conditional moments.

## Primary literature and connected research

- Sharpe (1964), [*Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk*](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x): equilibrium beta pricing.
- Markowitz (1952), [*Portfolio Selection*](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x): the mean–variance foundation.
- Fama and MacBeth (1973), [*Risk, Return, and Equilibrium: Empirical Tests*](https://doi.org/10.1086/260061): cross-sectional methodology and the risk–return relationship.
- Fama and French (1993), [*Common Risk Factors in the Returns on Stocks and Bonds*](https://doi.org/10.1016/0304-405X(93)90023-5): empirical limitations of a single market factor.

See [portfolio choice](portfolio-choice.md), [mean–variance frontier](mean-variance-frontier.md), [factor pricing](factor-pricing.md), [the joint-hypothesis problem](joint-hypothesis-problem.md), and the [2013 Nobel chapter](../chapters/2013.md). Calculations are **constructed examples**, not an original-data CAPM replication or a recommendation about any security.
