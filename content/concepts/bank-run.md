---
slug: bank-run
title: "Bank runs: sequential service, beliefs and liquidation"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Bank runs: sequential service, beliefs and liquidation

## 1. Definition, origins and domain

**Coordination and sequential service, not every observed bank failure** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Diamond and Dybvig explain how an institution providing valuable liquidity insurance can also be vulnerable to withdrawals sustained by expectations of other withdrawals. Their original model contains privately observed liquidity types, sequential servicing, and potentially multiple equilibria. The simple balance-sheet illustrations below are **not** reproductions of their exact preference or contract calibration. Calomiris and Kahn (1991) supply a different interpretation of demandable debt: the right to demand repayment can discipline managers. These mechanisms are complementary but not identical. Bernanke (1983) examines how destroyed lending relationships can magnify a financial crisis; it is incorrect to attribute his whole analysis to depositor coordination alone.

## 2. Sequential service and the coordination problem

Consider a bank initially financed by 100 units of demand deposits. It invests 20 in immediately liquid reserves and 80 in long projects. If held until date two, projects pay 1.5 per invested unit, so the **date-two resources** are 120 plus any unspent reserves. If sold at date one, each unit of the long project realizes only 0.7. At date one the maximum cash that can be raised by liquidation is therefore

$$
L_{1}=20+0.7(80)=76.
$$

This is not an insolvency verdict: the project is worth more when allowed to mature. But a bank promising everyone one unit on immediate demand cannot satisfy all 100 simultaneous withdrawal requests at date one. If depositors expect a queue and the later claim is uncertain, even a patient depositor may seek early payment. The queue's position matters because early claims may be served at par before assets are exhausted. Under different legal rules, pro-rata losses or suspension can change those incentives.

A stripped-down coordination matrix illustrates equilibrium selection. Suppose waiting yields a patient depositor 1.12 when others wait and 0.20 when others run; withdrawing yields 1.00 when others wait and 0.75 when others run. The first number for withdrawing early assumes a solvent institution honors par; the 0.75 is a *reduced-form expected queue payoff*, not a contract implied by our 76-unit balance sheet. If others wait, waiting is privately better; if others run, withdrawing is better. Thus both coordinated waiting and coordinated withdrawal are best-response configurations. This matrix is a classroom coordination game, **not** a complete microfoundation for original Diamond–Dybvig utility maximization.

## 3. What makes the run costly?

The liquidation loss relative to the date-two gross value of the long project is $80(1.5-0.7)=64$ in units measured at different dates. A valid present-value comparison must discount the late payoff: with a hypothetical discount factor $0.9$, the long project has present value $0.9(120)=108$ versus immediate liquidation proceeds 56, a difference of 52. This is the appropriate like-for-like comparison. Early withdrawal can destroy capital even when the underlying borrowers are productive. The damage may then be transmitted through employment, asset prices, reduced credit and disrupted payments.

Distinguish **liquidity** (available cash when due) from **solvency** (present value of assets relative to obligations), and distinguish both from **confidence**. A bank may be solvent and illiquid, illiquid because it is insolvent, or sufficiently liquid but distrusted because its balance sheet is opaque. Deposit flight is not by itself proof that beliefs were mistaken. Empirical identification must examine asset quality, uninsured deposits, lender support and the sequencing of news and flows.

## 4. Solved examples

**Example A — liquidity shortfall.** If 30 depositors demand one unit at date one, reserves of 20 leave 10 of cash to raise. At liquidation price 0.7, the bank sells $10/0.7\approx14.286$ units of long investment. Remaining investment is $65.714$ and delivers about $98.571$ at date two. A cash withdrawal of 30 has thus induced the early sale of assets that would have paid $21.429$ at maturity. Do not confuse the loss of future income with a date-one present value without discounting.

**Example B — private incentives.** Under the coordination payoffs above, waiting rather than withdrawing when others wait yields $1.12-1.00=0.12$, but waiting rather than withdrawing when others run yields $0.20-0.75=-0.55$. Each person's preferred action depends on beliefs. A government guarantee that credibly pays late claimants regardless of the queue changes the latter comparison; an announcement that cannot be financed may not.


## 5. Failure cases and extensions

The two-equilibrium story is not universal. With transparent asset-value shocks, a run can reveal genuine insolvency rather than a coordination failure. Some models with global-game signals produce a unique threshold equilibrium instead of a pair of equilibria. Wholesale funding, collateralized repo, uninsured corporate accounts, payment-system disruptions and rapid electronic transfers change withdrawal technology; one must not mechanically equate them with insured small retail deposits. Diversification across borrowers does not automatically diversify a common funding shock. Ex ante deposit contracts can also alter risk-taking and the future cost of insurance; protecting depositors is not costless insurance of all bank behavior.

## 6. Empirical identification, interpretation and application

An empirical study should assemble high-frequency withdrawals by insurance status and account type, liquid security inventories, unrealized losses, asset maturity, interbank exposures, supervisory interventions, and credible timing of public signals. A regional exposure or unanticipated policy guarantee might aid identification, but affected and comparison institutions can differ systematically. Event-study estimates are not automatically causal when depositors anticipate a rescue. Distinguish reductions in actual liquidations from mere shifts of withdrawals into other institutions. Assess both depositor welfare and the real credit consequences of distress.

**Welfare and distribution.** The key welfare object is not the count of departing depositors but the loss in feasible consumption caused by liquidation and the distribution of the loss among depositors, firms, taxpayers and other creditors. Contracts can redistribute who bears a run loss without recreating assets destroyed by forced sales. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** If reserves are 25 and 75 long units sell for 0.6, find the maximum date-one liquidity. **Solution:** $25+0.6(75)=70$; a par promise totaling 100 cannot all be met at once.

**Exercise 2.** At what minimum liquidation price $p$ could the original bank cover 100 immediately? **Solution:** $20+80p\ge100$, requiring $p\ge1$; a price of 0.7 is inadequate. This is a mechanical financing condition, not an equilibrium proof.

**Exercise 3.** If a rescue gives patient depositors a credible payoff 1.10 even during runs, which action dominates in the illustrative game? **Solution:** wait if others run because $1.10>0.75$ and wait if others wait because $1.12>1.00$; the withdrawal coordination equilibrium disappears *for those stipulated payoffs*.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Diamond and Dybvig (1983), Bank Runs, Deposit Insurance, and Liquidity](https://doi.org/10.1086/261155). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Calomiris and Kahn (1991), demandable debt](https://business.columbia.edu/faculty/research/role-demandable-debt-structuring-optimal-banking-arrangements).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [liquidity transformation](liquidity-transformation.md); [deposit insurance](deposit-insurance.md); [credit crunch](credit-crunch.md); [delegated monitoring](delegated-monitoring.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r