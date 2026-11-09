---
slug: capital-adequacy-requirements
title: "Bank capital requirements: leverage, risk weights and endogenous risk"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Bank capital requirements: leverage, risk weights and endogenous risk

## 1. Capital is loss-absorbing funding, not a pile of idle cash

Bank equity capital is the residual funding claim after liabilities, measured subject to regulatory accounting rules. A minimum capital requirement seeks to limit the probability and external cost of bank distress and to align owners' incentives with losses borne by creditors and society. Capital is **not** interchangeable with liquidity: a bank may have a high equity ratio while lacking immediately saleable cash to meet withdrawals, or a liquid asset portfolio while facing a deeply negative net worth.

Modern prudential regimes use several measures, including leverage ratios and risk-weighted capital ratios. The Basel Committee's framework establishes international minimum standards and related buffers, but jurisdictional implementation, transitional rules and bank-category differences matter. Readers must consult the current applicable rule before calling any illustrative numerical percentage a binding legal threshold.

## 2. Balance-sheet ratios and the mechanics of loss absorption

Let reported assets be $A$, liabilities $D$, equity $E=A-D$, risk-weighted assets $RWA=\sum_jw_jA_j$, and eligible regulatory capital $C$. A toy accounting leverage equity ratio is $E/A$ and a risk-weighted capital ratio is

$$
\operatorname{CapitalRatio}=\frac{C}{\sum_j w_j A_j}.
$$

In practice regulatory capital definitions differ from simple accounting equity; a Basel leverage ratio also uses its own specified exposure measure. If market asset values fall by $\Delta A$ with debt obligations unchanged, residual equity falls by the same amount: $E'=E-\Delta A$. Thus an institution financed with 10 equity units and 90 debt units on assets worth 100 can lose all equity after a 10-unit asset write-down. At an asset loss of 12, book economic net worth becomes $-2$ absent new capital or a reduction in creditor claims.

Risk weights permit differentiated treatment of asset exposures, but the estimated riskiness of an asset can be model-dependent. A bank might respond to a more binding ratio by retaining earnings, issuing stock, selling assets, reducing lending, securitizing loans or changing risk composition. Regulation of a fixed asset book does not by itself forecast the new equilibrium size of the bank.

## 3. Private risk-shifting and the social wedge

Under limited liability, bank shareholders own a residual payoff analogous to a call option on the bank's assets, whereas creditors face downside losses after equity is exhausted. Holding promised debt repayments fixed, more dispersion in asset outcomes can raise the value of that option in a simple frictionless payoff model. Shareholders may then prefer risk that destroys total expected value if part of the downside is borne by uninsured creditors, taxpayers or a deposit guarantee fund.

Higher equity requirements can reduce leverage and the amount of downside risk shifted to other claimants, but their effect on socially valuable lending is empirical and depends on the chosen adjustment margin. Existing shares becoming more valuable through recapitalization is different from injecting new funds: issuing equity and retaining earnings change financing, while merely reclassifying the same assets does not create real loss-absorbing resources. The Modigliani–Miller benchmark supplies an instructive frictionless comparison but does not say actual banks face no taxes, guarantees, agency costs, issuance frictions or liquidity needs.

## 4. Solved numerical cases and interpretation

**Case A — a leverage loss.** A bank has 100 assets, 90 debt and 10 equity. A 6-unit asset loss leaves assets 94 and residual equity 4, a new simple equity/assets ratio of $4/94=4.2553\%$. A further 6-unit loss would reduce net assets to $-2$ relative to unchanged debt. A bank can therefore satisfy a minimum ratio just before a major shock yet still become distressed after it.

**Case B — risk weights.** The same bank reports 80 risk-weighted assets and eligible capital of 10. Its risk-weighted ratio is $10/80=12.5\%$, whereas its simple accounting equity/assets ratio is $10/100=10\%$. Moving an exposure into a low-weight category can mechanically raise the risk-weighted ratio even when its true economic risk remains unchanged. This is one reason regulators use complementary constraints and review models.

## 5. Failure cases and policy boundaries

A causal evaluation can use staggered supervisory changes, bank-level threshold discontinuities, or differing pre-rule exposures to the same requirement, while studying how banks and borrowers sort around eligibility criteria. Loan-level data with borrower-time fixed effects can help separate bank credit supply from borrower demand. Exposure weights, hidden leverage, derivatives and off-balance-sheet commitments should be disclosed alongside the reported ratio.

A stress test must track credit losses, provision recognition, market valuation and regulatory capital deductions under a common scenario. Historical defaults can underestimate systemic tail losses when banks hold correlated assets or when major crises are infrequent. Report uncertainty and whether the supervisory metric responds endogenously to asset-price shocks; simple calibration against the previous calm decade is not sufficient validation.

## 6. Evidence, identification and validation design

**Exercise 1.** A bank has 250 assets, 220 debt and 30 equity. After 18 of asset losses, find equity and the simple equity/assets ratio. **Solution:** equity is 12, assets 232 and ratio $12/232\approx5.1724\%$.

**Exercise 2.** Eligible capital is 12 and RWA is 150. Compute the risk-weighted ratio. **Solution:** $12/150=8\%$.

**Exercise 3.** Why is reducing RWA through a model change not identical to raising new equity? **Solution:** the numerator and economic cushion may be unchanged; risk-weight changes affect the reported denominator and may not lower actual loss exposure.

## 7. Assessment problems and worked solutions

An increase in capital requirements need not produce a mechanical one-for-one reduction in loans: raising equity, retaining profits and adjusting distributions are alternatives. Nor does an unchanging risk-weighted ratio prove genuine risk remains constant, because weights can miss correlations and tail events. Regulated banks may transfer exposures to lightly regulated intermediaries; counting only bank assets can conceal the systemwide effect.

Capital regulation does not fix a funding run occurring entirely within an hour if no adequate liquidity is available. Conversely, a bank with high cash reserves can still be insolvent if the market value of its loan assets is too low. Comparing a capital-rule change to a systemwide welfare measure therefore requires both short-run payment stability and longer-run credit and innovation effects, not merely the compliance ratio at reporting dates.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Basel Committee, Basel Framework](https://www.bis.org/committees/bcbs/basel-framework). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** The Basel Framework is the evolving source of international supervisory standards. The article intentionally uses generic ratios and avoids asserting that its numbers are the currently applicable legal requirements in a particular jurisdiction.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [liquidity coverage ratio](liquidity-coverage-ratio.md); [systemic risk](systemic-risk.md); [credit crunch](credit-crunch.md); [bank run](bank-run.md); [financial accelerator](financial-accelerator.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
