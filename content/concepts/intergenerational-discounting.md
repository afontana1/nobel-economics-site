---
slug: intergenerational-discounting
title: "Intergenerational discounting: ethics, growth and uncertainty"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Intergenerational discounting: ethics, growth and uncertainty

**Definition.** Intergenerational discounting concerns how a social evaluation compares consumption, health, environmental quality and welfare for people living at different dates. The *pure rate of time preference* is distinct from discounting monetary consumption costs and benefits; confusing these parameters can obscure both ethics and market opportunity costs. Climate decisions make the difference especially consequential because mitigation costs may occur now while avoided damages arrive over decades or centuries. See [social cost of carbon](social-cost-of-carbon.md), [dynamic carbon shadow prices](dynamic-carbon-shadow-price.md), and the [2018 chapter](../chapters/2018.md).

## 1. Welfare objective and marginal utility

A basic representative-agent social welfare function is

$$
W=\sum_{t=0}^{\infty}\frac{1}{(1+\rho)^t}L_tu(c_t),\qquad u(c)=\frac{c^{1-\eta}-1}{1-\eta},
$$

with limiting log utility when $\eta=1$. Here $L_t$ is a population or welfare weight, $c_t$ per-person consumption, $\rho$ the pure preference discount parameter, and $\eta$ the elasticity of marginal utility with respect to consumption. Under differentiability and perfect capital-market assumptions, an approximate Ramsey expression is $r\approx\rho+\eta g$ for constant consumption growth $g$. Using the exact continuous-time expression $r=\rho+\eta g$ requires continuous compounding and the corresponding continuous-time utility setup. This is an economic model relation, not an ethical proof that a unique $\rho$ or $\eta$ is correct.

If expected future consumption grows, marginal utility of an extra dollar falls for a concave utility function. That is an economic argument for discounting consumption benefits even when a planner gives future persons equal intrinsic ethical concern. Conversely, very low or negative growth for vulnerable regions can raise the welfare value of future consumption despite the passage of time. The social discount rate may vary by region, state and horizon rather than remain constant.

## 2. A transparent present-value comparison

In a synthetic example, avoiding future damages generates 100 currency units in year 50, while mitigation costs 30 now. At constant annual real discount rate 3%, the present value of benefits is $100/(1.03)^{50}\approx22.81$, below cost 30; at 1%, the value is $100/(1.01)^{50}\approx60.80$, above cost. The policy ranking reverses solely because of discounting. This demonstrates sensitivity, not which rate a society ought to use. Both numbers assume a certain, monetary, single future payoff and neglect other climate co-benefits or risks.

One cannot choose a high social rate simply because a particular private asset offers high returns: private returns may carry risk, market power, taxes or scarcity rents. Nor can one infer that a low ethical pure-time-preference rate means physical capital should not earn an opportunity return. A proper evaluation must distinguish social intergenerational welfare weights, risk adjustment and the marginal opportunity cost of public funds.

## 3. Risk and declining certainty-equivalent rates

If the future discount rate is uncertain and persistent, the long-horizon expected discount factor may behave differently from discounting at the average rate. Suppose with equal ex ante probability a constant annual rate for the entire 100-year horizon is 1% or 5%. Then the expected discount factor for a unit payoff is

$$
P_{100}=\tfrac12(1.01)^{-100}+\tfrac12(1.05)^{-100}.
$$

Because the lower-rate scenario loses value much more slowly, it dominates the far-distant factor. This reasoning underlies work on declining certainty-equivalent discount rates, but it is conditional on how uncertainty is modeled; randomly redrawing rates each year creates different algebra. If climate damages are greatest in states where marginal utility of consumption is high, a risk-adjusted shadow price can increase rather than decline under seemingly modest expected damages.

## 4. Distribution across time and space

