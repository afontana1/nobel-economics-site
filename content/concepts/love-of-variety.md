---
slug: love-of-variety
title: "Love of variety: CES utility, price indexes and gains from product access"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2008]
---

# Love of variety: CES utility, price indexes and gains from product access

## Economic meaning

Love of variety means that a consumer derives value from access to differentiated options rather than only from the aggregate physical quantity of a single standardized product. This can reflect a desire to consume multiple products, different consumers preferring different products, or productive users seeking specialized intermediate inputs. **More listed products do not automatically increase welfare**: quality, switching costs, compatibility, search and the cost of creating a variety matter. An economic welfare calculation requires a specified utility or production aggregator, not merely a count of available brands.

Dixit and Stiglitz (1977) provided an influential model of preferences over differentiated goods and the equilibrium provision of product diversity under monopolistic competition. Krugman's 1979 and 1980 trade work used similar tractable ingredients to show gains from access to foreign varieties beyond the usual comparative-advantage channel. These are model-based results; actual consumers may value specific attributes, brands or networks in ways the symmetric aggregator does not capture.

## The CES consumption aggregator

Let $c_i\geq0$ denote the quantity of variety $i$, with $0<\rho<1$, and define

$$
C=\left(\sum_{i=1}^{n}c_i^{\rho}\right)^{1/\rho},\qquad
\sigma=\frac{1}{1-\rho}>1.
$$

The parameter $\sigma$ is the elasticity of substitution between varieties in the standard symmetric CES environment. A lower $\sigma$ (above one) means stronger differentiation; a higher value makes individual varieties closer substitutes. At symmetric consumption $c_i=q$, the aggregator becomes

$$
C=(nq^{\rho})^{1/\rho}=n^{1/\rho}q.
$$

If total physical quantity $Q=nq$ is fixed and divided equally, then $C=Q n^{1/\rho-1}=Q n^{1/(\sigma-1)}$. In this stylized setup additional varieties raise the composite for a given physical total. This is a preference representation with a normalization choice, not an observed conversion factor from goods into happiness.

## The dual expenditure index

With positive variety prices $p_i$, cost minimization for a target composite consumption level yields a CES price index

$$
P=\left(\sum_{i=1}^{n}p_i^{1-\sigma}\right)^{1/(1-\sigma)}.
$$

The least nominal expenditure needed for composite quantity $C$ is $E=PC$. For equal prices $p_i=p$, the index simplifies to $P=pn^{-1/(\sigma-1)}$. This index can fall when additional product varieties become available even though no existing item's posted price falls. The interpretation depends on keeping quality, the preference parameters and the commodity definition stable. Changes in measured variety may also reflect product relabeling or duplicative brands rather than new meaningful choices.

## Solved example 1: additional varieties lower the CES index

Take invented $\sigma=3$ and equal price $p=10$. With $n=4$ varieties, $P=10/\sqrt{4}=5$. With $n=9$ varieties at the same price, $P=10/\sqrt{9}=10/3\approx3.333$. The ratio is $2/3$: in this model the cost of obtaining one normalized unit of CES composite consumption falls by one third. It does *not* show that a household's actual grocery spending falls by a third; the index normalizes consumption and holds the unusual symmetric CES assumptions fixed.

## Solved example 2: the substitution parameter changes the gain

Keep $p=10$ and compare four with nine varieties, but raise substitution elasticity to $\sigma=5$. At four varieties $P_4=10\cdot4^{-1/4}\approx7.0711$; at nine varieties $P_9=10\cdot9^{-1/4}\approx5.7735$. Their ratio is $(4/9)^{1/4}\approx0.8165$, so the price-index reduction is about 18.35%, smaller than in the $\sigma=3$ case. The result is sensitive to substitution, which must be estimated rather than chosen solely for convenient arithmetic.

## Variety supply, entry and welfare

