---
slug: systemic-risk
title: "Systemic risk: correlated failures, externalities and prudential policy"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Systemic risk: correlated failures, externalities and prudential policy

## 1. Concept, genealogy and the relevant counterfactual

Systemic risk is the risk that disruptions impair **the functioning of a financial system**, rather than merely lowering the value of a particular bank. Common exposure can make many institutions fail together even with few direct interbank loans; contractual networks can propagate an initially local shock; panic sales and funding withdrawal can create additional endogenous losses. A large bank loss is not by itself evidence of a systemic crisis. The relevant counterfactual asks whether one institution's action changes expected losses imposed on others that its own shareholders and creditors do not fully bear.

The key research lineage includes Diamond–Dybvig's liquidity-run logic, Allen and Gale's interregional contagion, Eisenberg and Noe's clearing networks, and Acharya's model of **endogenous correlated risk choice**. These are different mechanisms. A network default model cannot automatically identify fire-sale spillovers; a correlation measure does not establish who caused the correlation. Proper regulation must distinguish solvency, liquidity, network position, and incentives to shift risk onto creditors or public insurance.

## 2. Correlation, joint-tail probability and individual incentives

Let $D_i$ indicate default of bank $i$. An individual supervisor might watch $P(D_i=1)$, while the planner cares about a joint-tail event such as $P(\sum_i D_i\geq k)$. For three otherwise symmetric banks, suppose each has default probability $q$ and defaults are independent. The probability that at least two fail is

$$
P\left(\sum_{i=1}^3D_i\geq2\right)=3q^2(1-q)+q^3.
$$

If instead every bank loads on exactly the same binary shock, with the same marginal $q$, the probability of at least two failures is $q$. Marginal default tests can therefore report identical risk while systemwide crash probabilities differ sharply. The distinction matters even if an individual loan portfolio is diversified internally: all banks can diversify into the *same* securities, creating aggregate concentration.

To formalize an externality, bank $i$ chooses risk $a_i$ and earns private expected net value $V_i(a_i)$, but its action imposes expected damage $H_i(a_i,a_{-i})$ on counterparties, deposit guarantors or credit users. Private optimization uses $V'_i(a_i)=0$; the planner instead needs $V'_i(a_i)-\partial H_i/\partial a_i=0$. The policy question is whether the damage derivative is sufficiently well measured for a corrective requirement to improve welfare rather than invite model arbitrage.

## 3. Systemwide buffers and the measurement problem

Possible safeguards include thicker loss-absorbing equity, better liquidity insurance, limits on connected exposures, consistent recovery planning and systemic surcharges. But a capital ratio calculated at a single bank can miss similarity in assets across banks. Network centrality can also be misleading: a central institution may net positions or absorb shocks rather than transmit them. A systemwide stress test should report a scenario, loss transmission rules, liquidity access, private incentives, and which margin of behavior would change if requirements rose.

CoVaR-type conditional tail measures, stress-loss estimates and expected capital shortfall are **measurement devices**, not interchangeable causal estimands. Each depends on time horizon, market data, liability seniority and model assumptions. They can rank institutions differently, especially when one bank is large but relatively unconnected and another has a small balance sheet with large derivatives exposures. A regulator should disclose the denominator and scenario rather than publish an unexplained single-number ranking.

## 4. Solved numerical cases and interpretation

**Case A — unchanged marginal risk, different joint risk.** Take $q=0.10$. Independent defaults yield $3(0.1)^2(0.9)+(0.1)^3=0.028$ for at least two failures; perfectly common defaults yield $0.10$. Both systems have expected total defaults of $3q=0.30$. The example proves a statement about joint probability under its specified dependence structure, **not** a quantified estimate of an actual banking system.

**Case B — evaluating a corrective fee.** Suppose a bank can choose a high-risk strategy yielding extra private expected profit 4 units, but it imposes additional expected losses of 7 units on others. Without a charge it prefers the high-risk strategy. A charge of 5 units changes its private differential to $4-5=-1$ and deters the action. If the causal external cost were only 2, the same rule could destroy net value instead. This is why accurate attribution of systemic costs matters more than merely declaring any risk change socially harmful.

## 5. Failure cases and policy boundaries

Useful research designs combine supervisory balance-sheet exposures with instrument-level common holdings, contractual maturities and borrower-level credit outcomes. Compare banks with similarly exposed portfolios but different contractual network positions after a plausibly exogenous localized shock. Use geographic or legal borders cautiously: they can affect both borrowers' demand and banks' asset values. A credible shock design should track collateral sales, liquidity draws, counterparty payments, asset valuations and credit supply at multiple dates.

Stress testing is not random assignment. An exercise specifying losses of 20% on a particular asset class can reveal conditional vulnerabilities, but it does not identify the unconditional probability of that scenario. Test multiple shock concentrations, allow endogenous reactions, quantify uncertainty around recoveries, and explain how guarantees or resolution policies alter incentives. External validity is particularly difficult because crisis behavior changes precisely when old statistical relationships stop being stable.

## 6. Evidence, identification and validation design

**Exercise 1.** Three banks each fail with independent probability 0.2. Find the chance of at least two defaults. **Solution:** $3(0.2)^2(0.8)+(0.2)^3=0.104$.

**Exercise 2.** All three default under one common event of probability 0.2. What is the expected default count and the tail probability? **Solution:** expected count $3(0.2)=0.6$; at least two default with probability $0.2$.

**Exercise 3.** The extra private return from correlated risk is 6 while the estimated marginal external loss is 9. Would a 7-unit risk-sensitive fee deter it? **Solution:** yes, since $6-7=-1$; the social differential is $6-9=-3$ under the assumptions. A real implementation must establish the external loss and identify the base on which the fee is levied.

## 7. Assessment problems and worked solutions

A portfolio shared by all banks is not automatically inefficient. Common assets can be highly liquid and improve individual resilience. Nor does a correlation spike establish that banks colluded: correlated fundamentals or a simultaneous policy announcement can move prices together. An apparent contagion episode could reflect unobserved exposure to the same borrowers. Identification therefore requires a comparison capable of separating an idiosyncratic shock from a common shock, as well as understanding when counterparties' claims mature.

A macroprudential charge may create migration to nonbank lenders, offshore branches or legally distinct affiliates. A test based only on insured banks can miss that substitution. When equity requirements rise, the model must permit banks to change funding mixes, prices, lending standards and asset risk; calculating effects on an unchanged portfolio is only a first approximation. Any systemic-welfare statement also needs a measure of household or firm credit disruptions, not just a count of defaults.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Acharya (2009), A Theory of Systemic Risk and Design of Prudential Bank Regulation](https://doi.org/10.1016/j.jfs.2009.02.001). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** Acharya supplies the theoretical rationale for prudential regulation that considers joint as well as bank-specific risk; the examples use deliberately simplified Bernoulli variables and are not calibrated from that paper.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [financial contagion](financial-contagion.md); [interbank network clearing](interbank-network-clearing.md); [bank run](bank-run.md); [capital adequacy requirements](capital-adequacy-requirements.md); [financial accelerator](financial-accelerator.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
