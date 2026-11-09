---
slug: deposit-insurance-pricing
title: "Deposit insurance pricing: actuarial losses, moral hazard and risk-based fees"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Deposit insurance pricing: actuarial losses, moral hazard and risk-based fees

## 1. An insurance premium is a price for contingent loss

Deposit insurance pricing determines what insured financial institutions contribute to a fund that protects eligible depositors if a bank fails. A premium must cover expected losses over an appropriate horizon and, depending on institutional design, administrative expenses, funding targets, adverse selection and systemic risk. Its economic purpose differs from the depositor's claim: the depositor may be insulated from loss, while the insurer still bears risk that must ultimately be allocated across banks, investors or taxpayers.

A flat charge proportional to deposits can help fund an insurance system but may subsidize risky strategies when banks' expected loss contributions vary widely. A risk-sensitive charge can strengthen incentives, yet imperfect measurement and changing risk can induce regulatory arbitrage. The FDIC's U.S. assessment framework incorporates bank characteristics and specified assessment bases; its exact formula changes over time and differs by institution category. The simplified formulas below explain incentives, not a legal fee schedule.

## 2. Expected loss, limited liability and premium calculation

Let $F$ be eligible insured exposure, $p$ the probability that the insurer must pay due to failure in the relevant period, and $\ell$ the conditional fraction of insured exposure not recovered from the receivership. Under a simple binary event model,

$$
\operatorname{ExpectedInsurerLoss}=p\ell F.
$$

If an insurer wants a premium $\tau$ that covers expected claim costs plus expense allowance $c$, a break-even calculation is $\tau=p\ell F+c$. But this is an *expected-value* premium, not necessarily one that keeps a fund solvent in a correlated crisis. Risk loading, liquidity needs, fund capitalization and public backstops can all matter. The model must also distinguish failure probability from the probability that insured deposits actually suffer a loss after asset recovery and statutory subrogation.

The incentive problem becomes clear when a bank can take risk that raises $p$ while its insured deposit rate remains relatively insensitive to risk. Shareholders may enjoy upside returns while the insurance fund bears an enlarged downside. If fees depend on observable risk categories that banks can manipulate, the price signal becomes weaker. More effective design may combine premiums with capital and supervision rather than requiring a single noisy premium to discipline every behavior.

## 3. Risk pooling, tail loss and operational design

Suppose a fund insures many banks whose losses are independent. Diversification lowers the variance of aggregate payout relative to the sum of individual variances. With common exposures, however, failure events can become highly correlated and the fund's worst-case funding needs can remain large even when average expected losses are modest. Risk-based pricing that depends solely on each individual bank's failure probability can therefore overlook the incremental cost of *joint* distress.

A credible scheme also needs rules on who pays into the fund, whose claims are covered, the size and timing of transfers, and recovery rights against a failed estate. Premium receipts collected in tranquil periods are not a substitute for emergency liquidity planning. Nor does a relatively high fee necessarily reveal that a bank has poor management: the schedule may reflect portfolio structure, model choices and supervisory ratings that are imperfect proxies for true ex ante risk.

## 4. Solved numerical cases and interpretation

**Case A — pure expected loss.** The insured exposure is 100, failure probability 2%, and conditional loss given default for the insurer is 40%. Expected payout loss is $0.02(0.40)(100)=0.8$ units per period. Adding a 0.2-unit expense allowance gives a stylized expected-value premium of 1.0. This is not a recommendation for an actual annual fee rate; the probability horizon, claims and administration assumptions are invented.

**Case B — flat pricing transfers.** Two banks each insure 100. One has $p=0.005$, the other $p=0.04$, and both have conditional loss fraction 0.40. Their expected losses are $0.20$ and $1.60$ respectively. A common premium of 0.90 per bank covers their combined average $1.80$ but transfers $0.70$ per period from the safer bank to the riskier one, ignoring expenses and systemic tail risk.

## 5. Failure cases and policy boundaries

Empirical evaluation requires pre-policy bank risk measures, deposit flows, failure probabilities, recovery ratios, fee schedules and portfolio adjustments. Fee changes may occur because bank risk was already rising, so higher observed fees can be associated with more failures even if fees discourage additional risk. A credible design seeks exogenous assessment-rule variation, classification thresholds or other sources of variation not entirely determined by unobserved expected loss.

Report the assessment base and frequency, failure horizon, recognized assets, insured versus uninsured deposits and the legal timing of recoveries. An insurer with low historical mean losses can still face a liquidity shortfall if crisis defaults are highly correlated. Backtesting premiums against a single short tranquil sample is insufficient; stress scenarios and the broader regime for capital, disclosure and resolution matter.

## 6. Evidence, identification and validation design

**Exercise 1.** Insured exposure is 200, failure probability 1%, conditional loss fraction 25%. Compute expected loss. **Solution:** $200(0.01)(0.25)=0.5$.

**Exercise 2.** If administrative allowance is 0.1, what simple break-even charge follows? **Solution:** $0.5+0.1=0.6$ in the same units and horizon.

**Exercise 3.** Why can a premium that exactly equals the expected payout still be inadequate during a widespread crisis? **Solution:** simultaneous failures concentrate liquidity needs; expected-value pricing alone does not establish adequate capital or contingent emergency borrowing for a correlated tail event.

## 7. Assessment problems and worked solutions

Risk-based assessment fees do not eliminate moral hazard when supervisors cannot observe true loan risk or when banks change portfolios immediately after assessments. Accurate actuarial pricing may also conflict with the goal of a stable deposit base if high-risk banks facing steep premiums contract credit quickly, become distressed sooner, or seek less supervised funding. Those effects require a dynamic model, not an automatic policy conclusion.

One also should not confuse the insured depositor's zero contractual exposure within a valid coverage limit with zero cost to society. In failure states, the public insurer must fund payments and obtain whatever recoveries the legal estate provides. The distribution of deposit insurance benefits varies with household deposit sizes and institutional access, while premiums are often transmitted to borrowers or depositors through market pricing.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [FDIC, Assessment Methodology and Rates](https://www.fdic.gov/resources/deposit-insurance/deposit-insurance-fund/dif-assessments.html). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** The FDIC source documents the U.S. assessment architecture and use of institution-level risk indicators. The formula $p\ell F$ is a standard teaching actuarial approximation and not the statutory FDIC premium formula.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [deposit insurance](deposit-insurance.md); [credit rationing](credit-rationing.md); [bank run](bank-run.md); [capital adequacy requirements](capital-adequacy-requirements.md); [asymmetric information](asymmetric-information.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