Consumers do not choose the number of possible products in isolation. A firm deciding to develop a new brand pays a fixed cost; it enters if the anticipated contribution margin covers that cost. Because the firm cannot generally capture the full consumer surplus of a novel variety, the private entry incentive may be too weak. At the same time, the entrant can steal sales from existing suppliers without increasing social value by the same amount, potentially creating excessive entry. The balance depends on how differentiated the products are, their costs and the market's feasible pricing arrangements. The foundational welfare research highlights precisely this quantity-versus-diversity tradeoff.

Trade can enlarge the set of available products while allowing each producer to exploit scale economies. More choice benefits some consumers but can impose adjustment costs on import-competing producers. A welfare comparison must include quality, delivered prices, lost local varieties, entry and exit, and whether trade expands genuine availability or merely substitutes nearly identical labels.

## Variety versus quality as separate welfare channels

The availability of nine mediocre products does not necessarily compensate for the loss of one highly valued product. The symmetric CES calculation treats new varieties as having the same functional status as existing ones and assumes their distinctness enters preferences in a disciplined way. In realistic markets, consumers may value search convenience, safety, compatibility, availability or reliability more than adding another option to the shelf. An applied welfare analysis should therefore separately estimate new-variety gains, quality changes for continuing goods and the disappearance of old products. Failing to separate these channels can assign the same gain twice, or mistake a price-index normalization for an actual observed improvement.

## Counterexamples and measurement challenges

A software ecosystem with mutually incompatible formats may impose switching and coordination costs when the number of variants rises; a common standard can deliver higher welfare than excessive fragmentation. If a seller changes packaging names without changing contents, a product scanner may record an increase in variety that provides virtually no consumer benefit. Search fatigue and cognitive load can make huge menus less useful. In intermediate-input markets, new component types may be valuable only when manufacturing processes can use them.

Empirical research can combine barcode-level data, actual consumer switching, product entry and exit, quality adjustments and product-level price elasticities. Standard price indexes can miss changes in the available choice set or treat obsolete goods inappropriately. Identification of preference parameters requires separating price shifts from endogenous quality improvements and promotional placement. Aggregate household benefits can conceal that low-income consumers, rural residents and buyers with specific accessibility needs face different effective choice sets.

## Research links and attribution

- [Dixit and Stiglitz (1977), *Monopolistic Competition and Optimum Product Diversity*](https://ideas.repec.org/a/aea/aecrev/v67y1977i3p297-308.html): differentiated-products equilibrium and welfare tradeoffs.
- [Krugman (1979), *Increasing Returns, Monopolistic Competition, and International Trade*](https://doi.org/10.1016/0022-1996(79)90017-5): trade and differentiated-variety access.
- [Krugman (1980), *Scale Economies, Product Differentiation, and the Pattern of Trade*](https://ideas.repec.org/a/aea/aecrev/v70y1980i5p950-59.html): new-trade-theory extensions.

The [2008 Nobel chapter](../chapters/2008.md) connects these ideas to research on international trade. For the complete pricing mechanism, consult [monopolistic competition](monopolistic-competition.md), [CES preferences](ces-preferences.md), [CES price index](ces-price-index.md), and [intra-industry trade](intra-industry-trade.md).

## Assessment, with solutions

**Exercise 1.** For $\sigma=3$, $p=6$ and $n=9$, find $P$. **Solution:** $P=6/\sqrt9=2$.

**Exercise 2.** With fixed total physical quantity $Q$, $\sigma=3$ and four identical varieties, express $C$. **Solution:** $C=Q\sqrt4=2Q$ in this normalized CES aggregator.

**Exercise 3.** Would splitting one identical product into five barcode labels necessarily create these model-based gains? **Solution:** no. The CES varieties represent economically differentiated options; a change in metadata without meaningful substitution or preference changes is not the modeled increase in variety.

## Editorial boundary

The examples are hypothetical CES exercises and **not peer-reviewed**. The aggregator's implications are conditional on symmetric preferences and proper normalization; no empirical welfare magnitude is claimed. Original-paper proofs and applied price-index methods need further scholarly checking.
