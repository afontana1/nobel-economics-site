---
slug: stock-of-knowledge
title: "Stock of knowledge: accumulation, depreciation, and measurement"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Stock of knowledge: accumulation, depreciation, and measurement

## Definition and the economic object

A **stock of knowledge** is a state variable that summarizes the usable ideas available for producing goods, organizing activity, or discovering further ideas. It is not a warehouse of physical machines and is not necessarily equal to a patent count. In growth models, knowledge may include blueprints, software, scientific principles, production routines, and organizational know-how. The distinction matters because a design can be used repeatedly while a machine wears out through operation. The effective stock depends on whether prospective users can understand, access, adapt, and deploy that design.

Knowledge can be *non-rival in use* while access remains limited by intellectual property, secrecy, technical skills, or complementary capital. Some knowledge is tacit, geographically localized, or embedded in people. Consequently, a single scalar $A_t$ is a purposeful abstraction, not an directly observable national inventory. Even when an idea does not physically depreciate, it can lose economic relevance as products, regulations, or production methods change.

## Research lineage and neighboring concepts

Romer's 1990 endogenous-technology model puts intentional research and non-rival designs at the heart of growth; Jones's 1995 R&D model revises the long-run growth implications when idea production has diminishing returns to the existing stock. Aghion and Howitt's 1992 creative-destruction framework emphasizes improvements that displace older designs. These are distinct mechanisms, not interchangeable statements that patents automatically create growth. The [2018 Nobel chapter](../chapters/2018.md) connects innovation to long-run growth, while the [2025 chapter](../chapters/2025.md) provides further research context.

Compare [non-rival ideas](non-rival-ideas.md), [research appropriability](research-appropriability.md), [quality-step growth](quality-step-growth.md), and [semi-endogenous growth](semi-endogenous-growth.md). A rising stock can coexist with poor diffusion or stagnant measured productivity if implementation is costly.

## A transparent accumulation equation

Let $A(t)>0$ denote an index of economically useful ideas, $L_A(t)$ researchers measured in consistent efficiency units, $\chi>0$ research productivity, and $\lambda>0$ the elasticity of gross discovery with respect to researcher input. Let $\phi$ summarize how prior ideas influence discovery; $\delta_A\geq0$ measures effective obsolescence. A deliberately simplified law of motion is

$$
\dot A(t)=\chi L_A(t)^\lambda A(t)^\phi-\delta_A A(t).
$$

The gross flow of designs is $\chi L_A^\lambda A^\phi$. The net change subtracts an assumed loss of usable knowledge; that subtraction is not an assertion that books vanish at an exponential rate. Divide through by $A$ to obtain

$$
 g_A\equiv\frac{\dot A}{A}=\chi L_A^\lambda A^{\phi-1}-\delta_A.
$$

Thus a large knowledge stock does not necessarily produce fast *percentage* growth. If $\phi<1$ and researcher input stays fixed, the contribution $A^{\phi-1}$ diminishes as $A$ rises. If $\phi=1$ and researchers are constant, the model instead predicts constant proportional gross discovery before obsolescence. Neither relation is a theorem about the actual innovation sector: the values of the parameters require evidence.

An alternative discrete inventory equation is $A_{t+1}=(1-\delta_A)A_t+I_t$, with $I_t$ new usable designs. This resembles capital accounting, but it obscures differences in idea quality, overlap between inventions, and the timing of diffusion. One design may replace another rather than add an independent unit.

## Solved example 1: exponential expansion

Suppose an illustrative useful-knowledge index starts at $A_0=100$ and its **net** proportional growth rate is constant at 4% per year. Under continuous compounding, $A(10)=100e^{0.04\times10}\approx149.18$. After ten years the index is approximately 49.18% higher. It would be wrong to call that 49.18 additional patents or 49.18% higher GDP: the unit and production mapping have not been established. Under *discrete* annual growth at 4%, the result would be $100(1.04)^{10}\approx148.02$, a small difference caused by the timing convention.

