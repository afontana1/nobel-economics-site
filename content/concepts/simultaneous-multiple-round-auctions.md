---
slug: simultaneous-multiple-round-auctions
title: "Simultaneous multiple-round auctions: spectrum allocation and bidding incentives"
status: substantive-first-pass-unreviewed
revision: v5.3
related_prize_years: [2020]
---

# Simultaneous multiple-round auctions: spectrum allocation and bidding incentives

## Why multiple linked licenses are auctioned together

A **simultaneous multiple-round auction (SMRA)** offers a set of lots—often geographic spectrum licenses—in repeated ascending-price rounds. Bidders can observe evolving prices and standing high bids, then redirect demand across substitutable lots while the auction remains open. Activity and eligibility rules make prolonged passive waiting costly. The design was developed for the United States Federal Communications Commission spectrum auctions during the 1990s, informed by contributions of Paul Milgrom, Robert Wilson and others including Preston McAfee. Read [auction theory](common-value-auctions.md), [exposure problem](exposure-problem.md), [combinatorial auctions](combinatorial-auctions.md), [mechanism design](mechanism-design.md) and the [2020 Nobel chapter](../chapters/2020.md).

SMRA is not the same as a single ascending auction repeated separately for each item, nor as a combinatorial clock auction that directly permits a single all-or-nothing bid on an entire package. Its key insight is that price discovery across **related** goods can help bidders switch when their preferred license becomes expensive. The design does not eliminate the need for rules governing minimum bid increments, information release, withdrawals, bidder identity, eligibility and auction closing.

## Mechanism and the informational environment

Let lots be $j=1,\ldots,J$ and rounds $t=1,\ldots,T$. A bidder $i$ has valuation $v_i(S)$ for each possible package $S$ of lots and a budget or other eligibility constraint. At round $t$ each lot has standing price $p_j^t$ and perhaps a standing high bidder. Under a simple substitute-goods approximation, bidder $i$ compares current surpluses $v_{ij}-p_j^t$. But the relevant decision is actually over a **package** and expected future prices: marginal value of lot $j$ can depend on licenses already held and on uncertain future wins.

A stylized optimization is

$$
\max_{S\subseteq\{1,\ldots,J\}}\Big\{v_i(S)-\sum_{j\in S}p_j^t\Big\}
$$

subject to eligibility and financial constraints. This is a current-price demand calculation, not a proof that bidding exactly for the maximizer is a dominant strategy throughout an ascending multi-round game. Other bidders may respond, minimum increments can be discrete, and bid eligibility affects later rounds. Understanding strategic incentives requires modeling the auction rules and information, not only these static surpluses.

In practical SMRAs, **eligibility** determines how many bidding units a bidder may actively pursue in later rounds. Bidding activity and standing-high-bid positions count toward meeting a prescribed fraction of eligibility. Otherwise a bidder might wait until rivals reveal information and then enter late at the most favorable stage. Auction operators choose activity rules to balance vigorous price discovery against accidental loss of eligibility. A bad rule can discourage switching or trap bidders with obsolete demand.

## Worked example 1: substitution as prices rise

Two regions, A and B, offer separate licenses. An invented operator places value 12 on A and value 10 on B, and wants at most one license. At provisional prices 5 and 5, surpluses are $12-5=7$ for A and $10-5=5$ for B, so A is preferred. Later, suppose A costs 11 and B costs 7: surpluses become 1 for A and 3 for B, so the operator prefers B. A design that lets the bidder reassess across simultaneous rounds can make this switch possible before the auction ends. In separate sequential auctions, uncertainty about later prices could prompt inefficient early purchases.

If the later prices are 13 for A and 9 for B, A's surplus is -1 and B's is 1; the bidder would prefer bidding only on B in the simple private-value comparison. The calculation deliberately ignores rivals' strategies, future price movements, license-package complementarities and cash constraints. It is a teaching example of price discovery rather than a forecast of a real FCC round.

## Worked example 2: complementarities create exposure risk

