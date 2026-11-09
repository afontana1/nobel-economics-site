---
slug: experimental-economics
title: "Experimental economics: induced markets, incentives, and market institutions"
status: substantial-revision-unreviewed
related_prize_years: [2002, 2019]
revision: v3.4
---

# Experimental economics: induced markets, incentives, and market institutions

## 1. Domain and original contribution

**Experimental economics** creates a controlled decision environment to test economic mechanisms, preferences, strategic interactions or institutions. The experimenter can vary trading rules, information, incentives and payoff functions, then observe choices and outcomes. Vernon Smith's 1962 study of market behavior under laboratory double auctions is a foundational contribution associated with the [2002 Nobel chapter](../chapters/2002.md). Laboratory market experiments differ from field [randomized controlled trials](randomized-controlled-trial.md), though both can use randomization and credible behavioral outcomes.

The central scientific advantage is **control over key variables**: the researcher can assign artificial buyer values and seller costs, making the theoretical competitive allocation observable as a benchmark. The limitation is equally important: a lab market with students and tokens is not automatically a faithful model of a large industrial economy. Distinguish the prediction being tested from the broader policy mechanism one hopes it illuminates.

## 2. Induced values, gains from trade and equilibrium

Suppose four buyers each demand one unit with reservation values $(12,10,8,6)$ and four sellers each offer one with costs $(2,5,9,11)$. A trade between buyer $i$ and seller $j$ creates surplus $v_i-c_j$ if both prefer the trade. Sort buyers by descending value and sellers by ascending cost. Efficient trading matches the first and second pairs, because $12-2=10>0$, $10-5=5>0$, while $8-9=-1<0$. Total maximum realized surplus is $10+5=15$.

A market-clearing competitive price $p$ under this discrete schedule can lie between the second seller's cost, 5, and the third seller's cost, 9, while accounting for the marginal buyer's values. For example, $p=8.5$ induces the two high-value buyers to purchase and only the two low-cost sellers to sell, yielding two units and surplus 15. A price within the feasible region may distribute surplus differently while leaving total efficiency unchanged.

Define realized allocative efficiency as

$$
\eta=\frac{\sum_{\text{trades}}(v_i-c_j)}{\max_{\text{feasible allocations}}\sum(v_i-c_j)}.
$$

If the experiment realizes only the $(12,2)$ pair, its realized surplus is 10 and efficiency is $10/15=2/3\approx66.7\%$. If it also matches $(10,5)$, efficiency reaches 100%. Efficiency is not equivalent to fairness, equal surplus division, competitive pricing, or truth-telling. A participant's own payoff depends on the trading price and their assigned value or cost, even when aggregate surplus is fixed.

## 3. A simple bargaining and strategic illustration

The accounting identity for any successful buyer–seller pair clarifies why transaction prices redistribute, rather than create, total surplus:

$$
(v_i-p)+(p-c_j)=v_i-c_j.
$$

This identity holds only for matched trades; it says nothing about whether a trading rule creates the efficient match in the first place. At price $p=8.5$, buyer 1 receives $12-8.5=3.5$ and seller 1 receives $8.5-2=6.5$, summing to 10 for the first trade. Buyer 2 receives $10-8.5=1.5$ and seller 2 receives $8.5-5=3.5$, summing to 5. Aggregate buyer surplus is $5$, seller surplus is $10$. If the same efficient trades clear at $p=7$, buyers gain $12-7=5$ and $10-7=3$, total $8$; sellers gain $7-2=5$ and $7-5=2$, total $7$. Total social surplus remains 15. The experimental rule can affect distribution even when it does not alter the efficient quantity.

Double-auction rules let buyers bid and sellers ask, with price and allocation depending on trade order and institutional details. An equilibrium benchmark describes the potential result of mutually beneficial trading, but laboratory subjects may make errors, withhold offers, learn across rounds, exhibit social preferences or misunderstand the payoff structure. Comparing observed prices and efficiency with the benchmark tests a joint hypothesis about preferences, information, learning and institutional rules. Apparent convergence is not a proof that every real market is competitive.

