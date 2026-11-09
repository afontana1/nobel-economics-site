---
slug: optimum-currency-areas
title: "Optimum currency areas: shared money and asymmetric shocks"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2004]
---

# Optimum currency areas: shared money and asymmetric shocks

## The problem of monetary boundaries

An **optimum currency area (OCA)** is a set of regions for which the advantages of a shared currency or irrevocably fixed exchange rates plausibly outweigh the costs of losing separate nominal exchange-rate and monetary adjustment. It is an analytical criterion, not a statement that any named monetary union is necessarily optimal. A common currency reduces exchange conversion costs and exchange-rate uncertainty inside the area, but member economies cannot each select a different nominal short-term interest rate or nominal depreciation in response to local shocks.

The key issue is *asymmetry*. When two regions face similar output and inflation disturbances, one common monetary response may fit both. If one region faces a collapse in demand while another booms, a shared rate may amplify their divergence. Labor mobility, flexible relative wages, integrated private financial markets, automatic fiscal insurance and cross-region public transfers can substitute partly for independent exchange rates. The degree of international trade and pricing currency also affects the benefits of a common unit of account.

## Research lineage

Mundell's 1961 paper framed currency boundaries around economic adjustment rather than sovereignty alone. McKinnon's 1963 analysis emphasized trade openness, while Kenen's 1969 contribution highlighted production diversity and risk sharing. These are complementary criteria, not a published checklist that automatically produces a definitive yes/no decision. Later currency-union research also explores endogenous effects: trade integration and business-cycle synchronization may change after adoption. The [1999 Nobel chapter](../chapters/1999.md) places Mundell's open-economy work in context.

## A transparent two-region policy-loss model

Suppose the output gaps for regions $A$ and $B$ respond to a common real policy stance $r$, but their ideal stances differ because their demand shocks are $d_A$ and $d_B$. Normalize the output-gap response to one, so $x_A=d_A-r$ and $x_B=d_B-r$. A common central bank minimizes the weighted quadratic loss

$$
L(r)=w(d_A-r)^2+(1-w)(d_B-r)^2,\quad 0<w<1.
$$

Differentiating, $L'(r)=-2w(d_A-r)-2(1-w)(d_B-r)$, so the unique minimizing shared stance is

$$
r^*=wd_A+(1-w)d_B,
$$

and the irreducible cross-region mismatch loss at this optimum is

$$
L(r^*)=w(1-w)(d_A-d_B)^2.
$$

With separate monetary policy each region could set its own $r_j=d_j$ and obtain zero *in this deliberately narrow model*. The common-currency loss therefore rises with squared differences in local shocks and reaches zero when the shocks match. The calculation omits the gains from a common currency, inflation dynamics and strategic spillovers; it is not a welfare theorem about any real currency union.

## Solved example 1: asymmetric regional shocks

Take equally sized regions $w=1/2$, $d_A=4$ and $d_B=-2$, where positive values represent a desired more restrictive stance under our sign convention for output gaps. The shared optimum is $r^*=(4-2)/2=1$. Region $A$ has gap $x_A=3$, region $B$ has $x_B=-3$, and weighted loss is $(1/2)9+(1/2)9=9$. With separate stances the model would choose $r_A=4$ and $r_B=-2$, eliminating this artificial quadratic mismatch. If the benefits of a shared currency, measured in comparable welfare units, are only 6, they do not offset a mismatch cost of 9 in this toy framework.

## Solved example 2: adjustment reduces the mismatch

Now suppose mobility and fiscal transfers reduce the effective shocks to $d_A=2$ and $d_B=0$. The common optimal stance is again $r^*=1$, but regional gaps become $1$ and $-1$; loss falls to 1. If transaction-cost savings are 6 in the same normalized units, the net gain is 5. This does not prove that fiscal insurance is free: taxes, moral hazard, administrative capacity and political consent may impose costs absent from the calculation.

## Counterexample: high mobility is not costless

A region may appear able to adjust by emigration, but migration can separate families, erode the local tax base and strain housing in receiving regions. A model treating every mobile worker as an identical production input misses demographic and social costs. Similarly, internal wage cuts may restore relative competitiveness over time but can increase real debt burdens and depress consumption when liabilities are nominally fixed. OCA indicators should not collapse these heterogeneous costs into a single index without explaining weights and policy alternatives.

