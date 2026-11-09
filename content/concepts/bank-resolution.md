---
slug: bank-resolution
title: "Bank resolution: creditor hierarchy, continuity and least-cost choices"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Bank resolution: creditor hierarchy, continuity and least-cost choices

## 1. What resolution does, and what it cannot promise

Bank resolution is the legal and operational process for dealing with a failing bank while protecting specified depositors, enforcing creditor priorities and limiting disruption to critical functions. A resolution regime is not equivalent to a central-bank liquidity loan, nor is it a promise to protect every bank investor. Unlike normal corporate bankruptcy, payment, deposit and settlement continuity may be urgent public concerns. Sound resolution planning attempts to make it possible to impose losses on shareholders and creditors without allowing the financial network to collapse.

The institutional rules vary across jurisdictions and through time. In the United States, the FDIC generally uses a least-cost requirement for its deposit insurance fund when resolving insured banks, subject to applicable law and exceptions. Purchase-and-assumption transactions, bridge-bank arrangements, deposit payouts and asset sales are distinct methods. One should not apply the same legal creditor hierarchy automatically to foreign subsidiaries, broker-dealers, holding companies or systemically important nonbanks.

## 2. A stylized loss waterfall, with priorities made explicit

Let the failed estate produce $R$ after liquidation and settlement. Suppose claims are grouped in seniority classes $k=1,\ldots,K$ with admitted amounts $C_k$. Without cross-class guarantees, a simplified payout recursion is

$$
P_k=\min\{C_k,\max(0,R-\sum_{j<k}P_j)\}.
$$

In this textbook recursion, losses first fall on the lowest-ranking claimants because higher-ranking classes are paid first. But priority depends on statute, collateral, specific asset pledges and administrative expense rules. A guarantee may transfer depositor losses to an insurance fund rather than erase the loss, and subrogation can then place the insurer into the creditor queue. The real distribution of losses is a legal and accounting problem as well as an economic one.

For example, suppose recoverable assets are 80 and there are secured claims 15, administrative claims 5, insured depositor claims 50, uninsured depositor claims 30 and subordinated bonds 10; assume for illustration exactly this priority order. The first three classes receive 15, 5 and 50, leaving 10 for uninsured depositors and nothing for subordinated debt. Total nominal claims are 110, so unpaid claims total 30. The payout pattern is a **constructed priority example** rather than a representation of an actual bank receivership.

## 3. Comparing resolution strategies without hiding contingent costs

A planner should compare the present value of costs under credible strategies, not just the immediate cash transfer. A simplified insurance-fund cost of resolution option $s$ is

$$
C_s=\operatorname{PV}(\text{insured-payout and assistance}_s+\text{administration}_s-\text{recoveries}_s).
$$

The comparison must include asset-recovery uncertainty, discounting, operational costs and potential value from keeping payment functions running. A bid from a healthy acquiring institution may save the insurer money if deposits and selected assets transfer on terms that improve recoveries relative to piecemeal liquidation. A bridge bank can buy time, but also creates funding, governance and risk-management questions.

The least-cost test is a legal requirement concerning the specified fund and eligible transactions. It is not automatically equivalent to the welfare-maximizing intervention for society as a whole. Temporary bank closure can impose unmeasured costs on credit users; conversely a generous bailout may transfer wealth to creditors and weaken future incentives. Analysts should report fund costs, fiscal exposure and systemwide welfare separately.

## 4. Solved numerical cases and interpretation

**Case A — absolute-priority waterfall.** With the claims and 80 recoverable assets above, the assumed rank order pays 15, 5, 50, 10 and 0. Uninsured deposits recover $10/30=1/3$ of face value. Subordinated debt receives zero. Note that treating insured deposits as senior here is a **specified toy assumption**; real legal priorities must be checked for the jurisdiction and entity.

**Case B — estimated least-cost comparison.** Suppose receivership liquidation would cost an insurance fund 18 units in discounted payout and administration after recoveries, while a qualified purchase-and-assumption offer is estimated to cost 14 units. With the same accounting basis, option two is cheaper by 4. It would be incorrect to use the comparison to claim that option two raises total social welfare by 4 without examining borrower disruption, creditors and possible guarantees.

## 5. Failure cases and policy boundaries

Useful empirical evidence includes receivership recoveries, auction bids, deposit flows, uninsured depositor losses, bank service disruptions and borrower outcomes after failure. Compare observationally similar failed institutions with different resolution arrangements only after considering selection: the largest or most interconnected banks are more likely to receive unusual treatment. A seemingly lower realized loss can reflect stronger collateral, more favorable macroeconomic conditions or the timing of asset sales rather than a superior resolution method.

Studies should distinguish ex ante loss expectations from ex post recoveries. Record the observation date, legal hierarchy, relevant guarantees, deposit insurance fund exposure, tax cost and counterfactual borrower credit. Without those details, a single failure-rate statistic cannot answer whether a resolution framework credibly protects payments while imposing losses on risk-bearing investors.

## 6. Evidence, identification and validation design

**Exercise 1.** A stylized estate has 60 assets, senior claims 25 and junior claims 50. How much do junior creditors receive? **Solution:** $\min(50,60-25)=35$, a 70% recovery.

**Exercise 2.** Two feasible strategies have estimated net fund costs 11 and 16. What does a least-cost comparison select? **Solution:** the option costing 11, assuming figures share the same discounting, risk and legal basis.

**Exercise 3.** Why would a deposit insurer paying claims still need a legal claim against the estate? **Solution:** subrogation permits recovery from the bank's remaining assets; the insurance payment transfers who bears timing and default risk, rather than necessarily making the underlying loss disappear.

## 7. Assessment problems and worked solutions

A bank that is economically solvent but short of immediately usable cash may be stabilized by credible collateralized liquidity; resolution is not necessarily required. Conversely, providing liquidity to a genuinely insolvent bank cannot by itself rebuild equity. Legal losses may be delayed by disputed valuations, complex derivatives, foreign jurisdictional conflicts or information-system failure. The supervisory capacity to value assets and identify depositors is a crucial assumption, not an administrative detail.

A systemic exception to a normal resolution rule can be justified only within applicable legal procedures; it cannot be inferred from the analyst's preference for continuity. A repeated expectation of saving unsecured creditors may reduce market discipline and change funding incentives. But highly punitive creditor treatment can also destabilize short-term funding if counterparties cannot evaluate their priority. Clear ex ante rules and credible operational execution should be evaluated together.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [FDIC, Failing Bank Resolutions and Resolution Planning](https://www.fdic.gov/resolutions). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** The FDIC page documents its general U.S. resolution process and least-cost objective. Claim priorities and amounts in the manuscript are hypothetical and jurisdiction-dependent; readers must consult current statutes for operational decisions.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [bank run](bank-run.md); [bail in and bailout](bail-in-and-bailout.md); [deposit insurance](deposit-insurance.md); [capital adequacy requirements](capital-adequacy-requirements.md); [residual control rights](residual-control-rights.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