## Solved example 2: obsolescence offsets research

Let $A=200$, $L_A=25$, $\chi=0.4$, $\lambda=1$, $\phi=0$, and $\delta_A=0.02$. Gross discovery is $0.4\times25=10$ units per year, and effective losses are $0.02\times200=4$. Net accumulation is $\dot A=6$, so the contemporaneous growth rate is $6/200=3\%$. If the same research team operated at $A=400$ with these parameters, net creation would be $10-8=2$ and percentage growth $0.5\%$. This example exhibits dilution of a fixed research flow, not a forecast.

## Counterexample: more recorded ideas, less effective know-how

Imagine a statistical system counts each newly filed patent as one idea. A firm changes its filing strategy and divides a single invention into five related applications. The *recorded* patent stock rises much faster, while the number of distinct production techniques may be unchanged. Alternatively, knowledge may be plentiful yet inaccessible to a firm lacking engineers or reliable electricity. Neither patent counts nor a formula for $A$ alone proves that growth has occurred. Researchers often examine citations, renewals, novelty, licensing, scientific publications, adoption, and output; every indicator has selection and measurement problems.

A second failure case concerns obsolescence: if all technologies are treated as independent additions, the inventory will overstate useful capacity when a new process makes older designs commercially irrelevant. A quality-adjusted stock needs an explicit aggregation rule; there is no universal one. Knowledge diffusion can also cross borders while patent ownership remains concentrated in a few jurisdictions, so a national measure may confuse inventorship, use, and legal control.

## Evidence, identification, and public policy

Empirical studies of R&D and growth must distinguish **inventing**, **diffusing**, and **using** ideas. Patent citations can proxy technological relatedness, but legal rules and citation practices change. Research spending responds endogenously to expectations of profitable growth, so an observed positive correlation between spending and patents need not identify a causal research effect. Firm-level tax incentives, researcher mobility, scientific breakthroughs, and patent expirations are possible sources of variation, although spillovers can violate standard stable-treatment assumptions.

Policy affects the private rewards to creating and sharing knowledge. Patents may improve incentives to pay an upfront fixed cost while raising access prices. Public science can increase access but may be poorly targeted. Research subsidies can raise activity yet also displace private work or bid up researcher wages. The distributional consequences depend on which organizations own rights, which workers can use new techniques, and whether innovation substitutes for existing tasks. A policy assessment should estimate additional useful knowledge and welfare, not simply additional patent filings.

## Source-to-claim map

- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): intentional innovation, non-rival designs, and market structure in a research-based growth framework.
- [Jones (1995), *R&D-Based Models of Economic Growth*](https://doi.org/10.1086/262002): diminishing returns to knowledge in a semi-endogenous model and the scale-effects critique.
- [Aghion and Howitt (1992), *A Model of Growth Through Creative Destruction*](https://www.nber.org/papers/w3223): replacement and obsolescence mechanisms in innovation-led growth.

The particular depreciation term and numerical values above are **teaching assumptions**, not equations estimated from those studies.

## Exercises with solutions

**Exercise 1.** If $A_0=80$ grows continuously at 5% for four years, find $A(4)$. **Solution:** $80e^{0.20}\approx97.71$; the accumulated increase is approximately 17.71 index units.

**Exercise 2.** If $A=100$, gross discovery equals 8 units/year, and effective obsolescence equals 3, what is $g_A$? **Solution:** $\dot A=8-3=5$ and $g_A=5/100=5\%$ per year at that instant.

**Exercise 3.** Why might more university publications fail to raise a firm's measured output? **Solution:** output may require costly adaptation, complementary skills, capital, access rights, time to diffuse, or quality improvements that conventional output statistics miss. The publication count does not measure those frictions.

## Editorial provenance

This is an **unreviewed teaching manuscript**. All examples and parameter values are invented; the accumulation law is a pedagogic synthesis. It is not a calibrated national knowledge stock, proof of a causal policy effect, or independent verification of original research.