Other important failure cases include banking systems tied to national fiscal authorities, common central bank policies transmitted differently through mortgages, and external energy-price shocks that hit industries unevenly. Financial integration can diversify risks but can also move funding stress rapidly across borders. A currency union can possess robust private insurance but limited public risk sharing, or the reverse; neither condition guarantees that all local shocks will be absorbed.

## Evidence, counterfactuals and choice

Empirical work can estimate regional shock correlations, labor migration responsiveness, relative-price adjustment speeds, fiscal smoothing and trade transaction savings. But a high historical correlation can break during crises, and correlations themselves depend on how the union changes production specialization. To estimate effects of joining a monetary union, researchers must address endogenous accession, simultaneous trade or banking reforms, and the fact that monetary regimes influence private contracts. Synthetic controls or difference-in-differences require credible untreated comparisons, stable pretrends and disclosure of sensitivity to crisis years.

Decision makers must distinguish the criteria for entering from those for operating a union after entry. Exiting a shared currency may entail redenomination disputes and bank runs, so the option value of keeping national money cannot be judged solely by a static average-mismatch calculation. The social distribution of costs is central: exporting manufacturers, tourism firms, borrowers and mobile skilled workers experience different effects than geographically immobile households. See [exchange-rate regimes](exchange-rate-regimes.md), [impossible trinity](impossible-trinity.md), and [policy commitment](policy-commitment.md).

## Primary reading and claim map

- [Mundell (1961), *A Theory of Optimum Currency Areas*](https://www.sfu.ca/~kkasa/mundell_61.pdf): original labor-mobility and currency-area argument; linked copy is for reading, not republication.
- [Kenen (1969), *The Theory of Optimum Currency Areas: An Eclectic View*](https://doi.org/10.2307/j.ctvbcd28k.14): diversified production and adjustment criteria.
- [Mundell (1963), *Capital Mobility and Stabilization Policy*](https://doi.org/10.2307/139336): related regime tradeoffs, not the quadratic loss model on this page.

## Assessment with full solutions

**Exercise 1.** Equal regions have $d_A=2$ and $d_B=2$. **Solution:** $r^*=2$, both gaps are zero, and the loss from asymmetric adjustment is zero.

**Exercise 2.** With $w=1/4$, $d_A=4$, $d_B=0$, find the shared stance and loss. **Solution:** $r^*=1$ and $L=(1/4)(3^2)+(3/4)(-1)^2=3$.

**Exercise 3.** Does the model establish that a region should never join when shocks differ? **Solution:** no. Currency transaction savings, risk-sharing arrangements, future political responses and costs of independent monetary volatility lie outside $L$.

## Risk correlations and the direction of the cost

Suppose the regional desired stances are random variables with variances $\operatorname{Var}(d_A)=\sigma_A^2$, $\operatorname{Var}(d_B)=\sigma_B^2$, and covariance $\operatorname{Cov}(d_A,d_B)$. The expected mismatch loss in the simple model is

$$
\mathbb E L(r^*)=w(1-w)\left[(\mathbb Ed_A-\mathbb Ed_B)^2+\sigma_A^2+\sigma_B^2-2\operatorname{Cov}(d_A,d_B)\right].
$$

Thus, holding individual variances and average desired stances fixed, more positively correlated shocks reduce expected policy mismatch. This is a reason synchronization matters; it does **not** mean a common adverse shock is harmless. Every region may suffer a recession simultaneously, and a common rate may be constrained by a lower bound or a financial crisis. Cross-region correlations are also affected by sector composition and shared supply chains, which can change *because* countries adopt a single currency. A causal evaluation cannot assume the observed pre-entry shock distribution stays invariant indefinitely.

## Editorial boundary

The illustrative loss function is original and **unreviewed**. This is a teaching manuscript, not a quantitative assessment of any actual currency area. Prior to publishing policy advice, verify original historical works and incorporate credible data on adjustment mechanisms, fiscal institutions and distributional welfare.
