---
slug: delegated-monitoring
title: "Delegated monitoring: verification economies and bank incentives"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Delegated monitoring: verification economies and bank incentives

## 1. Definition, origins and domain

**Costly verification and incentives for monitors, not a proof of universal bank superiority** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Diamond's delegated-monitoring theory asks why dispersed savers pool funds in a specialized lender rather than lending directly to individual borrowers. A centralized intermediary can reduce duplicate costly verification. But the intermediary itself must be supervised or disciplined. Diamond's 1984 paper develops the cost-minimization and diversification logic; the elementary fixed-cost calculations below are original classroom simplifications, not the paper's exact equilibrium proof.

## 2. Monitoring duplication versus delegation

Suppose $N=100$ investors each fund a fraction of each of $M=20$ projects. Observing one project's realized repayment requires costly verification $c=3$. If all investors individually monitor all projects, total observation expenditure is $NMc=6,000$. A bank that monitors each project once incurs $Mc=60$. However, saver-side monitoring of the bank, deposit contract enforcement, regulatory checks and borrower discipline produce additional costs $K$. Therefore the relevant condition for intermediation to be cheaper is

$$
Mc+K < NMc,
\qquad K < (N-1)Mc.
$$

With $K=400$, the intermediary's total verification cost is 460, saving 5,540. This extreme numerical example assumes complete duplicate inspections in direct finance. Real-world dispersed lenders can use trustees, ratings and securities markets, so direct lending need not be nearly that wasteful. The comparative-static lesson is that monitoring specialization has benefits **only after** its own incentive and agency costs are included.

## 3. Diversification and monitoring the monitor

Let each borrower's repayment have variance $\sigma^2$ and pairwise correlation $\rho$. A bank equally exposed to $M$ projects has portfolio-average variance

$$
\mathrm{Var}(\bar Y)=\frac{\sigma^2}{M}[1+(M-1)\rho].
$$

For independent projects ($\rho=0$), increasing $M$ from 1 to 25 cuts variance to $\sigma^2/25$; for $\rho=0.20$, the variance at 25 projects is $(1+24(0.2))/25\sigma^2=0.232\sigma^2$. Common shocks make diversification much less effective. In Diamond's theory, diversification helps make the bank's obligation to investors more predictable and can economize on monitoring **the bank itself**. It is not a blanket assertion that every diversified bank is safe in a systemic crisis.

There is a principal–agent problem at two levels: borrower to bank, then bank to depositor. Depositors cannot always see the bank's effort, borrower outcomes or asset substitutions. Capital, disclosure, demandable debt and supervisory verification may discipline the intermediary, but those instruments also carry real costs. In some settings a run threat supplies discipline; in others it produces costly coordination failures. The competing models should not be conflated.

## 4. Solved examples

**Example A — net monitoring savings.** $N=50$ investors finance 10 loans. One inspection costs 2. Separate verification costs $50(10)(2)=1,000$. A bank pays $10(2)=20$ plus 100 in bank oversight, totaling 120. Saving is 880, not the gross duplicate-monitoring savings of 980.

**Example B — correlated portfolios.** With borrower repayment standard deviation 10, $M=25$, and $\rho=0.2$, the average-loan standard deviation is $10\sqrt{0.232}\approx4.817$. It does not fall to 2, the independence benchmark.


## 5. Failure conditions

The pooled bank may be worse than direct finance if monitoring effort is unobservable, managers can expropriate funds, projects have highly correlated losses, or compliance costs exceed the saved verification expense. Loan securitization can make ultimate risk ownership dispersed even if origination remains centralized. Automated public credit records may reduce duplication, changing the comparative advantage of traditional banks. Relationship lending can be valuable where borrower information is soft and hard to transfer; this complicates resolution after a lender fails.

## 6. Empirical identification, interpretation and application

An empirical test could compare borrowing terms, default prediction and project survival after changes in credit information sharing or bank branch entry. Observed lower interest rates do not reveal monitoring savings if loan composition and borrower risk also change. Creditor monitoring expenditures are often unobserved and must be proxied carefully. The model makes qualitative predictions about the value of information and diversification; verifying its exact optimal contracting results requires checking the original paper's conditions, not just these numerical illustrations.

**Welfare and distribution.** Costly information gives monitoring organizations value but also means those organizations may become hard to replace during failures. Recovering their borrower-specific records and working relationships is part of the social cost of disruption and part of the case for careful financial resolution. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** If $N=8,M=30,c=4$, what maximum oversight cost $K$ leaves delegation cheaper? **Solution:** $(8-1)(30)(4)=840$.

**Exercise 2.** With $M=10,\rho=0.5$ and $\sigma^2=100$, compute portfolio variance. **Solution:** $100(1+9(0.5))/10=55$.

**Exercise 3.** Why can correlated defaults reverse diversification benefits? **Solution:** the common covariance term does not vanish as $M$ grows; with positive fixed $\rho$, limiting variance approaches $\rho\sigma^2$ rather than zero.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Diamond (1984), Financial Intermediation and Delegated Monitoring](https://doi.org/10.2307/2297430). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Diamond (1984), Oxford journal abstract](https://academic.oup.com/restud/article-abstract/51/3/393/1545858).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [credit rationing](credit-rationing.md); [bank run](bank-run.md); [asset specificity](asset-specificity.md); [moral hazard](moral-hazard.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r