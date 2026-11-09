---
slug: dynamic-carbon-shadow-price
title: "Dynamic carbon shadow prices: costates and present values"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Dynamic carbon shadow prices: costates and present values

**Definition.** A dynamic carbon shadow price is the marginal welfare value, in a specified current consumption numeraire, of preventing an extra emissions unit at a particular date. It arises from dynamic optimization with a persistent pollution stock; a properly defined social cost of carbon is the corresponding shadow damage per ton of CO2. It is a *model-dependent* opportunity cost, not necessarily the actual price in an emissions market. See [carbon-stock dynamics](carbon-stock-dynamics.md) and [social cost of carbon](social-cost-of-carbon.md).

## 1. Dynamic planning problem

Let $S_t$ denote an excess pollution stock with $S_{t+1}=\rho S_t+E_t$. Assume society receives contemporaneous net benefit $B_t(E_t)$ from emissions-producing activity and suffers current stock damage $D_t(S_t)$. In the special monetary, risk-neutral example it solves

$$
\max_{\{E_t\}}\sum_{t=0}^{\infty}\beta^t[B_t(E_t)-D_t(S_t)]
\quad\text{s.t.}\quad S_{t+1}=\rho S_t+E_t.
$$

Let $V_t(S_t)$ be discounted welfare from time $t$. Differentiate its Bellman equation. Define a nonnegative current-value stock shadow damage $\lambda_t=-V'_t(S_t)$ when the marginal stock effect reduces welfare. The envelope condition is $\lambda_t=D'_t(S_t)+\beta\rho\lambda_{t+1}$, assuming differentiability, interior policies, no direct stock benefits through other channels, and the relevant envelope simplifications. The first-order condition for emissions is $B'_t(E_t)=\beta\lambda_{t+1}$. The one-period difference in timing is critical: current emissions change the **next** period stock in this convention.

Unrolling yields the emissions shadow damage $p_t=\beta\lambda_{t+1}=\sum_{j=1}^{\infty}\beta^j\rho^{j-1}D'_{t+j}(S_{t+j})$. This expression is a discounted sum of future marginal damage times the surviving portion of the pollution pulse. If damage occurs immediately rather than after the next stock transition, the indexing must be adjusted; importing a formula without inspecting timing can create an off-by-one error.

## 2. Infinite-horizon closed-form case

Under constant marginal stock damage $d>0$, constant survival $\rho<1$, and $0<\beta<1$, the price becomes

$$
p=\frac{\beta d}{1-\beta\rho}.
$$

Set $\beta=.95$, $\rho=.8$, and $d=10$ invented currency units per stock unit per year. Then $p=9.5/(1-.76)=39.5833$. This is higher than the first year's discounted damage of 9.5 because the pulse persists. If $\rho$ falls to .5 with all else fixed, $p=9.5/(1-.475)\approx18.0952$. The comparative static illustrates persistence, not an empirical claim that real CO2 follows one geometric decay.

A finite-horizon version with $H$ future damage periods is $p_H=\beta d[1-(\beta\rho)^H]/[1-\beta\rho]$. It converges to the infinite-horizon expression as $H$ grows and $\beta\rho<1$. A 10-period truncation in the given example yields about $37.04$, which leaves a positive tail after the modeled terminal date. Reporting the horizon is necessary for interpreting any numerical carbon-shadow estimate.

## 3. Relationship to abatement and policy choice

Suppose firms can avoid a ton of emissions at marginal real resource cost $MAC_t(a)$. The current price that supports the efficient abatement level in the frictionless benchmark solves $MAC_t(a_t)=p_t$. The planner must also consider capital accumulation, low-carbon R&D, induced technological change, and leakage if the economic model contains those channels. A shadow value need not equal a legislated carbon tax when taxes also finance public expenditure, political decisions impose a fixed carbon budget, or multiple market failures interact.

