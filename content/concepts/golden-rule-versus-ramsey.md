---
slug: golden-rule-versus-ramsey
title: "Golden rule versus Ramsey: steady consumption and discounted welfare"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2006]
---

# Golden rule versus Ramsey: steady consumption and discounted welfare

## Two optimization questions, not two contradictory theories

The **golden rule** asks which sustainable capital intensity maximizes consumption per effective worker on a steady path. The **Ramsey** problem asks which feasible path of consumption and capital maximizes an explicitly specified discounted utility objective over time. They typically recommend different long-run capital intensities because saving one more unit today has a current opportunity cost while the future return arrives over many periods. Ramsey's formulation includes a discount rate and the curvature of utility; the golden-rule steady-consumption condition does not.

Compare the measured returns discussed in [growth accounting](growth-accounting.md). The relevant intellectual lineage includes Ramsey's 1928 optimal-saving analysis, Solow's 1956 neoclassical accumulation model, Phelps's 1961 golden rule, and subsequent optimal-growth work including Cass and Koopmans. These results are associated with different articles and should not be attributed to a single prize citation. The [2006 Nobel chapter](../chapters/2006.md) addresses Phelps's research, while [golden-rule capital](golden-rule-capital.md) explains the steady-consumption calculation and Ramsey optimal growth expands the dynamic optimization.

## A shared production framework

Let production per effective worker be $f(k)$, with positive diminishing marginal product; let $n$ denote population growth, $g$ labor-efficiency growth, and $\delta$ depreciation. The effective-worker resource equation is

$$
\dot k=f(k)-c-(n+g+\delta)k.
$$

Holding $k$ constant, sustainable consumption is $c^{ss}=f(k)-(n+g+\delta)k$. Maximizing this with respect to $k$ gives the golden-rule condition

$$
 f'(k_{GR})=n+g+\delta.
$$

This is a physical tradeoff: extra productive output is set equal to the replacement investment needed to hold capital per effective worker constant. It contains no impatience or direct valuation of the transition.

## A Ramsey objective and Euler condition

Consider an infinitely lived representative household with per-capita consumption $C(t)$, CRRA utility $u(C)=(C^{1-\sigma}-1)/(1-\sigma)$ for $\sigma>0$ and $\sigma\ne1$ (or $u(C)=\log C$ at $\sigma=1$), and discount rate $\rho>0$. Assume standard interior solutions, competitive rental markets and the usual no-Ponzi and transversality restrictions. A canonical Ramsey Euler equation for *per-capita* consumption is