Now suppose a different bidder values each license alone at 2 but the combination A plus B at 12. If both cost 5 and it could purchase both with certainty, package surplus would be $12-5-5=2$. Yet if the bidder bids separately and wins only one at price 5, its payoff is $2-5=-3$. That negative payoff is an **exposure problem**: the bidder risks winning a costly subset of the desired package. A simultaneous auction provides information and switching opportunities, but cannot guarantee the desired set will be acquired at an affordable joint price.

A package-bidding design may reduce exposure by accepting an all-or-nothing bid, but then optimization, transparency and the allocation of complementary packages become more complicated. A seller cannot simply take the highest standalone bids without considering feasible combinations. The proper design depends on whether spectrum licenses are mainly substitutes, complements, or both for different bidders. Some frequencies and geographic regions also carry common-value components that make other bids informative.

## Incentives, common values and closing rules

A bidder's value for a license may depend on interference, rivals' allocations, the future availability of devices, or demand for mobile services. In common-value environments, early bids can reveal information but also generate a winner's curse when winning indicates the bidder was too optimistic. Ascending rounds may reduce uncertainty by revealing competitors' willingness to pay; they do not remove asymmetric information or guarantee an efficient allocation.

Collusion and signaling are additional concerns. When bidders can use bids to suggest territories or punish rivals, repeated price announcements can support strategic coordination, especially if bidder identities and detailed bidding patterns are public. Regulators may restrict communications and alter information release to limit that behavior, while retaining enough transparency for price discovery. Reserve prices and bidding increments can also affect entry and revenue. No auction format is universally revenue maximizing when environments change.

A closing rule often waits until eligible bidding activity sufficiently stops across the collection of lots, rather than finalizing each lot immediately as soon as a temporary leader appears. That matters because finalizing one lot too early can remove a substitute from consideration and distort bids elsewhere. Rules for withdrawals and default are necessary when bidders change course or fail to pay; withdrawal penalties can deter strategic behavior but also deter efficient bidding when uncertainty is high.

## Evaluating outcomes rather than designs alone

The economic objective may include efficient spectrum utilization, coverage, competition, public revenue and diversity of market participants. A high auction price is not automatically a welfare improvement if it leads to underinvestment or market concentration; a low price is not automatically evidence of a flawed design if competition is limited or reserve conditions differ. Performance assessment needs license-level data, bidder participation, after-market transfers, service deployment, and the resulting consumer and producer outcomes.

Empirical inference is difficult because regulators choose formats for environments with different license complementarities, bidder populations and industry expectations. Comparing final revenues across two auction formats without controlling for these differences is not a clean causal evaluation. A credible study would specify its welfare target and counterfactual feasible auction rules, and account for auction participation, risk exposure and subsequent market structure.

## Source-to-claim map

- [Royal Swedish Academy (2020), scientific background for the Prize in Economic Sciences](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf): design lineage, 1994 FCC application, SMRA and activity rules.
- [Milgrom (2020), Nobel biographical account](https://www.nobelprize.org/prizes/economic-sciences/2020/milgrom/biographical/): design history and rationale from one participant; this is not independent evidence of welfare impact.
- [2020 Nobel Prize advanced information](https://www.nobelprize.org/prizes/economic-sciences/2020/advanced-information/): official broader auction-theory and auction-design research context.

## Exercises and worked solutions

**Exercise 1.** If A is worth 15 at a standing price of 12 and B worth 11 at price 7, which is preferred by a unit-demand bidder? **Solution:** B, because net surpluses are 3 and 4 respectively, ignoring eligibility and future competition.

**Exercise 2.** In the exposure example, what is the loss if only A is won at price 5? **Solution:** $2-5=-3$; winning both at these prices would yield $12-10=2$.

**Exercise 3.** Why could a strict activity rule lower a bidder's ability to switch? **Solution:** Eligibility lost for inactivity may not be recoverable, making it impossible to redirect to desired lots later even when price information improves.

## Editorial status and provenance

**Version 5.3, unreviewed teaching manuscript (9 November 2026).** Bidder values and round prices are invented. The auction history was checked using official 2020 prize material; neither equilibrium behavior nor actual FCC outcomes have been independently replicated. Rules differ across auctions and must be verified before applying this account to a specific sale.
