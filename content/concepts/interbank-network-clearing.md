---
slug: interbank-network-clearing
title: "Interbank network clearing: fixed points, recovery rates and default cascades"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Interbank network clearing: fixed points, recovery rates and default cascades

## 1. What a network-clearing equation actually solves

Interbank clearing asks which promised payments are feasible when banks owe each other money and may default simultaneously. It is an **ex post settlement model conditional on external asset values, obligations and priority rules**. It does not directly forecast macroeconomic shocks or prescribe who should receive public assistance. Eisenberg and Noe (2001) formalized consistent clearing payments under limited liability and proportional repayment, establishing existence and, with suitable regularity, uniqueness. Modern extensions add bankruptcy costs, multiple seniority classes, derivatives, price impact and bankruptcy-triggered liquidations.

The first conceptual discipline is accounting: every internal claim belongs to one bank's assets and another's liabilities, so it cannot create net external resources for the consolidated banking system. Clearing determines which creditors bear the shortage, and whether a shortage at one node reduces resources available at another. A hypothetical network can be perfectly well specified while still failing to represent actual legal priority or collateral arrangements.

## 2. Derivation from obligations to a payment fixed point

For each bank $i$, let $L_{ij}$ denote the nominal liability owed to creditor $j$ and $\bar p_i=\sum_jL_{ij}$ total nominal liabilities, including claims to outside creditors. Define relative liability shares $\Pi_{ij}=L_{ij}/\bar p_i$ for $\bar p_i>0$. External recoverable assets are $e_i\geq0$. If all claims rank equally and defaulting debtors pay pro rata, the amount bank $i$ can pay is the smaller of the amount owed and the assets it receives:

$$
p_i=\min\left\{\bar p_i,\ e_i+\sum_j\Pi_{ji}p_j\right\},\qquad i=1,\ldots,n.
$$

The vector equation is $p=\bar p\wedge(e+\Pi^{\mathsf T}p)$. Because payment of A affects receipts of B and B may in turn pay A, calculating institutions one after another without revisiting the payments generally fails. Under the standard nonnegative assumptions the payment map is monotone on a compact order interval. Existence follows from fixed-point arguments; identifying the unique economic outcome requires further regularity and care with isolated closed liability cycles.

A standard computational approach initializes payments at $\bar p$, repeatedly applies the map, and checks both payment residuals and which names are in default. Iteration from the top yields the greatest clearing vector under the canonical model. Practical algorithms must specify tolerance, units, seniority, and treatment of bank liabilities to entities outside the sample.

## 3. Recoveries, external creditors and the consolidated system

A bank's payment fraction is $r_i=p_i/\bar p_i$ when $\bar p_i>0$; creditor $j$ receives $r_iL_{ij}$. A fractional recovery is **not** a separate loss of physical output at every point the payment traverses. Counting every unpaid interbank bill as a newly destroyed real asset produces fictitious aggregate damage. By contrast, default can destroy external economic value if payment interruption disrupts investment, creates bankruptcy costs, or triggers liquidation discounts—none of which is contained in the frictionless Eisenberg–Noe equation unless added.

With heterogeneous seniorities, secured collateral, central-counterparty netting and deposits with preferential ranking, pro-rata nominal debt is often an inappropriate legal assumption. The equations require modifications rather than merely inserting a new recovery number. Network models are therefore most useful as transparent scenario engines accompanied by liability-source documentation and sensitivity analyses.

## 4. Solved numerical cases and interpretation

**Case A — simultaneous default with a feedback cycle.** Bank A owes B 8 and outside creditors 4 (total 12). Bank B owes A 2 and outside creditors 4 (total 6). External assets are $e_A=3$ and $e_B=1$. If both default, then

$$
p_A=3+\frac{2}{6}p_B,\qquad p_B=1+\frac{8}{12}p_A.
$$

Substitution gives $p_A=30/7\approx4.285714$ and $p_B=27/7\approx3.857143$, both below nominal liabilities. A's outside creditors receive $(4/12)(30/7)=10/7$ and B's receive $(4/6)(27/7)=18/7$, summing to exactly 4—the total external assets. Interbank receipts offset internally; none of the 4 units is conjured up by reciprocal claims.

**Case B — one-unit external shock.** Lower A's external assets from 3 to 2 and keep other terms fixed. The clearing equations now give $p_A=3$ and $p_B=3$. Outside creditors recover $1+2=3$. An original external-asset loss of 1 redistributes payment losses across both banks, but does not multiply the available external resources into a loss greater than 1 unless bankruptcy or liquidation frictions are added.

## 5. Failure cases and policy boundaries

Reconstruct a time-stamped matrix of gross nominal liabilities and contractual netting sets, then document the uncertainty in bilateral exposures not separately reported. Compare clearing-predicted creditor losses with observed payment shortfalls following a shock; a match alone does not demonstrate that the modeled network path caused all of the observed loss. To identify transmission, seek quasi-exogenous changes in one node's resources while checking that its creditors do not share another shock.

A responsible validation exercise tests numerical feasibility ($0\leq p_i\leq\bar p_i$), equal treatment within a claim class, settlement conservation and sensitivity to missing counterparties. State clearly whether the purpose is vulnerability screening, hypothetical crisis planning or causal estimation. These are different research tasks, and none is replaced by a visually compelling graph of nodes and arrows.

## 6. Evidence, identification and validation design

**Exercise 1.** Suppose A owes B 10, no one owes A, and A has external assets 6. B has independent resources 3 and outside obligations 8. What is the clearing vector? **Solution:** A pays 6 to B; B now has $3+6=9$ and pays its full outside obligation 8.

**Exercise 2.** In Case A, compute A's payment fraction. **Solution:** $(30/7)/12=5/14\approx0.357143$. Each equal-priority A creditor receives about 35.7143% of its claim.

**Exercise 3.** Does a fixed-point solution establish the probability that deposits will be frozen next year? **Solution:** no. The calculation is conditional on assumed recoverable assets and network claims; a probability model for future shocks, funding and policy responses is additionally required.

## 7. Assessment problems and worked solutions

An isolated two-bank circular promise with no outside obligations and no external assets can admit multiple consistent payment vectors. A headline statement that a network-clearing solution is unique **without conditions** is therefore incorrect. Likewise, the formula does not describe a fire-sale equilibrium because external values $e_i$ are fixed. If collateral sales lower those values, network payments and asset prices must be solved jointly; a linear approximation may become unstable or yield multiple equilibria.

Payment priority can reverse which creditors are harmed. If deposits are senior to interbank unsecured debt, treating all liabilities as equal overstates the losses of depositors and understates those of junior wholesale creditors. A real resolution analysis must use legal-entity contracts and statutory waterfalls, not just consolidated financial statements. Several observationally similar network matrices can arise when only balance-sheet aggregates are known.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Eisenberg and Noe (2001), Systemic Risk in Financial Systems](https://doi.org/10.1287/mnsc.47.2.236.9835). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** Eisenberg–Noe provides the clearing fixed-point framework. This two-bank cycle is constructed from its accounting logic, not copied from a published data application. Existence and uniqueness statements apply only with the paper’s applicable regularity conditions.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [financial contagion](financial-contagion.md); [systemic risk](systemic-risk.md); [bank resolution](bank-resolution.md); [deposit insurance](deposit-insurance.md); [liquidity transformation](liquidity-transformation.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
