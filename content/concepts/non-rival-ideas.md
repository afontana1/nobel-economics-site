---
slug: non-rival-ideas
title: "Non-rival ideas, access rights and increasing returns"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Non-rival ideas, access rights and increasing returns

## What non-rivalry does and does not mean

An **idea is non-rival** when one agent's use does not ordinarily reduce the informational content available for simultaneous use by another. Once a design has been discovered, several workshops can apply the same underlying instruction without consuming that instruction. This is distinct from the **excludability** of an idea: a patent, contract, secret, or digital access control can prevent some people from making use of otherwise non-rival information. And it is distinct from costless *implementation*: each user may need a skilled worker, a licensed component, or expensive equipment.

Non-rivalry helps explain why discovering an idea once can create benefits at large scale. It also makes standard perfectly competitive pricing problematic when producing the first copy requires a substantial fixed cost but an additional user's informational access costs little. Knowledge is not uniformly non-rival in practice: face-to-face expertise, specialist attention, and tacit organizational capabilities can be congested or difficult to replicate. The claim applies to the informational blueprint, not every complement needed to act on it.

## Origin and research lineage

Romer (1990) places non-rival, partially excludable designs within an endogenous-growth model featuring imperfect competition and research incentives. Earlier public-goods reasoning distinguishes non-rival consumption from non-excludable access; modern growth theory uses that distinction to analyze innovation funding. The [2018 Nobel research chapter](../chapters/2018.md) develops the growth connection. For the variety mechanism, see [expanding-variety technology](expanding-variety-technology.md); for benefits that innovators retain, see [research appropriability](research-appropriability.md).

The popular statement that 'ideas are free' is misleading. The marginal reproduction cost may be low while discovering, validating, translating, distributing, and applying an idea require substantial resources. Some knowledge is rival through exclusive access to scarce lab facilities, data, or expert time even if its abstract content is not.

## A simple research-cost and access model

Suppose one design costs $F>0$ to discover, each of $N$ prospective users values access at $v_i$, and each incurs a real application cost $c_i$. Ignore congestion and assume using the information by one person does not affect other users. If the design exists, total net user benefit is

$$
 B(N)=\sum_{i=1}^{N}\max\{v_i-c_i,0\}.
$$

Under a planner benchmark with no distributional weights or external damages, creating the design is worthwhile if $B(N)\geq F$. Following creation, an additional user's efficient adoption condition is $v_i\geq c_i$, rather than $v_i\geq c_i+p$ for a royalty $p$. The royalty is a transfer between licensee and rights-holder but can deter an otherwise valuable use. Conversely, requiring free distribution ex post may leave insufficient expected revenue to cover $F$ ex ante.

With identical users and $c_i=c$, the average real cost of research plus implementation per adopter is

$$
 AC(N)=\frac{F+Nc}{N}=\frac{F}{N}+c.
$$

For a fixed design, that average declines as more users adopt. This is an economy of scale from spreading a **non-rival fixed input**; it does not show that every industry has increasing returns or that output is costless to expand. Scarce labor, machines, networks, and regulatory compliance remain rival.

## Solved example 1: sharing an idea

A design costs $F=120$ to discover, and each adopter's implementation costs 3. With four adopters, average real cost is $120/4+3=33$ per adopter. With twenty adopters it is $120/20+3=9$. Nothing about the blueprint has been used up; the initial fixed expense is shared across a larger set of deployments. If each user obtains value 15, four adoptions yield $4(15-3)-120=-72$ in aggregate net surplus, whereas twenty yield $20(15-3)-120=120$. The extra adoptions change whether producing the idea is collectively worthwhile.

## Solved example 2: access pricing and lost uses

Assume a design already exists and has two possible adopters. One values it at 14, the other at 7; each requires real implementation cost 2. Efficient ex-post adoption yields $(14-2)+(7-2)=17$ in combined surplus. A uniform royalty of 8 permits only the high-value adopter, giving real combined surplus 12. The omitted low-value user's $7-2=5$ is lost, even though the royalty itself is mainly a transfer. A rights-holder may nevertheless need royalties to recover the earlier fixed research cost. This is the central *dynamic* policy tradeoff, not a proof that patents should always be abolished.

## Counterexample: the software is non-rival, the server is not

Many users can read the same algorithm without reducing one another's access to its mathematical instructions. But if the algorithm requires scarce computing capacity, the service can suffer congestion as simultaneous use increases. Real marginal cost may rise sharply. A free-access rule designed for a costless blueprint does not imply that cloud computation should be priced at zero. Likewise, medical knowledge can be non-rival while doses of a manufactured treatment are rival goods. Conflating the two leads to false policy conclusions.

A second limit concerns institutional openness. Suppose the design is kept as a trade secret and cannot be reverse-engineered. Legal excludability may be low, yet effective exclusion remains strong. The diffusion of knowledge depends on access, codification, worker skills, language, and trust, not only the legal patent term.

## Empirical research and policy assessment

Empirical work can compare innovation and adoption around changes in licensing conditions or intellectual-property protection. But firms that license freely may differ in product quality and business model; a simple comparison is not causal. Randomized access to a limited educational or software resource may identify adoption effects in a narrow setting, while researcher productivity and spillovers require longer follow-up. Useful outcomes include diffusion speed, new entrants, incremental improvements, consumer welfare, follow-on research, and funding of new designs.

Patent protection, open-source cooperation, public research grants, advance market commitments, prizes, and procurement can each address some portion of the fixed-cost problem. None is universally optimal. Strong exclusion may increase research investment but delay use and cumulative innovation; weak exclusion may accelerate dissemination yet undermine incentives to develop expensive designs. The relevant institutional question is how to finance discovery while preserving socially useful diffusion, with attention to who pays and who gains.

## Sources and claim boundaries

- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): non-rival, partially excludable technology and the resulting imperfect-competition growth framework.
- [Jones (1995), *R&D-Based Models of Economic Growth*](https://doi.org/10.1086/262002): long-run idea production and a limitation of first-generation growth-model scale predictions.
- [Nordhaus (2004), *Schumpeterian Profits in the American Economy*](https://www.nber.org/papers/w10433): measurement of private innovation rents relative to wider benefits; not an estimate of the preceding toy examples.

## Assessment with solutions

**Exercise 1.** Let $F=90$ and $c=1$. Find average real cost with 10 and 30 adopters. **Solution:** $90/10+1=10$ and $90/30+1=4$, respectively.

**Exercise 2.** Five identical users value an idea at 20 each and pay implementation cost 4. Can creating it at a real cost of 70 raise aggregate surplus? **Solution:** $5(20-4)-70=10>0$, so yes in the stated no-externality benchmark.

**Exercise 3.** Does non-rivalry imply non-excludability? **Solution:** no. Patent enforcement, secrecy, contracts, and technical access controls can limit access to an idea that many users could apply concurrently.

## Editorial provenance

This is an **unreviewed teaching article** with original synthetic calculations. The stylized welfare model assumes independently valued uses and no distributional weights; it is not a jurisdiction-specific recommendation about intellectual-property law.