$$
\frac{\dot C}{C}=\frac{1}{\sigma}\big[f'(k)-\delta-\rho\big].
$$

On a balanced-growth path, per-capita consumption grows at the exogenous labor-efficiency rate $g$. Imposing $\dot C/C=g$ produces the Ramsey modified-golden-rule condition

$$
 f'(k_R)=\delta+\rho+\sigma g.
$$

Notice that population growth $n$ enters the capital resource requirement but not this Euler equation under the stated household-welfare normalization and market assumptions. Different demographic welfare objectives and intergenerational aggregation rules may change the dynamic conditions. Writing the two expressions side by side shows that the Ramsey condition generally differs from $f'(k_{GR})=\delta+n+g$.

## Solved example 1: the two steady-state choices differ

Take $f(k)=\sqrt{k}$, $n=0.02$, $g=0$, $\delta=0.05$, $\rho=0.04$, and $\sigma=2$. The golden-rule marginal product is $n+g+\delta=0.07$. Since $f'=1/(2\sqrt{k})$, $k_{GR}=(0.5/0.07)^2\approx51.02$. The Ramsey required marginal product is $\delta+\rho+\sigma g=0.09$, implying $k_R=(0.5/0.09)^2\approx30.86$. Because marginal product declines with $k$, the Ramsey stock is lower. Golden-rule steady consumption is approximately $\sqrt{51.02}-0.07(51.02)=3.5714$; Ramsey's steady consumption is $\sqrt{30.86}-0.07(30.86)\approx3.3951$. The fact that the Ramsey path may generate *lower eventual consumption* is compatible with its higher discounted lifetime utility under the specified assumptions.

## Solved example 2: a special equality case

If labor-efficiency growth is zero and $n=\rho=0.03$, with depreciation $\delta=0.05$, then both rules require $f'(k)=0.08$ regardless of $\sigma$. With $f(k)=\sqrt{k}$, both yield $k=(0.5/0.08)^2=39.0625$. In the more general balanced-growth algebra, equality of the two steady-state targets requires $n+g=\rho+\sigma g$, or $\rho=n+(1-\sigma)g$. That is a particular parameter restriction, not a deep equivalence of welfare objectives.

## Counterexample and boundary conditions

Suppose policymakers observe that capital per effective worker is below the golden-rule level. It does not follow that forcing current households to save enough to reach that stock rapidly will improve their welfare. A family whose consumption is near subsistence may value a small current unit much more highly than an extra unit far in the future. Ramsey preferences give a formal weight to the time profile; distributional and ethical questions remain even with a representative household. The social value of future generations can be represented in different ways, which changes the answer.

One must also check whether an interior solution and balanced-growth path exist. Borrowing constraints, irreversible investment, multiple types of capital, government debt, environmental constraints, market power, and uncertain returns invalidate simple textbook shortcuts. Neither formula alone decides whether a country's observed investment rate is above or below its social optimum. In an open economy, domestic capital can be financed from abroad; national saving is not equal to domestic capital formation period by period.

## Intergenerational interpretation

The Ramsey objective typically places utility from later dates at a smaller present weight through positive time discounting. There is no single ethically mandatory discount rate, and the distinction between social time preference and market investment returns becomes especially important for very long-lived projects. A golden-rule comparison can illuminate sustainable physical possibilities while remaining silent about how to weigh present poverty against future prosperity. Researchers should therefore state the welfare criterion before labeling any allocation over- or under-accumulated.

## Measuring inputs and policy implications

Estimating a marginal *social* product requires prices, depreciation and production elasticities, none of which is observed without modeling assumptions. Aggregate capital may include buildings, machines, software and intangible assets with very different economic lives. Estimating $\rho$ and $\sigma$ from consumer behavior is also difficult; interest rates reflect risk, liquidity, taxation and institutional conditions. The representative-agent Ramsey equation cannot reproduce all heterogeneous household saving patterns.

Pension policy, capital taxation, infrastructure investment and public debt can change accumulation and intergenerational allocation. Their welfare appraisal should evaluate the whole transition, including financing, risks and who receives capital income. A mechanically higher long-run consumption level does not demonstrate that every generation benefits. Ramsey planning itself is not beyond criticism: welfare weights, discounting and intergenerational ethics are explicit normative assumptions.

## Sources and attribution

- [Ramsey (1928), *A Mathematical Theory of Saving*](https://doi.org/10.2307/2224098): foundations of intertemporal optimal saving.
- [Phelps (1961), *The Golden Rule of Accumulation*](https://www.jstor.org/stable/1812790): steady-consumption accumulation benchmark.
- [Solow (1956), *A Contribution to the Theory of Economic Growth*](https://doi.org/10.2307/1884513): aggregate capital accumulation in neoclassical growth.
- [Attanasio (2015), *Frank Ramsey's A Mathematical Theory of Saving*](https://doi.org/10.1111/ecoj.12229): modern scholarly interpretation of Ramsey's lineage, not an original 1928 result.

## Exercises and solutions

**Exercise 1.** With $n=0.01$, $g=0$, $\delta=0.06$, and $\rho=0.04$, what marginal products characterize the two steady states? **Solution:** golden rule $0.01+0.06=0.07$; Ramsey $0.04+0.06=0.10$.

**Exercise 2.** Holding $n,g,\delta$ fixed, if $\rho$ rises, what happens to Ramsey $k_R$ for a strictly concave technology? **Solution:** the target marginal product rises, so capital intensity falls as long as the interior solution exists.

**Exercise 3.** Does a larger $c^{ss}(k_{GR})$ imply a greater utility for every household today? **Solution:** no. The path requires transitional resource sacrifices, households differ, and the golden rule does not specify time preferences or distributional weights.

## Editorial provenance

This is an **unreviewed teaching manuscript**. The Euler equation depends on canonical household and market assumptions; all parameters are synthetic. Full proof of dynamic optimality requires conditions beyond the steady-state identities reported here.
