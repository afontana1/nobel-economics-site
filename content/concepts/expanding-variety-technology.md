---
slug: expanding-variety-technology
title: "Expanding-variety technology and the productivity of designs"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Expanding-variety technology and the productivity of designs

## Definition, intuition and research distinction

An **expanding-variety technology** allows producers to combine an increasing range of distinct specialized intermediate inputs. A new design contributes not simply by enlarging the physical quantity of machines but by enabling an additional productive use or specialization. Diminishing returns to any *one* input variety make diversification valuable. This mechanism is associated with Romer's endogenous-technology framework; it differs from **quality-ladder** models in which an improved variety replaces an inferior predecessor.

Compare the role of [non-rival ideas](non-rival-ideas.md). The variety index is not literally a count of patent documents or stock-keeping units. A new design can be redundant, infringe an existing right, require a costly adoption process, or fail to increase useful production possibilities. Expanding-variety models abstract from those difficulties to isolate the economic importance of diverse non-rival blueprints. The [2018 Nobel chapter](../chapters/2018.md) develops the growth setting, and [quality-step growth](quality-step-growth.md) examines the alternative vertical-innovation mechanism.

## Production assumptions and derivation

Let $L>0$ denote effective labor, let $A>0$ index the measure of available intermediate varieties, and let $x_i\geq0$ denote the physical quantity of variety $i$. Assume $0<\alpha<1$ and a continuous set of varieties. Define final output by the pedagogic technology

$$
Y=L^{1-\alpha}\int_0^A x_i^\alpha\,di,
\qquad \int_0^A x_i\,di=K.
$$

Here $K$ is an aggregate resource budget for intermediate inputs: one unit of each $x_i$ costs one unit of this budget. Assume every variety enters symmetrically, has the same marginal input price, and can be supplied in fractional quantities. Because $x^\alpha$ is concave, equal allocation maximizes the integral for a fixed $K$; in the symmetric allocation $x_i=K/A$. Substitute directly:

$$
Y=L^{1-\alpha}A\left(\frac{K}{A}\right)^\alpha
=L^{1-\alpha}K^\alpha A^{1-\alpha}.
$$

Holding $K$ and $L$ constant, output rises with the number of useful varieties. The elasticity $\partial\ln Y/\partial\ln A=1-\alpha$ follows *only* from this symmetric production specification, not from a general fact about innovation. At a fixed $A$, the exponents on $L$ and $K$ sum to one, yielding constant returns to scale in these rival inputs. When creation of new designs is itself a productive activity with fixed costs, accounting for $A$ can create increasing returns across the entire economy.

The marginal contribution of an additional design under the symmetric benchmark is

$$
\frac{\partial Y}{\partial A}=(1-\alpha)\frac{Y}{A}.
$$

This is a *social production derivative*, not an equilibrium patent royalty. Private inventors may appropriate only some of its value, and monopolistic suppliers can restrict quantities or charge markups. To produce endogenous growth, the model must explain how expected profits and research resources determine the law of motion for $A$.

## Solved example 1: four varieties instead of one

Choose $\alpha=1/2$, $L=100$ and $K=100$. With one variety, $Y=\sqrt{100}\sqrt{100}\sqrt{1}=100$. With four equally used varieties, each uses $x_i=25$ units, and output becomes $10\times4\times\sqrt{25}=200$. Using the closed-form expression, $10\times\sqrt{100}\times\sqrt{4}=200$ confirms the result. This doubling does **not** require doubling total physical intermediates: it arises from the specified gains to specialization. Actual production may have setup costs that overwhelm such gains for small markets.

## Solved example 2: factor contributions and a variety target

Continue with $\alpha=1/2$ and $L=100$ but set $K=81$. At $A=4$, output is $\sqrt{100}\sqrt{81}\sqrt{4}=180$. At $A=9$, output is $10\times9\times3=270$, a 50% increase with the rival input budget unchanged. To reach an output target of 360 at the same $L,K$, solve $90\sqrt A=360$, giving $\sqrt A=4$ and $A=16$. This is an algebraic implication of the benchmark, not a prediction about how many inventions a factory needs.

## Failure case: a useless or costly additional variety

Suppose a nominally new product is mechanically identical to an existing tool and requires separate technician training of 80 real resource units. Counting it as an independent $i$ in the integral assumes independent productive contribution and ignores fixed training costs. If the actual new variety offers no extra services, holding $K,L$ constant will not raise output, and the predicted gain is spurious. Similarly, if each intermediate requires a minimum feasible batch, a producer may be unable to split $K$ equally across thousands of designs. Input indivisibilities, compatibility standards, adverse network effects, patent thickets, and product-market power all alter the benchmark.

Another boundary concerns scale and demand. Even if more varieties are technically productive, the expected sales of a niche design may not cover the initial R&D outlay. Open international markets can enlarge potential sales, but trade costs, competition, and licensing restrictions may limit access. The statement that trade raises growth in a particular model is conditional on these mechanisms and should not be treated as an unconditional empirical law.

## The role of factor prices and research rents

A downstream producer's benefit from a new variety is not identical to the innovator's cash flow. If an upstream patent-holder charges a monopoly price, downstream use can fall below the technically efficient amount even when the variety adds genuine productive possibilities. The policymaker must therefore consider the extensive margin of new designs and the intensive margin of utilization together. The model's production derivative cannot determine either margin without specifying demand, input costs and ownership rights.

## Identification, evidence and institutional implications

To estimate the effect of variety, researchers might study input-level data, product introductions, supplier diversity and subsequent firm productivity. However, productive firms often purchase more varieties *because* they are growing, and newly measured product lines can reflect administrative reclassification. One needs a credible source of external variation in access to distinct inputs, transparent quality adjustments and an account of selection. Import liberalization or supply-chain shocks can help identify effects in a given setting but may also change prices, competitive pressure, or knowledge diffusion independently of variety.

Policy consequences depend on the difference between the social value of new designs and the private rewards generated by patents or other exclusion rights. Supporting research may correct knowledge spillovers, while excessive subsidies can reward trivial redesigns and create congestion in scarce research labor. A useful evaluation should measure quality-adjusted output and consumer benefits as well as the distribution of gains across innovators, incumbent suppliers, workers and downstream users.

## Source-to-claim map

- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): intentional creation of non-rival designs in a model with imperfectly competitive intermediate inputs.
- [Grossman and Helpman (1991), *Quality Ladders in the Theory of Growth*](https://doi.org/10.2307/2298044): contrast between quality-ladder and expanding-variety approaches.
- [Jones (1995), *R&D-Based Models of Economic Growth*](https://doi.org/10.1086/262002): scale-effects critique of early research-based growth models.

## Exercises with worked answers

**Exercise 1.** If $\alpha=1/2$, $L=36$, $K=64$, and $A=9$, compute output. **Solution:** $Y=6\times8\times3=144$.

**Exercise 2.** Under this example, what happens to output when $A$ rises by a factor of four with all rival inputs fixed? **Solution:** it rises by $4^{1/2}=2$, so output doubles.

**Exercise 3.** Why does a high count of product codes not establish the expansion-of-varieties effect? **Solution:** codes can be redundant, inputs can be low quality or incompatible, and more productive firms may endogenously choose a larger menu. The theoretical variable is *distinct useful designs*, not nominal labels.

## Editorial provenance

This **unreviewed teaching manuscript** presents a deliberately simplified symmetric variety aggregator. Calculations are synthetic; equilibrium patent prices, research labor allocation, and empirical causal effects require further modeling and verification.
