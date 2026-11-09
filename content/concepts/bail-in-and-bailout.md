---
slug: bail-in-and-bailout
title: "Bail-ins and bailouts: loss allocation, recapitalization and credibility"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Bail-ins and bailouts: loss allocation, recapitalization and credibility

## 1. The distinction that matters: who absorbs losses

A **bail-in** imposes losses on designated shareholders and creditors, often converting eligible debt into equity or reducing principal, so a failing institution can be recapitalized without an equivalent direct public injection. A **bailout** uses public resources or guarantees to support a distressed firm or its claimants. These labels do not settle whether an intervention is lawful, welfare enhancing, or a transfer to wealthy investors. The economic assessment depends on the claims affected, the cost of discontinuity, the government's fiscal risk and the credibility of loss sharing.

There are three timing problems. Before a crisis, creditors price expected default and rescue. During a crisis, authorities face a pressure to preserve payments and avert contagion. Afterward, investors update their beliefs about future treatment. A policy that is optimal given sunk investments may create bad funding incentives when anticipated. This is a version of the broader time-consistency problem developed by Kydland and Prescott, applied to prudential policy rather than to a monetary-policy Phillips curve.

## 2. Balance-sheet arithmetic of recapitalization

Take a bank with asset recoverable value $A$, deposits or other senior obligations $D_s$, and eligible subordinated debt $D_j$. Its pre-resolution net worth is

$$
E=A-D_s-D_j.
$$

An asset loss reduces $A$ and hence $E$ one-for-one until equity is exhausted. Converting face amount $x$ of *eligible* junior debt into equity decreases contractual debt to $D_s+D_j-x$. Ignoring transaction expenses, post-conversion accounting equity becomes $E+x$. However, the former junior creditor's new equity need not be worth the face value $x$: conversion imposes a loss if the bank's underlying assets are inadequate. This is the intended transfer of loss to investors who had contracted to bear it, subject to legal protections.

A transfer of public resources $T$ raises available bank assets or otherwise supports claimants. Its social fiscal cost is not necessarily equal to the announced guarantee's face value: contingent liabilities, expected recoveries, tax distortions and risk adjustments matter. But the contingent nature of a guarantee also does **not** make it free. A government may eventually recover some funds, yet the risk carried by taxpayers can still be significant.

## 3. An expectations game behind the safety net

Let a bank choose safe investment with private expected return $R_S$ or a risky investment with privately captured expected return $R_R$, and let $b$ be the value to bank owners of expected public support under the risky strategy. The bank chooses high risk when $R_R+b>R_S$. An ex post authority might rescue depositors or a payments platform to prevent external damage $H$, even if it prefers ex ante that owners bear risk. Rational creditors anticipate the probability of rescue and offer cheaper funding to a risky bank than they would if failure losses were fully borne by lenders.

Bail-in credibility depends on advance loss-absorbing capacity, clear creditor ranking, resolution funding, and continuity of essential services. If all potential bail-in debt is held by other fragile banks, imposing losses may simply move the crisis around the financial network. The resolution authority must therefore evaluate **who holds the claims** and whether converting debt triggers collateral or derivatives clauses.

## 4. Solved numerical cases and interpretation

**Case A — recapitalization without treating face claims as cash.** Suppose recoverable assets are 92, senior claims 85 and junior debt 12. Initial net worth is $92-85-12=-5$. Converting 9 of junior claims into equity leaves debt of $85+3=88$ and an equity cushion of $92-88=4$. Old shareholders are ordinarily wiped out in such a stylized recovery arrangement; converted creditors receive an equity interest with value 4, not a riskless repayment of their old 9-unit claim. The remaining junior creditors' 3-unit contractual claims cannot be treated as immune from legal creditor-priority rules.

**Case B — rescue incentive.** A risky strategy gives the owner incremental private expected return 3 versus safety, while anticipated rescue produces an incremental private option worth 2. The high-risk differential is 5. If enforceable loss bearing removes the 2-unit transfer but adds a 4-unit expected loss to risk-taking, the differential is $3-4=-1$, so the safer strategy is chosen in this stylized payoff comparison. It does not quantify real-world bank behavior.

## 5. Failure cases and policy boundaries

To assess a resolution regime, collect pre-failure spreads and funding maturities, holdings of loss-absorbing debt, actual claim treatment, legal entity maps and the distribution of costs between public agencies and private investors. Compare otherwise similar institutions with different contractual loss-bearing buffers, accounting for endogenous bank choice: safer banks may voluntarily issue more stable debt and face different supervisory attention.

Important outcomes include uninsured depositor runs, payments uptime, short-run credit continuity, funding risk premia, fiscal recoveries and eventual borrower investment. Public support announced at a crisis peak is highly selected; a simple difference between rescued and unrescued banks is not an unbiased estimate of rescue effectiveness. A credible design must address the fact that authorities intervene precisely when expected private failure costs are highest.

## 6. Evidence, identification and validation design

**Exercise 1.** Assets are 76, senior claims 70, junior debt 15. What is net worth? **Solution:** $76-70-15=-9$.

**Exercise 2.** In Exercise 1 convert 12 of junior debt into equity. What are contractual debt and equity? **Solution:** remaining debt $70+3=73$, equity $76-73=3$. New equity is not worth 12 merely because the converted bond had face amount 12.

**Exercise 3.** Why is anticipated rescue a different research question from the observed fiscal payout? **Solution:** decisions before a crisis depend on the probability and terms of rescue, including zero-payout states. The realized cash transfer is only one outcome among possible states.

## 7. Assessment problems and worked solutions

Bail-in cannot make the estate's preexisting economic loss vanish: it reallocates a loss and can make the recapitalized liability structure viable. A bail-in that instantly reduces critical institutions' equity can lead to secondary failures, even while limiting direct public outlays. A bailout that protects depositors during a panic may reduce costly liquidation, but rescuing subordinated creditors as well can erase the price incentive those creditors were meant to provide. The economic ranking of alternatives depends on explicit counterfactuals.

Instrument eligibility matters: insured deposits, secured claims, ordinary senior unsecured obligations, subordinated bonds and equity often have different legal status. A generic teaching example must never be substituted for actual statutory resolution powers. Deposit insurance is already a form of public contingent guarantee but is not identical to an ad hoc discretionary bailout of a failed institution's equity holders.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [FDIC, Failing Bank Resolutions](https://www.fdic.gov/resolutions). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** The official FDIC description grounds the U.S. resolution-policy context; the junior-creditor conversion illustrations do not attribute any numerical example or general international bail-in regime to that source.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [bank resolution](bank-resolution.md); [capital adequacy requirements](capital-adequacy-requirements.md); [systemic risk](systemic-risk.md); [credible commitment](credible-commitment.md); [deposit insurance](deposit-insurance.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