## 4. Identification within an experiment

Suppose one group of sessions uses a double auction and another a posted-offer institution. Randomizing the **session** to trading rules can identify the effect of the assigned institution on session-level efficiency, assuming no cross-session interference and comparable participant pools. If 10 sessions per rule have mean efficiencies of 0.90 and 0.75, the constructed treatment contrast is $0.15$, or 15 percentage points. One must not calculate standard errors as if every trade within every session were independently randomized: multiple trades by the same players are dependent, and the session is the relevant assignment unit.

Order effects and learning are another complication. Repeating a game with the same people can change their decisions as they infer opponent behavior. A within-subject crossover design should counterbalance institutional order and account for carryover. Monetary incentives can align subjects with induced values, but this depends on whether participants understand and believe the payoff rules and whether nonmonetary preferences matter. Anonymity and experimenter demand may change social behavior.

## 5. Relation to field evidence and policy

Market experiments provide clean mechanism tests: when an auction rule changes, researchers can measure bids, information aggregation, entry or surplus under known valuations. Such evidence can guide [auction design](combinatorial-auctions.md) and matching institutions, but real bidders may face financing limits, complex corporate objectives, repeated interactions and incomplete value information. Policies should not be adopted solely because a particular laboratory treatment produced high efficiency.

Replicable documentation includes participant recruitment, payment rules, exact software or instruction text, equilibrium computations, sequence of rounds, randomization protocol, all excluded sessions and scripts for reconstructing allocations. A successful experiment should report economic effect sizes as well as significance. Experimenter discretion in stopping trading rounds or redefining valid bids can alter outcomes.

The field also overlaps with behavioral economics: deviations from a narrow selfish rational-choice model can be informative. But observed deviations may reflect misunderstanding, risk attitudes, bounded attention or social preferences; experiments should distinguish explanations through discriminating treatments rather than attaching a single label after the fact.

## 6. Exercises, provenance and sources

**Problem A.** Buyers value $(11,7)$ and sellers cost $(3,9)$. **Solution:** only one efficient trade, surplus $11-3=8$. A second trade would destroy $7-9=-2$ surplus.

**Problem B.** Two trading institutions have average surplus 24 and 18 on a common theoretical maximum 30. **Solution:** efficiencies are $24/30=80\%$ and $18/30=60\%$, a 20-percentage-point difference. This is a descriptive contrast unless assignment and inference support causal interpretation.

**Problem C.** Why can 200 trades across four sessions provide less evidence than 100 trades across 20 sessions? **Solution:** institutional rules are assigned at session level; many trades within a session share participants and shocks.

**Sources:** Smith (1962), *An Experimental Study of Competitive Market Behavior*, *Journal of Political Economy* 70(2), 111–137 ([original publisher record](https://www.journals.uchicago.edu/doi/pdf/10.1086/258609); [Chapman repository](https://digitalcommons.chapman.edu/economics_articles/16/)). The [2002 prize chapter](../chapters/2002.md) explains his contribution; the [2019 chapter](../chapters/2019.md) covers distinct field experiments. All market schedules, numerical prices and institutional contrasts here are teaching inventions, not reported Smith-session data. Detailed source replication and independent peer review remain pending.

**Connected:** [Game theory](game-theory.md) · [Combinatorial auctions](combinatorial-auctions.md) · [RCT](randomized-controlled-trial.md) · [External validity](external-validity.md) · [2002 chapter](../chapters/2002.md).

### Incentive compatibility of the laboratory environment

Induced-value experiments rely on participants understanding how cash payments map into utility. If payoff scales are tiny, subjects may disregard monetary rewards; if incentives are enormous, ethical and risk considerations change. Repeating markets may yield more efficient allocations partly through learning rather than through the market rule in isolation. To separate the mechanisms, randomize rule order, measure comprehension, and report prices, bids, quantities, surplus and individual payoffs. A market with high total surplus but large losses for one group may generate political opposition when exported into a real institution. Distribution and dynamic participation deserve analysis alongside allocative efficiency.

*Provenance: independent teaching reconstruction, Version 3.4; unreviewed.*
