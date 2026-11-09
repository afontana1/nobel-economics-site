---
slug: foreign-currency-balance-sheet-effect
title: "Foreign-currency balance sheets: depreciation, net worth and financial distress"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [1999]
---

# Foreign-currency balance sheets: depreciation, net worth and financial distress

## 1. Definition, origins and domain

**Currency denomination and hedging, not a universal depreciation-output effect** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Currency depreciation has two different channels. It can raise export competitiveness, but it also raises the domestic-currency value of **unhedged foreign-currency obligations**. The second is a balance-sheet effect and depends on currency denomination and hedges, not only whether a country runs a trade deficit. The IMF's 2004 balance-sheet analysis documents vulnerabilities in emerging markets; the simple arithmetic here is illustrative. Linking the result to Mundell-style exchange-rate policy does not imply that depreciation always reduces output.

## 2. Currency mismatch and a mechanical revaluation

Let $E$ denote local-currency units per dollar, $D^*$ outstanding dollar debt, $A^*$ dollar assets, and $A^L$, $D^L$ local-currency assets and debts. Ignoring accounting differences, net worth is

$$
N(E)=A^L-D^L+E(A^*-D^*).
$$

The derivative is $\partial N/\partial E=A^*-D^*$. A firm short dollars, with $D^*>A^*$, loses net worth when $E$ rises. For example, a bank with local assets 800, local debt 500, dollar assets 20 and dollar debts 100 has $N(4)=800-500+4(20-100)=-20$. At the prior rate $E=3$, its net worth was $300-240=60$. The depreciation of the domestic currency from three to four local units per dollar erased 80 of book net worth. Units and conversion dates are essential: comparing debts in dollars with domestic revenues in local currency without conversion is meaningless.

If a firm has forward contracts or natural dollar export revenues, the effective currency gap may be smaller. Define its **net open foreign-currency position** $G=A^*-D^*+H^*$, where $H^*$ is the dollar-equivalent signed derivative hedge. Then to a first approximation $\Delta N\approx G\Delta E$, holding all other values fixed. Hedges are subject to counterparty risk, basis risk, collateral calls and maturity mismatches; an accounting hedge does not necessarily secure cash when it is due.

## 3. From book losses to financing

Debt service can become binding before a firm is technically insolvent. Suppose annual interest on dollar debt is $i^*D^*$ dollars and domestic revenue net of operating costs is $X^L$. The domestic-currency interest-coverage ratio is

$$
\mathrm{ICR}=\frac{X^L}{E i^* D^*}.
$$

With $X^L=80$, $D^*=100$, $i^*=0.10$, and $E=4$, coverage is $80/40=2$. If the currency falls to $E=6$, coverage becomes $80/60\approx1.333$. This calculation holds revenues fixed, and therefore omits any offsetting response of export earnings or imported inputs. The relevant balance sheet is both **stock** (net worth) and **flow** (future debt service).

For banks, devaluation can hurt directly through their own currency mismatch and indirectly when domestic borrowers default on dollar loans. Lenders may also demand more collateral as net worth falls, amplifying credit contraction. A net short dollar position is not necessarily unhedged if revenues move with the exchange rate, but such correlations can disappear during a crisis.

## 4. Solved examples

**Example A — foreign-currency gap.** With dollar assets 35, debt 80 and a long-dollar hedge of 15, $G=35-80+15=-30$. A rise in $E$ by 2 lowers local-currency net worth mechanically by $30(2)=60$.

**Example B — hedge threshold.** The bank above has a net dollar gap of $-80$. A forward hedge with exposure $+80$ would set first-order currency exposure to zero at the specified maturity, assuming the contract performs. It does not remove credit risk on local loans or eliminate foreign-currency cash-flow timing problems.


## 5. Counterexamples and empirical caveats

An exporter with dollar invoices and local wages may improve its balance sheet during depreciation even with some dollar debt. Currency baskets, indexed loans, derivative collateral, maturity dates and the difference between gross and net positions matter. A currency mismatch measured at the national level can conceal private-sector concentrations. Sovereign and private debts may respond differently to exchange rates and monetary policy. Causal research must separate exchange-rate shocks from simultaneous declines in foreign demand, commodity prices and lender confidence.

## 6. Empirical identification, interpretation and application

Empirical work should gather position-level currency denomination, hedges, earnings currency, debt maturities, loan defaults and exchange-rate changes. Natural experiments using pre-existing foreign-currency liability exposure are suggestive, but firms choosing dollar debt may differ in sophistication and export orientation. Test whether observed investment sensitivity survives controls for the revenue channel and trade exposure. This model provides mechanical valuation predictions; it does not estimate how many firms would fail in a specific crisis.

**Welfare and distribution.** Currency risk depends on the net position, cash-flow denomination and contract timing, not a single reported debt ratio. Hedging may move the risk to another institution, so system-wide exposure must consolidate derivatives and contingent claims rather than stopping at gross banking assets. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** Assets $A^*=20$, debts $D^*=70$ and $\Delta E=1.5$ with no hedges. **Solution:** $\Delta N=(20-70)(1.5)=-75$ local units.

**Exercise 2.** If $X^L=90$, $i^*=0.08$, $D^*=100$, $E=5$, find interest coverage. **Solution:** $90/[5(0.08)(100)]=2.25$.

**Exercise 3.** Does dollar debt always make exporters worse off under depreciation? **Solution:** no; dollar revenues and derivative hedges may offset debt revaluation, so the net cash and balance-sheet position must be measured.

## 8. Research provenance and conceptual links

- **Main source and scope:** [IMF (2004), Debt-Related Vulnerabilities and Financial Crises: The Balance Sheet Approach](https://www.imf.org/external/np/pdr/bal/2004/eng/070104.pdf). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Kiyotaki and Moore (1997), collateral dynamics](https://doi.org/10.1086/262072).
- **Nobel research connection:** [Prize-year 1999 teaching manuscript](../chapters/1999.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [credit crunch](credit-crunch.md); [financial accelerator](financial-accelerator.md); [monetary policy transmission](monetary-policy-transmission.md); [liquidity transformation](liquidity-transformation.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r