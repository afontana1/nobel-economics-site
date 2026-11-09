---
slug: liquidity-coverage-ratio
title: "Liquidity coverage ratio: stress funding, liquid assets and timing"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Liquidity coverage ratio: stress funding, liquid assets and timing

## 1. Purpose and the difference from solvency

The liquidity coverage ratio (LCR) is designed to promote a bank's short-term resilience to a standardized funding-stress scenario. At a conceptual level it compares eligible high-quality liquid assets with projected net cash outflows over a 30-day horizon. The Basel Committee's framework specifies eligible asset classes, valuation haircuts, cash flow assumptions, inflow caps and reporting rules. This article builds intuition for the metric; **actual compliance demands applying the current jurisdiction-specific rule**, not a simplified household-style cash budget.

Liquidity risk differs from credit risk and solvency. A solvent intermediary with valuable long-term loans may fail to meet today's withdrawals; conversely a bank could have ample cash but be unable to repay its full long-run liabilities. A liquidity buffer can mitigate a run, but hoarding buffers may reduce credit or shift funding risk elsewhere. The useful question is whether liquid resources remain available **when they are needed** under a plausible stress, rather than whether a balance sheet reports a large cash account on a normal date.

## 2. A tractable 30-day stress-flow calculation

Let $H$ denote eligible high-quality liquid assets after the rule's relevant haircuts, $O$ expected modeled cash outflows and $I$ expected cash inflows over 30 days. In a simplified case applying the common cap that recognized inflows are at most 75% of outflows, the net cash outflow denominator is

$$
N=O-\min\{I,0.75O\},\qquad LCR=\frac{H}{N}.
$$

The cap prevents a bank from assuming that projected loan receipts and other inflows fully offset withdrawals. It also means that a high nominal inflow forecast may not lower the denominator beyond the cap. This formula captures the broad logic of a part of the Basel measure; detailed treatment of operational deposits, secured funding, derivatives, currencies and HQLA composition is more complicated.

Suppose two banks have identical stock of assets but different funding structures. Bank A relies on sticky insured retail deposits, whereas bank B uses runnable short-term wholesale funding. Model outflow assumptions are then different even with identical earnings. Conversely a bank can pass the aggregate ratio while facing a currency-specific or intraday payment gap. Timing and denomination matter; dollars due tomorrow cannot automatically be met with assets saleable only in another currency or settlement window.

## 3. Interactions with central-bank liquidity and self-insurance

The LCR is not an estimate of the unconditional probability of bank failure. It is a standard scenario constraint; actual stress can be worse, faster or of a different type. Central-bank standing facilities, collateral eligibility and deposit guarantees can modify run dynamics but cannot make weak assets valuable through mere accounting. A buffer also has option value: assets not yet committed to payments can be mobilized when funding disappears.

An important behavioral issue is whether supervisors and banks treat the buffer as *usable* during stress. If managers fear that falling below a target will generate penalties or stigma, they may hoard liquid securities and cut credit rather than draw down the cushion at precisely the moment it is intended to be useful. A dynamic welfare analysis therefore compares buffer usage, credit provision, fire sales and recovery probabilities over a crisis, not simply the ratio at the end of a quarter.

## 4. Solved numerical cases and interpretation

**Case A — the 30-day denominator.** A bank has eligible HQLA of 24, modeled outflows 40 and inflows 18. Recognized inflows are $\min(18,0.75(40))=18$. Thus net cash outflows are $40-18=22$ and LCR is $24/22\approx109.09\%$. Passing a stylized 100% benchmark under these assumptions does not ensure the bank can meet every intraday withdrawal.

**Case B — capped inflows.** Keep $H=24$ and $O=40$ but raise estimated inflows to 38. Recognized inflows are capped at 30 and the denominator is 10, giving $LCR=240\%$. The apparent improvement arises partly from the assumed availability of future cash receipts. If those receipts themselves depend on stressed counterparties, an analyst should not treat the forecast as certain.

## 5. Failure cases and policy boundaries

Test LCR reliability using high-frequency deposit and repo withdrawals, settlement data and sale prices of eligible securities during disturbances. Distinguish unusually high deposit inflows from institution-specific reputation changes. Compare institutions with similar assets but differing deposit concentration and maturity structures, allowing for regional borrower demand and supervisory selection.

Evaluate multiple horizons—intraday, seven-day, 30-day and longer-term stable funding. Stress losses may be nonlinear when everyone tries to liquidate the same government bonds simultaneously. Documentation should provide HQLA eligibility, assumed haircuts, maturity ladders, currencies, guaranteed versus unguaranteed liabilities, and the contingency arrangements for central-bank operations. These details determine whether a reassuring numerical ratio reflects genuinely available resources.

## 6. Evidence, identification and validation design

**Exercise 1.** With $H=30$, $O=50$, and $I=10$, compute the simplified LCR. **Solution:** net outflow is 40 and ratio is $30/40=75\%$.

**Exercise 2.** Keep HQLA 30 and outflows 50 but set inflows 60. Apply the 75% cap. **Solution:** recognized inflows 37.5, net outflows 12.5, LCR $30/12.5=240\%$.

**Exercise 3.** Explain why a bank with a 120% modeled LCR might nevertheless fail. **Solution:** the scenario may miss an early concentrated payment, a collateral valuation collapse, or underlying insolvency; the LCR is a contingent liquidity buffer metric, not a solvency theorem.

## 7. Assessment problems and worked solutions

A high LCR does not compensate for negative equity, stale asset valuations, concentrated depositors or unrecognized collateral encumbrance. A bank can meet a 30-day stock measure while failing a two-hour payment shock. Also, applying the same run-off assumption to all creditors ignores incentives and legal coverage differences; important investors may move money before retail depositors can react.

A mandatory buffer may cause nonbank financial firms to take more runnable risk, if funding migration follows regulation. A complete policy assessment tracks those substitutions and the effect of the rule on the liquidity *of the market itself*, not merely each bank's own inventory. Asset-quality criteria can change as market conditions shift, so stress tests should explore losses that coincide with an inability to sell otherwise high-grade instruments.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Basel Committee, Basel Framework: Liquidity Coverage Ratio](https://www.bis.org/committees/bcbs/basel-framework). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** The Basel Committee framework is the authoritative source for the regulatory definition and revisions. Synthetic numerical calculations in this article are simplified illustrations, not official LCR reporting templates or statements about any actual bank.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [liquidity transformation](liquidity-transformation.md); [bank run](bank-run.md); [capital adequacy requirements](capital-adequacy-requirements.md); [lender of last resort](lender-of-last-resort.md); [deposit insurance](deposit-insurance.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
