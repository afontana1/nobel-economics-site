---
slug: financial-contagion
title: "Financial contagion: interbank links, fire sales and funding cascades"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2022]
---

# Financial contagion: interbank links, fire sales and funding cascades

## 1. Definition and how it differs from common exposure

Financial contagion is the propagation of a disturbance from one financial institution, market or funding location to another through economic or contractual connections. A common recession that independently damages all banks is **not** proof of contagion. Nor must contagion be a literal chain of insolvencies. It can transmit through a wholesale funding freeze, forced sale of assets, changing collateral margins, depositor information and settlement delays. Mechanisms can coexist and create feedback loops.

Allen and Gale (2000) examine how interregional interbank claims can insure against local liquidity shocks and also transmit a disruption. Their insight is not the simple claim that every extra connection is dangerous: the completeness and configuration of the network affect how losses are shared. Later clearing-network work, fire-sale models and modern empirical studies add different frictions. A careful manuscript should state which connections are modeled and which remain outside its scope.

## 2. Balance sheets and a direct-credit transmission mechanism

Suppose bank A promises bank B $L_{AB}$ at date one. Let recoverable external assets of A be $x_A$ and A's other senior claims be $s_A$. If the contract is unsecured, pro-rata and on the same priority rung, B's recovery is a fraction of total estate distributions rather than automatically the first dollars paid. For a one-creditor demonstration with no other claims, B's payment from A is $p_A=\min(L_{AB},x_A)$. B's asset value and solvency consequently depend on the receipts from A:

$$
E_B=x_B+p_A-D_B,
$$

where $x_B$ is B's independently recoverable asset value and $D_B$ its obligations. When $E_B<0$, B cannot repay every creditor in full under the toy waterfall. This is **contractual contagion**, because a decline in A's recoverable estate lowers B's receipts. The equation by itself says nothing about the counterfactual losses faced by households unless B contracts credit or delays payment.

For several nodes, reciprocal obligations require a simultaneous clearing solution rather than sequentially picking which bank fails first. Double counting can arise when a balance-sheet analyst treats a claim on a bank as an independent real asset even though it is simultaneously a liability elsewhere in the same system. The correct consolidated economic loss starts with external assets and the costs of liquidation, while network claims redistribute losses among claimants.

## 3. Price-mediated losses and collateral feedback

Consider banks that hold the same illiquid security. Bank A sells $s$ units to satisfy margin calls, moving the price according to $P(s)=P_0-\lambda s$ over a limited local range where $P(s)$ remains nonnegative. Bank B marks its $h_B$ securities to this lower price, causing an accounting loss $h_B\lambda s$. If B then faces a leverage constraint it may sell more, increasing $s$ and causing further markdowns. The relation describes a local teaching approximation, not an empirical market-impact law valid for large sales.

One can express a simplified feedback as $s=s_0+\phi(P_0-P(s))$, yielding $s=s_0/(1-\phi\lambda)$ when $\phi\lambda<1$. The denominator shows amplification. If $\phi\lambda\geq1$, the linear approximation does not possess a stable finite positive solution; it is **not** a theorem that real asset prices must literally become infinite or negative. Market depth, circuit breakers, asset substitutions and regulation bound the applicable region.

## 4. Solved numerical cases and interpretation

**Case A — propagation through a promise.** A owes B 8 monetary units and, absent a shock, has 9 available for that claim. B has independent resources of 1 and owes its creditors 8. Normally B receives 8, holds resources 9 and meets its promises. After A's external recovery falls to 5, B receives 5; B then holds only $1+5=6$ and faces a shortfall of 2. The additional B loss is not another independent real-economy shock; it is partly the distribution of A's lost assets through a contractual network.

**Case B — funding feedback.** Let first-round sales be $s_0=10$, price-impact slope $\lambda=0.02$ and balance-sheet reaction $\phi=15$. Then $\phi\lambda=0.30$ and total sales in the local linear model are $s=10/(1-0.30)=14.2857$. Price declines by $0.02(14.2857)=0.285714$ relative to its initial unit scale. With $\phi=50$ the denominator becomes zero: abandon that local model and investigate binding nonlinear constraints.

## 5. Failure cases and policy boundaries

An informative design pairs the timing of a shock to one bank with **pre-shock** exposures at other institutions. Regress changes in creditor outcomes on preexisting contractual exposure, controlling for common holdings and location-specific demand. Pre-shock network centrality can itself reflect risk preferences, so exposure coefficients are not automatically causal. Alternative identification includes staggered regulatory changes, instrumented settlement-link shocks and high-frequency payment disruptions, each with different assumptions.

Validate payment waterfalls at the legal-entity level and distinguish bank subsidiaries from consolidated parent companies. Record maturity, collateral, netting sets, ranking of insured deposits and liquidity facilities. Test spillovers to nonbank lenders and borrowers, and report when contagion estimates are sensitive to mark-to-market conventions or the choice of market price proxy. Simulation of network cascades should be labeled scenario analysis unless real exposure data and an uncertainty model support statistical inference.

## 6. Evidence, identification and validation design

**Exercise 1.** Bank A promises B 12 but recovers only 7. B has external assets of 4 and obligations of 13. What is its shortfall? **Solution:** B's resources are $7+4=11$, so the shortfall is 2.

**Exercise 2.** In the fire-sale feedback model $s_0=6$, $\lambda=0.01$, $\phi=20$. Compute $s$. **Solution:** $s=6/(1-0.2)=7.5$; the local price change is $0.075$.

**Exercise 3.** Why could a direct-exposure event study confuse contagion with common risk? **Solution:** banks lending to A may also own A's industry assets. Their losses can arrive from those common holdings even if A pays every contractual claim; preexisting asset overlap and event timing must be examined.

## 7. Assessment problems and worked solutions

Direct exposures can diversify a shock across many creditors and sometimes reduce the probability that any one bank fails. The same network may be more or less robust depending on external capital buffers, the direction of obligations, claim seniority, and default costs. A complete network is not unconditionally safer than an incomplete one under arbitrary models, shock distributions or market-price channels. Contracts with collateral, netting and central clearing can change the direction of transmission.

Evidence of contemporaneous stock-price declines at connected banks does not alone prove contagion. They may share borrowers or react to the same macroeconomic announcement. Payment-system data reveal settlement failures but may miss off-balance-sheet exposures and rehypothecated collateral. Crisis policy can interrupt one path while worsening a different incentive; government guarantees may reduce immediate runs but encourage correlated portfolio choices later.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Allen and Gale (2000), Financial Contagion](https://doi.org/10.1086/262109). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** Allen–Gale is the original interregional liquidity-sharing model. The bilateral credit arithmetic and linear fire-sale feedback are independently constructed extensions; neither should be attributed as a literal numerical example from their 2000 article.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2022.md).
- **Related articles:** [systemic risk](systemic-risk.md); [interbank network clearing](interbank-network-clearing.md); [liquidity transformation](liquidity-transformation.md); [bank resolution](bank-resolution.md); [credit crunch](credit-crunch.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
