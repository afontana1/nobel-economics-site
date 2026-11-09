---
slug: human-capital
title: "Human capital: investment in skills, earnings and identification"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [1992, 2000, 2001, 2021]
---

# Human capital: investment, productivity and returns

**Definition.** Human capital is an economically productive stock of learned skills, knowledge, experience, and health, built and maintained through investment. It is a modeling category for some capabilities, **not an ethical valuation of people**. Becker's investment framework makes intertemporal choices central; Mincer's earnings equation and later causal studies address the empirical returns to schooling. See [general and specific training](general-and-specific-training.md), [education signaling](education-signaling-and-human-capital.md), and the [1992 Nobel chapter](../chapters/1992.md).

## 1. Economic investment rather than a wage correlation

A student faces direct education costs (fees, equipment, travel), opportunity costs (forgone earnings and experience), uncertainty, and possibly liquidity constraints. Extra education may raise future productivity or provide useful credentials; the decision is forward-looking but not necessarily financially optimizing. Let $C_0$ denote current total private cost, $\Delta y_t$ the later increment in **after-tax** earnings attributable to the investment at date $t$, and $r$ a discount rate that is consistent with the risk and inflation units of those earnings. A stylized present-value calculation is

$$
NPV=-C_0+\sum_{t=1}^{T}\frac{\Delta y_t}{(1+r)^t}.
$$

If costs recur while studying, each cost requires its own discount date. If the benefit is a risky stream, discounting its expected value at an arbitrary risk-free rate need not be appropriate; risk preferences, borrowing rates, and the option to switch careers matter. Positive *private* NPV does not establish a positive *social* NPV when tuition subsidies, taxes, externalities and displacement enter.

## 2. The calculus behind schooling choice

Suppose a continuous schooling investment $S$ generates annual earnings $Y(S)$ after study, schooling cost $C(S)$, and a common present-value conversion factor $D$ for the remaining working life. An interior optimum solves

$$
\max_S\; D Y(S)-C(S),\qquad D Y'(S)=C'(S).
$$

If there is a convex cost of study, $C''(S)>0$, and diminishing incremental productivity, $Y''(S)<0$, the first-order condition can determine an optimum. But the duration of the subsequent work life normally **falls** with additional years of education: treating $D$ as constant is a simplification. Where college completion itself changes earnings discontinuously, a smooth marginal condition may fail and the problem should compare discrete alternatives. Nonpecuniary benefits—health literacy, civic participation, satisfaction—and costs can be important even if absent from the wage equation.

## 3. Fully solved private-return example

In an invented case, one additional year of education costs $10{,}000$ in fees and $20{,}000$ in forgone earnings now. It increases after-tax earnings by $6{,}000$ at the end of each of the next ten years, with a 5% annual discount rate. The annuity factor is $a_{10}=(1-1.05^{-10})/.05\approx7.721735$. Hence

$$
NPV=-30{,}000+6{,}000\frac{1-1.05^{-10}}{.05}
\approx16{,}330.4.
$$

For this **constructed** cash flow, schooling has positive financial NPV. If the incremental annual earnings were only $3{,}000$, NPV would instead be around $-6{,}834.8$. Neither result says how much education *causes* wages to increase in the population. Attrition from school, earnings shocks, financing interest, and an uncertain career horizon could change the private decision considerably.

## 4. Mincer earnings functions and what a coefficient means

A widely used empirical specification is

$$
\log w_i=a+\rho S_i+\gamma_1 X_i+\gamma_2X_i^2+\varepsilon_i,
$$

where $S_i$ denotes schooling and $X_i$ experience. If $\rho=.08$, another year correlates with approximately an 8% difference in log earnings, and the corresponding exact wage ratio is $e^{.08}\approx1.08329$. That is an **association**, not necessarily an internal rate of return or treatment effect. Ability and family background influence both schooling and earnings; compulsory-schooling policies, school quality, geographic access, and tuition affect selection. In addition, the wage series may be measured only among employed people, producing sample-selection bias if employment responds to education.

A causal schooling effect may differ by person, level, field, institution, cohort and labor-market conditions. An instrument that moves marginal individuals into schooling can identify a local average treatment effect for compliers under exclusion and monotonicity, not a universal return. Policy evaluations need dynamic earnings including unemployment, taxes, and forgone income. Heckman, Lochner and Todd emphasize that simple Mincer coefficients can diverge from marginal internal rates of return when the schooling and wage profiles are nonlinear.

