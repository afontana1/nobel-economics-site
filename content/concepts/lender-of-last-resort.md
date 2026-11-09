---
slug: lender-of-last-resort
title: "Lender of last resort: emergency liquidity and solvency boundaries"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Lender of last resort: emergency liquidity and solvency boundaries

## 1. Definition, origins and domain

**Central-bank emergency liquidity, not automatic recapitalization of insolvent firms** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Emergency central-bank lending addresses short-term funding disruptions when privately traded liquidity dries up. The historical Bagehot prescription is often summarized as lending freely against good collateral at a penalty rate in a panic; that shorthand is context dependent and should not be confused with guaranteeing every insolvent borrower. Modern central banks use collateral frameworks, counterparties, facilities and supervisory information that differ from Victorian London. The analysis below is a teaching model of collateralized liquidity support, not a manual for an actual central bank.

## 2. A bank's funding constraint

Let a bank face withdrawals $W$ today, hold unencumbered immediate cash $H$, and own eligible collateral of market value $V$. A lender of last resort applies haircut $h$, so maximum secured advance is $L_{\max}=(1-h)V$. To satisfy withdrawals without selling long assets, it requires

$$
W\le H+(1-h)V.
$$

For $W=75$, $H=20$, $V=80$ and $h=0.25$, available liquidity is $20+60=80$, sufficient for settlement with 5 left over. With haircut 0.40, maximum credit is 48 and available liquidity falls to 68, a shortfall of 7. Haircut changes can therefore cause procyclical collateral constraints even when the underlying asset has not matured. The collateral cannot already be pledged elsewhere; otherwise this calculation double-counts liquidity.

Suppose the central bank advances $L=55$ for one period at gross rate $1+i=1.08$. Repayment is $55(1.08)=59.4$. The interest cost is 4.4. If the pledged asset pays only 50 when resolved, a lender might lose money depending on priority and other recoveries. Penalty pricing discourages routine subsidy only if a bank has realistic alternatives and can service the higher interest cost. In a systemic panic, charging ever-higher rates can worsen solvency and trigger the very defaults the facility aims to prevent.

## 3. Liquidity versus equity insolvency

Emergency credit creates a new liability and cash asset; it does not, by itself, replenish negative economic equity. If a bank's assets are worth 90 and obligations worth 100 before the loan, borrowing 20 against collateral adds 20 to both sides, leaving net worth minus 10. Calling the institution liquid after the advance would not imply that shareholders' residual claim is positive. If a bank is solvent but temporarily cannot convert sound long assets into cash, a secured advance can avert wasteful liquidation. When asset values are uncertain, central banks face valuation and adverse-selection problems, so solvency screening is a necessary companion to facility design.

A central bank can provide liquidity but may lack legal authority to impose losses on owners and creditors or recapitalize insolvent institutions. Those functions require a resolution authority and, potentially, fiscal support. The line between short-term and long-term insolvency is especially difficult to draw when asset prices are themselves depressed by forced liquidation.

## 4. Solved examples

**Example A — haircut stress.** With unencumbered collateral $V=100$ and cash 15, a 20% haircut permits $15+0.8(100)=95$ of withdrawal coverage. A 40% haircut permits 75; a request for 90 then has a 15 liquidity shortfall.

**Example B — collateral cost.** A bank borrows 40 at a gross repayment factor 1.1 and uses it to avoid selling assets today. It owes 44 next period. The minimum value of preserved assets required for the operation to increase private net worth depends on their other cash flows and alternative sale price, not merely 44 in isolation.


## 5. Why the classical prescription is incomplete

A central-bank backstop can create moral hazard if managers expect favorable terms despite bad lending choices. Broad eligible collateral limits fire sales but increases valuation and public risk. Haircut policy must account for market prices that can be endogenous in a panic; marking everything to distressed quotes may worsen runs. Currency mismatches limit the capacity of a domestic central bank to supply foreign cash unless it has reserves or swap arrangements. Emergency support also competes with the public interest in reducing unstable maturity transformation. Excessively generous assistance to all banks may sustain inefficient institutions and delay resolution.

## 6. Empirical identification, interpretation and application

A policy study should measure facility eligibility, actual drawings, collateral composition, funding spreads, loan repayment, subsequent bank defaults and real-economy lending, with careful attention to self-selection. Banks that use the facility may be those most distressed, so higher later failure rates among users do not imply the facility caused failure. Sudden facility eligibility changes or collateral expansions offer possible identification designs, but parallel trends and spillovers need testing. Public losses and hidden subsidies must be evaluated alongside prevented fire sales and payment disruption.

**Welfare and distribution.** The welfare benefit of avoiding a disorderly sale must be weighed against the possible subsidy and future incentive distortion from emergency lending. The facility and the insolvency-resolution mechanism should be analyzed jointly, but their legal mandates and beneficiaries should remain distinct. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** With cash 25, collateral 60 and haircut 25%, compute maximum immediate funding. **Solution:** $25+0.75(60)=70$.

**Exercise 2.** Borrow 50 at 6% for one period; repayment? **Solution:** $50(1.06)=53$.

**Exercise 3.** Why can a solvent bank fail without last-resort liquidity? **Solution:** cash withdrawals can arrive before long assets mature, while forced sales would destroy value; solvency and cash timing are distinct tests.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Bagehot (1873), Lombard Street: A Description of the Money Market](https://www.gutenberg.org/ebooks/4359). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Diamond and Dybvig (1983), liquidity vulnerability](https://doi.org/10.1086/261155).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [bank run](bank-run.md); [liquidity transformation](liquidity-transformation.md); [deposit insurance](deposit-insurance.md); [institutional state capacity](institutional-state-capacity.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r