A global monetary aggregation that gives each dollar the same weight values the same physical harm differently when willingness to pay depends on wealth. Equity weighting seeks to make these choices explicit but introduces contested social-welfare judgments. Some harms are irreversible or non-substitutable, such as species extinction or cultural heritage loss, and translating them into utility-equivalent money requires assumptions beyond market data. A high projected aggregate GDP does not ensure all future groups are richer or resilient.

Population weighting also matters. A welfare sum proportional to the number of future people can favor very different policies from average-welfare criteria; discounting utility and discounting persons are not the same operation. A model should state whether its social objective is utilitarian, prioritarian, or constrained by rights or temperature ceilings, and whether future emissions trading rents are included as transfers or genuine resource benefits. These decisions can dominate fine adjustments to growth forecasts.

## 5. Policy and empirical use

Cost-benefit analysis should record the numeraire year, whether prices are real or nominal, the treatment of market risk, and sensitivity to discount curves. Distant benefits in infrastructure, public health and environmental preservation are especially rate-sensitive. Climate models often combine uncertain productivity growth with uncertain physical damages; a single 'discount-rate sensitivity' run may not capture correlated catastrophic outcomes. [Integrated assessment models](integrated-assessment-models.md) require the chosen discount scheme to be consistent with their welfare objective.

When a government uses declining social discount rates or distributional weights, those are legitimate policy choices but need clear documentation. Analysts should report results as a range conditioned on transparent ethical assumptions rather than say the discount rate was 'measured' with scientific certainty. Cross-country evaluations may need separate projections for income, adaptation and vulnerability. International cooperation also introduces strategic delay: discounting future benefits at the national level can reinforce free riding even when global damages are large.

## 6. Assessment and interpretation

**A.** A benefit of 121 occurs in two years. At 10% annual discount rate, **solution:** its present value is $121/(1.1)^2=100$.

**B.** Set $\rho=.01$, $\eta=2$ and growth $g=.02$ in the continuous-time Ramsey approximation. **Solution:** $r=.01+2(.02)=.05$, or 5% per year. The computation is mechanical and does not establish an ethically preferred 5% rate.

**C.** A critic says a pure preference rate of zero means the time value of consumption is zero. **Solution:** false: diminishing marginal utility plus expected growth can still imply a positive consumption discount rate.

## 7. Sources, disagreement and scholarly status

[Arrow and colleagues (2013)](https://doi.org/10.1126/science.1235665) discuss future-generation cost-benefit valuation; [Weitzman (1998)](https://doi.org/10.1006/jeem.1998.1052) explores uncertain long-horizon discounting; [Nordhaus (2007)](https://doi.org/10.1257/jel.45.3.686) evaluates alternative discount assumptions in debate over the Stern Review. These sources take distinct approaches and should not be collapsed into a consensus rate. The numbers above are synthetic. Ethical choice, statistical forecasts, uncertainty premiums and long-horizon policy impacts require independent specialist assessment. See [climate public-goods game](climate-public-goods-game.md) for the political economy of delayed cooperation.

## 8. Time consistency and institutional interpretation

An institution may announce a declining schedule of certainty-equivalent discount rates for long horizons because future discount rates are persistently uncertain. Such a schedule can be appropriate for present evaluation, but its implementation through successive governments raises a time-consistency problem: what today's government calls a distant benefit eventually becomes near-term, and its future successors may evaluate it differently. The solution is not automatic; transparent commitments, periodic updates and legally specified evaluation rules can affect whether policy plans survive political turnover.

Uncertainty about economic growth is distinct from uncertainty about the social preference rate. If consumption and climate damages are negatively correlated, high damages tend to occur when marginal utility is high; treating those damages as independent of future consumption can understate risk-adjusted welfare losses. Conversely, technological advances can alter both abatement costs and climate resilience. A single discount rate cannot subsume these correlations without restrictive assumptions. Explicit states of nature and welfare aggregation are often better than choosing an unexplained 'conservative' high or low rate. The debate is as much about ethics and intergenerational institutions as about financial mathematics.
