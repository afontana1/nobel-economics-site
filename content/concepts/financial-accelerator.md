---
slug: financial-accelerator
title: "Financial accelerator: net worth, external finance and cyclical amplification"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Financial accelerator: net worth, external finance and cyclical amplification

## 1. Definition, origins and domain

**Amplification through external finance premia and collateral, not generic recession correlation** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

The financial accelerator links borrower balance sheets to the external cost of financing investment. A negative shock reduces firm net worth or collateral values; higher agency costs then raise the external finance premium, reducing investment and potentially depressing net worth further. Bernanke and Gertler (1989) develop a net-worth channel, while Bernanke, Gertler and Gilchrist (1999) place it inside a dynamic quantitative framework. The following static and two-step calculations isolate the feedback; they are not a calibration or replication of the 1999 equilibrium simulations.

## 2. The wedge between internal and external funds

Let $qK$ be the market value of a firm's collateral assets and $N$ be internal net worth. A stylized external finance premium declines with borrower net worth relative to required investment, for example

$$
s(N)=s_0+\frac{a}{N},\quad a>0,\qquad
\frac{ds}{dN}=-\frac{a}{N^2}<0.
$$

This functional form is an invented tractable teaching approximation; the original optimal-contract premium depends on default probabilities, monitoring costs, leverage and the distribution of returns. It makes the direction explicit: at $s_0=0.02$, $a=2$ and $N=100$, the premium is 0.04; if net worth falls to 50, it rises to 0.06. The external finance rate is the safe rate plus the premium, not the same as the loan repayment promised conditional on default.

Suppose investment demand decreases linearly with that rate: $I=120-500s(N)$ (units chosen purely for arithmetic). Then $I(100)=120-20=100$ and $I(50)=120-30=90$. If investment helps determine future earnings and next-period net worth, the borrowing wedge propagates the original loss. This form holds the risk-free rate and expectations fixed; in a general-equilibrium crisis all may change simultaneously.

## 3. Collateral-price feedback

An alternative mechanism makes borrowing limited by collateral $B\le m qK$. If firms need external funds and must sell assets when financing tightens, lower aggregate asset demand can reduce $q$, tightening the constraint again. Write a local reduced-form feedback $q=q_0-\eta S$, with $S$ forced sales, and $S=S_0+\theta(q_0-q)$ with nonnegative sensitivity. Then

$$
q_0-q=\eta[S_0+\theta(q_0-q)]
\implies q_0-q=\frac{\eta S_0}{1-\eta\theta},
$$

provided $\eta\theta<1$. With $\eta=0.1$, $\theta=2$ and initial forced sales $S_0=10$, the price loss is $1/0.8=1.25$, larger than the direct $\eta S_0=1$. This toy relation is a reduced-form feedback illustration, not a general claim that all market prices respond linearly to sales. If $\eta\theta\ge1$, this linear interior solution fails to produce a stable finite fixed point; nonlinear constraints and dynamics become central.

## 4. Solved examples

**Example A — the premium.** With $s_0=.02,a=2$, and $N=50$, $s=.06$. At $N=40$, $s=.07$. Under $I=120-500s$, investment falls from 90 to 85.

**Example B — multiplier.** With $S_0=10$, $\eta=.1$, $\theta=2$, the total price decline is 1.25. The amplification factor is $1/(1-.2)=1.25$, not an estimated business-cycle multiplier.




## 5. When the accelerator is weak or absent

A firm with abundant cash and no borrowing need may respond little to a bank loan rate shift. A borrower whose liabilities and revenues are hedged can be less sensitive to asset revaluations. If stronger lenders step in immediately, one bank's capital loss need not reduce overall credit. Moreover, a firm whose profitability drops may invest less because desired capital falls, not because financing constraints bind. Financial acceleration is a joint model of shocks and funding frictions: it does not imply that every association between leverage and recession severity is causal. The direction can also be affected by expectations and macroeconomic policy responses.

## 6. Empirical identification, interpretation and application

Testing the accelerator requires firm-level balance sheets, net worth, leverage, collateral values, lending relationships, contractual rates and investment. Instruments based on plausibly exogenous asset-price or lender-funding changes may help identify credit supply, but exclusion can fail if those shocks affect demand. Heterogeneity should be explicit: predictions are often strongest for more financially constrained borrowers. A credible analysis separates gross financing costs, risk-free rates and expected defaults and tracks the borrowing response over time rather than relying on a single observed correlation.

**Welfare and distribution.** Amplification is a dynamic amplification mechanism, not a universal multiplier. Estimation should establish the initial shock, the effect on borrower net worth, the resulting financing wedge, and the induced real adjustment, rather than inferring all steps from correlated asset prices and investment. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** With $s_0=.01,a=3,N=100$, compute $s$. **Solution:** $s=.01+3/100=.04$.

**Exercise 2.** With $\eta=.2,\theta=1$, and $S_0=5$, calculate price loss. **Solution:** $.2(5)/(1-.2)=1.25$.

**Exercise 3.** Why might an external finance premium rise during a recession without identifying this channel? **Solution:** the shock may also increase project default risk or reduce expected returns; separate identifying variation is needed to attribute the spread to borrower net-worth frictions.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Bernanke, Gertler and Gilchrist (1999), The Financial Accelerator in a Quantitative Business Cycle Framework](https://doi.org/10.1016/S1574-0048(99)10034-X). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Bernanke and Gertler (1989), net worth and fluctuations](https://ideas.repec.org/a/aea/aecrev/v79y1989i1p14-31.html).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [credit crunch](credit-crunch.md); [credit rationing](credit-rationing.md); [structural credit risk](structural-credit-risk.md); [foreign currency balance sheet effect](foreign-currency-balance-sheet-effect.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r