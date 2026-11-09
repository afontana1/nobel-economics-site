---
slug: credit-crunch
title: "Credit crunches: separating loan supply contraction from demand"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Credit crunches: separating loan supply contraction from demand

## 1. Definition, origins and domain

**Supply-side financing disruption, not any fall in observed borrowing** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

A credit crunch is a tightening of available external finance—higher effective spreads, more collateral or guarantees, and denials—relative to borrowers' opportunities, rather than merely a fall in observed lending. Bernanke's 1983 analysis emphasizes the destruction of borrower information and credit-allocation capacity during the Depression, complementary to money-supply explanations. A crisis can simultaneously reduce firms' appetite to invest and banks' willingness to lend. Without identification, falling loan quantities are not a measure of credit supply.

## 2. A simple two-curve model

Let the quantity of requested credit be $Q_D=120-10r$ and bank loan supply $Q_S=20+10r$, with $r$ a percentage-point interest rate and $Q$ in synthetic units. Market clearing requires

$$
120-10r=20+10r \implies r=5,\quad Q=70.
$$

Now a bank-capital shock shifts loan supply inward to $Q'_S=0+10r$ while demand stays fixed. The new equilibrium is $r'=6$ and $Q'=60$: spreads rise as lending falls, a pattern consistent with a supply restriction. By contrast a demand shock to $Q'_D=100-10r$ gives $r'=4$ and $Q'=60$. The same quantity decline accompanies a lower loan rate when demand falls. Real banks can ration by nonprice terms; the textbook curves do not separately model screening or collateral.

The effective borrowing rate may equal policy rate plus expected default and financing wedges:

$$
r^{\mathrm{loan}}=r^{\mathrm{policy}}+s^{\mathrm{credit}}+s^{\mathrm{liquidity}}+\tau.
$$

This is a schematic accounting decomposition, not an additive structural theorem valid for every contract. A fall in the policy rate can coincide with tightening credit if the other wedges rise more sharply. Quantities may also remain stable if borrowers draw committed lines or firms refinance through bonds; such substitution can mask distress in bank-originated loan data.

## 3. Bank capital and borrowing relationships

A bank losing equity faces lending constraints even if the policy rate is low. For example, with an 8% equity-to-risk-weighted-asset requirement and eligible equity of 8, at most 100 of risk-weighted assets can be supported at the binding ratio. If equity falls to 6 and risk weights do not change, the simple ceiling falls to 75. This mechanical relationship ignores capital raising, retained earnings, exemptions and varying risk weights. Bernanke's nonmonetary mechanism adds an additional cost: a lender failure can erase hard-won knowledge of local borrowers, and replacement lenders may require time and costly re-screening.


## 4. Solved examples

**Example A — rate–quantity sign.** The inward supply shift moves $(r,Q)$ from $(5,70)$ to $(6,60)$, while the demand shift moves it from $(5,70)$ to $(4,60)$. The rate sign is informative only if rates are consistently measured and other simultaneous shifts are ruled out.

**Example B — nonprice tightening.** A firm has an investment expected to return 9% and initially faces an all-in borrowing cost of 7%; gross expected surplus is 2 percentage points before risk adjustment. If extra collateral and monitoring requirements increase the effective cost to 10%, the project may be rejected despite an unchanged posted loan rate. Different time horizons and risk profiles must be aligned before comparing percentages.


## 5. Why observed lending is insufficient

Bank loan stocks can shrink because firms repay, securitize or default, and lending originations can rise due to precautionary drawdowns. Decomposing credit into supply and demand using bank-versus-firm panels, multiple-bank borrowers and exogenous lender capital shocks helps but does not automatically solve selection. Firms using troubled banks may differ in profitability; policies can target banks precisely when regional economies weaken. Identification needs a clearly articulated counterfactual and tests for parallel pre-trends or credible instruments as appropriate.

## 6. Empirical identification, interpretation and application

Measure bank balance sheets, collateral haircuts, approval probabilities, maturity, pricing to the same borrower, delinquency, geographic exposure and eventual employment. Distinguish loans from nonbank finance and local money creation. A bank bailout that raises loan quantities may still be costly in present-value taxpayer terms; equally, leaving healthy projects unfunded has real output losses. Distribution matters: small young firms often lack bond-market alternatives, while large firms can substitute financing sources. These are hypotheses requiring localized evidence, not one-size-fits-all facts.

**Welfare and distribution.** Policy effectiveness depends on what constraint binds. A liquidity facility is not a substitute for replenishing bank capital, and a capital infusion need not restore profitable investment when borrowers have few attractive projects. Distinguishing these channels is a precondition for evidence-based evaluation. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** With $Q_D=140-10r$ and $Q_S=20+10r$, find equilibrium. **Solution:** $r=6$, $Q=80$.

**Exercise 2.** Hold demand from the original model fixed and reduce supply intercept by 40 to $-20+10r$. **Solution:** $120-10r=-20+10r$, so $r=7$, $Q=50$.

**Exercise 3.** A bank's eligible equity falls from 10 to 7 with a binding 10% capital ratio and constant risk weights. **Solution:** the stylized capacity falls from 100 to 70 risk-weighted asset units; actual lending need not fall by exactly 30 because the bank may adjust equity or its portfolio.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Bernanke (1983), Non-Monetary Effects of the Financial Crisis in the Propagation of the Great Depression](https://www.nber.org/papers/w1054). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Bernanke (1983), original paper bibliographic information](https://ideas.repec.org/a/aea/aecrev/v73y1983i3p257-76.html).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [credit rationing](credit-rationing.md); [delegated monitoring](delegated-monitoring.md); [financial accelerator](financial-accelerator.md); [bank run](bank-run.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r