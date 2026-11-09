---
slug: deposit-insurance
title: "Deposit insurance: preventing runs and pricing moral hazard"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Deposit insurance: preventing runs and pricing moral hazard

## 1. Definition, origins and domain

**Credible guarantees, depositor incentives and incentive-compatible financing** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Diamond–Dybvig show why credible deposit insurance can remove a coordination-driven run in their environment. The mechanism is not that every bank becomes economically solvent: the promise changes depositor payoffs and must be supported by credible financing, oversight or resolution capacity. Coverage eligibility, account aggregation, co-insurance, the guarantor's fiscal strength and payout delay are institution-specific. None should be assumed from a stylized theorem.

## 2. Payoffs and a public guarantee

Let a depositor hold a claim of $d=100$. Suppose a run-state bank pays only a fraction $\rho=0.6$ absent a guarantee. With credible insurance fraction $g=0.9$, the insured promised payout in that state is

$$
P_{\mathrm{insured}}=g d+(1-g)\rho d
=90+6=96.
$$

The illustration assumes insurance covers a fraction of the claim *before* calculating recovery on the remaining fraction; actual legal schemes can work differently. A bank paying late depositors 100 regardless of whether others run makes waiting more attractive, provided a deposit holder does not gain significant liquidity service by immediate withdrawal. A government promise lacking operational payout mechanisms or taxes may have little equilibrium effect.

Insurance shifts risk to the guarantor. If a fraction $p$ of banks fail, insured loss given default is $L$ per account, administration costs are $c$, and deposits are pooled without correlation, an actuarially fair per-account premium is approximately

$$
\pi^{\mathrm{fair}}=pL+c.
$$

Take $p=0.02$, $L=50$, $c=0.20$: the premium is $1.20$. The formula is a one-period expected-claims identity, **not** an equilibrium premium for correlated systemic failures. It omits risk aversion, liquidity facilities, timing, moral hazard, and tax distortion. If all depositors run because insured funds cannot be delivered on time, actuarial sufficiency alone does not stop a payments disruption.

## 3. Why insurance changes bank incentives

Consider a bank manager choosing between prudent and risky portfolios. With a limited-liability equity claim, the private payoff is $\max(A-D,0)$, where $A$ is end-of-period bank assets and $D$ is promised debt. Let $D=100$. Prudent assets equal 110 with certainty and equity earns 10. The risky assets equal 140 with probability one-half and 60 otherwise, giving expected equity $0.5(40)+0.5(0)=20$ even though their *expected total assets* are 100 rather than 110. If insured deposits are priced equally, equity owners prefer the socially lower-expected-value risky project. This is a constructed asset-substitution example, not a claim about all regulated banks.

Risk-based premiums, capital at risk, shareholder dilution, monitoring and early resolution can reduce the distortion. Yet pricing systemic loss when correlations surge is difficult. A high deposit insurance limit may protect payment services but also limit market discipline; a very low limit can increase panic among otherwise sound institutions. These are trade-offs rather than a mechanical prescription for one country's deposit cap.


## 4. Solved examples

**Example A — insurer exposure.** For 1,000 independent accounts with default probability 0.02, payout 50 upon default and administration cost 0.20 per account, expected gross cost is $1,000(0.02\cdot50+0.20)=1,200$. Independent losses make a law of large numbers plausible, but system-wide bank failures invalidate the independence assumption.

**Example B — risk taking.** With insured debt of 100, the expected bank equity payout in the risky example is 20 while prudent equity gives 10. The risky project's expected value 100 is less than prudent value 110. The private-versus-total wedge comes from limited liability and mispriced downside risk, not from uninsured households making an error.


## 5. Where the simple prevention result fails

A rescue guarantee can create fiscal and monetary expectations, encourage deposit concentration, and produce new channels of contagion. When the insurer itself is exposed to sovereign default or large foreign-currency liabilities, a nominal guarantee may have little purchasing-power value. A sudden increase in uninsured wholesale withdrawals can still destabilize a bank even if household deposits are protected. Good resolution policy distinguishes preventing contagious early withdrawals from rescuing shareholders and uninsured creditors; these interventions carry different distributional and incentive effects.

## 6. Empirical identification, interpretation and application

Test whether insurance changes depositor behavior with variations in eligible balances, account types or staggered policy implementation, but account for bank sorting and anticipation. Measure realized claim-processing delays, premiums, losses to taxpayers, post-reform bank leverage and loan composition. The effect on runs cannot be evaluated solely from the absence of recorded bank closures; an implicit public backstop can transfer the economic cost elsewhere. Empirical estimates from one legal regime should not be treated as parameters valid for every system.

**Welfare and distribution.** Insurance creates an allocation of risk across depositors, guarantors and bank owners. The distribution of that risk is a policy choice. A credible funding mechanism and operational speed matter as much as an ex ante statutory number; neither changes the fundamental productivity of the bank’s assets. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** With $p=0.03$, $L=40$ and cost $c=0.1$, compute the fair expected-cost premium. **Solution:** $0.03(40)+0.1=1.3$.

**Exercise 2.** If a 90% covered claim of 100 has a 50% recovery on uncovered loss, what is paid? **Solution:** $90+0.5(10)=95$.

**Exercise 3.** Does insurance eliminate moral hazard automatically? **Solution:** no; it protects depositors while possibly weakening their incentives to monitor. Risk-based levies, capital, supervision and credible resolution can matter even when coordination runs are prevented.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Diamond and Dybvig (1983), Bank Runs, Deposit Insurance, and Liquidity](https://doi.org/10.1086/261155). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Nobel scientific award context (2022)](https://www.nobelprize.org/prizes/economic-sciences/2022/press-release/).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [bank run](bank-run.md); [liquidity transformation](liquidity-transformation.md); [moral hazard](moral-hazard.md); [institutional state capacity](institutional-state-capacity.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r