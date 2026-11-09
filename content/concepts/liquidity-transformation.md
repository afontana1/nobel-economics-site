---
slug: liquidity-transformation
title: "Liquidity transformation: maturity, risk sharing and funding fragility"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2022]
---

# Liquidity transformation: maturity, risk sharing and funding fragility

## 1. Definition, origins and domain

**Pooling and mismatch, not an assertion of universally optimal cash buffers** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Liquidity transformation allows households to hold claims redeemable earlier than the underlying projects mature. Its benefit comes from pooling idiosyncratic liquidity needs; its fragility comes from mismatched maturities and liquidation values. Diamond–Dybvig provide the classic risk-sharing logic. The term must be distinguished from **credit transformation** (bearing borrower default risk), **denomination transformation**, and interbank payment services. A bank may perform all simultaneously, but each has a different policy instrument.

## 2. The basic pooling technology

Assume 100 depositors each contribute one unit. A known fraction $\lambda=0.20$ genuinely needs consumption at date one. An early-consumption resource kept as cash pays one unit; investment held until date two pays $R=1.5$ and yields only $q=0.7$ if liquidated early. A planner able to observe liquidity types could invest 80 for late consumers and reserve 20 for early consumers. The feasible consumption pair then is

$$
\lambda c_1 = 20,\quad (1-\lambda)c_2 = R\cdot80,
\quad c_1=1,\quad c_2=1.5.
$$

The feasibility frontier with no early liquidation is $\lambda c_1+(1-\lambda)c_2/R=1$. With logarithmic expected utility $\lambda\log c_1+(1-\lambda)\log c_2$ and no additional type differences, the first-order conditions yield $1/c_1=R/c_2$, or $c_2=Rc_1$ and therefore $c_1=1$, $c_2=R$. The allocation is efficient in this simplified setting, but does **not** imply that all risk-sharing equilibria replicate these numbers. With other curvature, types, and privately observed needs, optimal early insurance may move funds toward early consumers.

If instead $\lambda$ suddenly rises from 0.20 to 0.30, paying all early claimants one requires 30 cash units. The bank can meet the extra ten by selling $10/0.7\approx14.286$ long units, leaving 65.714 late units. Late resources become about $98.571$ instead of $120$, spread over 70 late depositors: $c_2\approx1.408$. This calculation holds the repayment contract and technology fixed; an optimal contract could react differently, and unexpected demand can be endogenous to fears.

## 3. Reserve holding is an economic choice

Excess reserves protect against a withdrawal shock but give up the incremental late return $R-1=0.5$. In an elementary expected-cost version, choose liquid reserves $H$ to balance carrying cost $kH$ against an expected shortage loss $a\mathbb E[(W-H)_+]$, where $W$ is cash withdrawals, $k$ is per-unit opportunity cost and $a$ is shortage loss per uncovered unit. For continuous withdrawal distribution $F$, the first-order condition at an interior optimum is

$$
k=a\Pr(W>H),\qquad F(H)=1-k/a.
$$

For $W$ uniform on $[10,30]$, $k=0.2$, $a=1$, we get $H=26$. This **newsvendor-style reserve model** is an original teaching extension, not a result asserted as the literal Diamond–Dybvig contract solution. It clarifies why optimal liquidity depends on the tail of withdrawals rather than their average alone.


## 4. Solved examples

**Example A — a cash-buffer trade-off.** With $W$ uniform from 10 to 30 and reserve $H=26$, the shortage probability is $\Pr(W>26)=4/20=0.2$, equal to $k/a$. Using only the mean withdrawal 20 would expose the bank to a shortage in half of withdrawal realizations.

**Example B — the maturity mismatch.** A bank with 25 reserves and 75 long assets owes 100 on demand. The maximum immediate cash at a 60% fire-sale price is $25+0.6(75)=70$. At maturity, if long assets yield 1.5, gross assets would be $25+1.5(75)=137.5$ before any liability-service costs. Different dates matter: the bank can have high eventual output and insufficient immediate settlement cash.


## 5. Boundaries and alternative mechanisms

Long assets are not automatically sound assets. Fire-sale losses may reflect genuine information about expected borrower defaults, and depositors may withdraw in response to insolvency. Uninsured wholesale funding may mature in hours, while insured household deposits may be stickier. A bank's position can look liquid on an unconsolidated basis while derivatives, encumbered collateral or committed credit lines consume usable assets. Liquidity coverage rules can mitigate some risks but also shift risky transformation to less supervised intermediaries. In general equilibrium, all banks cannot sell the same supposedly liquid assets at unchanged prices during stress.

## 6. Empirical identification, interpretation and application

Empirical assessment requires contractual maturity, market liquidity, pledged collateral, cash-flow projections, deposit concentration and stress withdrawal rates. Backtests should compare predicted against realized flows and mark fire-sale prices realistically. A lower mismatch ratio is not proof of better welfare if it also reduces funding to productive long projects. Welfare accounting must include consumers' access to payment liquidity, borrower investment and public support costs. The planner optimum is conditional on known types and technology; it is not a universal reserve ratio.

**Welfare and distribution.** Distinguish a bank with assets genuinely earning a maturity premium from one taking unpriced credit or currency risk. A reserve policy changes both the probability of meeting payments and the expected resources available for late consumers; evaluating only either margin gives an incomplete welfare comparison. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** Set $\lambda=0.25$, $R=1.4$, total endowment 100, and hold 25 liquid. **Solution:** $c_1=25/25=1$, $c_2=75(1.4)/75=1.4$.

**Exercise 2.** In the reserve-cost example set $k/a=0.5$. **Solution:** $F(H)=0.5$ and $H=20$, the median of the uniform withdrawal distribution.

**Exercise 3.** Why is shifting all reserves into long bonds not an efficiency theorem? **Solution:** higher date-two payouts come at the cost of failing to serve true early consumers, possibly forcing costly liquidation or default. A time-preference comparison alone omits the liquidity constraint.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Diamond and Dybvig (1983), Bank Runs, Deposit Insurance, and Liquidity](https://doi.org/10.1086/261155). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Diamond and Dybvig (1983), institutional access copy](https://knowledge.uchicago.edu/records/3sa4m-hvw53).
- **Nobel research connection:** [Prize-year 2022 teaching manuscript](../chapters/2022.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [bank run](bank-run.md); [deposit insurance](deposit-insurance.md); [credit crunch](credit-crunch.md); [delegated monitoring](delegated-monitoring.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r