A temperature constraint may generate a separate Lagrange multiplier that raises the abatement shadow price above a damages-only welfare solution. A political regulator might rationally implement a price corridor to reduce uncertainty or mitigate industrial adjustment costs, even though the idealized deterministic shadow-price path is smooth. A claim that a rising optimal carbon price must track the market interest rate confuses the stock-costate recursion with a Hotelling scarcity-rent equation; the two rely on different economic problems.

## 4. General equilibrium and ethical valuation

In a full model, utility marginal values vary as consumption and population change. Future damages are therefore discounted using *state-dependent* marginal utilities and possibly explicit welfare weights rather than a fixed $\beta$ alone. Stochastic outcomes require expectations conditional on present information and the covariance between damaged states and marginal consumption utility. A dollar of damage in a severe recession or poor region can carry a larger welfare cost than a dollar in a rich, abundant state, depending on the social welfare function.

Technological innovation and adaptation alter future damage functions and the marginal cost of controlling emissions. These are generally endogenous responses; holding them fixed simplifies a teaching example but may miss important policy feedbacks. Nonconvex tipping risks can make the shadow value discontinuous or undefined at certain states. A smooth quadratic approximation can then misrepresent high-consequence events. Numerical optimal control often needs terminal-value checks and sensitivity analysis, not only a single optimizer run.

## 5. Exercises with solved reasoning

**A.** Use $\beta=.9$, $\rho=.5$, $d=4$. **Solution:** $p=.9(4)/(1-.45)=3.6/.55\approx6.5455$, current-value monetary units per stock-unit pulse.

**B.** Suppose an abatement technology costs $C(a)=2a^2$ and $p=16$. **Solution:** $MAC=4a$, so $a=4$ at an interior optimum. This does not identify the correct price; the price is inherited from the dynamic damage problem.

**C.** At time zero the policy maker counts $D'_0(S_0)$ as damage caused by an emissions pulse that only enters $S_1$. **Solution:** timing error: that pulse has no causal effect on $S_0$ in the stated accounting convention. The first affected damage is from $S_1$.

## 6. Empirical limits, attribution and cross-references

Estimating a shadow price requires calibrated response kernels, economic baseline projections, damage assumptions and discounting. [Golosov and coauthors (2014)](https://www.nber.org/papers/w17348) develop an analytically tractable fossil-fuel taxation formula under particular equilibrium restrictions. [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) computes a numerical SCC in a richer IAM. Neither source implies the toy value 39.58. [Pindyck (2013)](https://doi.org/10.1257/jel.51.3.860) explains why IAM sensitivity can overwhelm apparent precision. A complete scholarly review still needs model-by-model costate verification, empirical damage replication and welfare-weight sensitivity. Follow [integrated assessment models](integrated-assessment-models.md), [intergenerational discounting](intergenerational-discounting.md), and the [2018 chapter](../chapters/2018.md).

## 7. Terminal conditions and policy-regime changes

For a finite horizon, the terminal costate matters. If the optimizer simply imposes a zero terminal shadow value when pollution still harms people after the modeled horizon, the resulting optimal price path may fall spuriously near the terminal date. A transparent calculation must either extend the horizon far enough or specify a defensible continuation value. This is one reason numerical integrated assessment models report sensitivity to horizon, climate response and discounting.

A costate is priced in the model's welfare numeraire. If the planner maximizes a concave utility index, the conversion from marginal utility damage to money changes with the consumption path. A monetary price calculated under a wealthy baseline is not automatically comparable to the same numerical price in a poorer or disaster-affected state. Likewise, switching from a global planner to decentralized national policy changes which damages actors internalize. Carbon prices can therefore diverge because of different objectives even if every analyst correctly implements the same physical climate mechanism.

$$
\lambda_t=D'_t(S_t)+\beta\rho\lambda_{t+1}
$$

is a conditional recursion, not an identity valid for every model containing carbon; if stock also alters economic production directly, or controls affect the stock transition nonlinearly, additional envelope terms enter.