## 5. Dynamic accumulation and depreciation

A simple human-capital law of motion is $h_{t+1}=(1-\delta)h_t+I_t$, where $I_t$ is effective investment and $\delta$ skill depreciation. The model illustrates that time spent training and using skills can affect future productivity; it is not an engineering equation with universal observed $\delta$. Some competencies become obsolete after technological change, while experience may build interpersonal and management capability. Workers can also acquire general skills on the job without a formal credential, and employers can subsidize such training when retention, information, or wage bargaining generate returns. See [general and specific training](general-and-specific-training.md).

An optimal path balances the opportunity cost of learning today against its shadow value tomorrow. Skill depreciation can make mid-career retraining valuable even if a static calculation favors immediate work. Human capital may complement physical investment or be harmed by ill health, displacement, or discrimination. Social constraints—childcare, housing, segregation, immigration policy, credential recognition—can shape investments irrespective of individual ability or preferences.

## 6. Signaling, general equilibrium and counterexamples

One cannot infer that a premium on college degrees measures the productive contribution of courses. The [signaling](signaling.md) account offers a different mechanism: costly credentials may reveal an unobserved trait even without raising productivity. General equilibrium introduces another issue: if everyone earns the credential while jobs do not change, relative ranking and wage premia may fall. Conversely, widespread education can complement innovation and raise productivity for many people at once. The theoretical possibility of credential signaling does not prove education is useless; both mechanisms can coexist.

A counterexample helps distinguish concepts: two equally skilled workers perform the same tasks, but one cannot afford licensing that the employer requires. A credential premium can then reflect access and regulation, not superior productivity. A second example arises where an extra qualification makes workers eligible for occupations with firm-specific rents, rather than increasing physical output in their current jobs. These mechanisms require different evidence and policy responses.

## 7. Empirical research agenda and welfare

To evaluate training policy, compare long-term earnings, completion, employment, migration, and other outcomes between credible treatment and counterfactual groups. Record participants' preexisting skills and program take-up. An offer of training is not the same treatment as actual attendance. Randomized admission among eligible applicants can identify an offer effect, but external validity depends on who applied and whether expansion crowds out other workers. Institutional instruments also need plausible exclusion restrictions. Cost-benefit analysis should count social costs and tax transfers carefully without double counting. For welfare beyond wages, survey conditions, health and household time; a purely earnings-based measure omits valuable nonmarket outcomes.

## 8. Solved problems

**Exercise A.** A credential raises annual after-tax earnings by $4{,}000$ for five years and costs $14{,}000$ today, discounting at 5%. Is the financial NPV positive? **Solution:** annuity factor $(1-1.05^{-5})/.05\approx4.329477$; NPV $\approx4{,}000(4.329477)-14{,}000=3{,}317.91$.

**Exercise B.** An OLS regression gives schooling coefficient $.06$. Does that mean each year produces exactly a 6% earnings return? **Solution:** No. Exact wage ratio is $e^{.06}-1\approx6.184\%$, and the coefficient may be confounded by ability, selection and signaling; it is also distinct from a life-cycle internal rate of return.

**Exercise C.** A program increases graduate wages but reduces employment among untrained workers. How should the social return be assessed? **Solution:** Include displaced workers' earnings, program resources, tax consequences and any positive externalities. The treated group's wage increment alone is insufficient.

## 9. Primary sources, attribution and verification status

Foundations: [Becker (1962), investment in human capital](https://doi.org/10.1086/258724); [Mincer (1974), earnings and experience](https://www.nber.org/books-and-chapters/schooling-experience-and-earnings); [Card (1999), causal schooling research](https://doi.org/10.1016/S1573-4463(99)03011-4); [Heckman, Lochner and Todd (2008), earnings functions and rates](https://www.nber.org/papers/w13780). Publication information was checked, but this article does not replicate the original datasets or settle heterogeneous causal returns. The calculations are original teaching examples. Read [education signaling](education-signaling-and-human-capital.md), [2021 Nobel methods](../chapters/2021.md), [1992 Becker chapter](../chapters/1992.md), and the [bibliography](../catalog/bibliography.md).
