---
slug: directed-technical-change
title: "Directed technical change: market size, prices and innovation incentives"
status: substantive-first-pass-unreviewed
revision: v5.0
related_prize_years: [2018, 2025]
---

# Directed technical change: market size, prices and innovation incentives

## Definition and competing forces

**Directed technical change** means that innovation is not only a choice of *how much* to invent but also a choice of *which technologies or factor types* to improve. Research may favor skilled workers, unskilled workers, clean energy, fossil-intensive production, capital, or scarce natural resources depending on expected profits. An innovation can change relative productivity and therefore relative wages, input demand, emissions or market structure. Observing biased innovation does not by itself show it is socially optimal or intentionally designed by policymakers.

Acemoglu (2002) emphasizes two forces: a **price effect**, because scarce factors can command high prices, and a **market-size effect**, because abundant factors may offer more applications and sales. Their balance depends on substitution elasticities, demand structure and the ability of inventors to appropriate returns. Subsequent work with Aghion, Bursztyn and Hemous develops clean versus dirty innovation under environmental externalities. The [2018 Nobel chapter](../chapters/2018.md) gives related intellectual context; the directed-innovation results are separate research contributions. See [clean-innovation spillovers](clean-innovation-spillovers.md), [research appropriability](research-appropriability.md), and skill-biased technical change.

## A deliberately simple research-allocation problem

Let an economy have two research directions, $1$ and $2$. The private value of productivity improvements from effort $r_i$ in direction $i$ is $V_i(r_i)=a_i r_i-\tfrac12 b_i r_i^2$, where $a_i>0$, $b_i>0$, and the laboratory has a fixed research labor budget $R$. The firm chooses $r_1+r_2=R$ with $r_i\geq0$. When both directions receive research, a Lagrange multiplier $\mu$ gives

$$
 a_1-b_1r_1=\mu,
 \qquad a_2-b_2r_2=\mu.
$$

This equalization of marginal *private* research value is a useful allocation benchmark, not Acemoglu's complete equilibrium structure. Market size, input prices and intellectual-property rights are all embedded in the reduced-form $a_i$. To connect the toy model to factor prices, write an illustrative $a_i=p_i m_i s_i$, where $p_i$ is a sales-price or factor-reward term, $m_i$ is the market scale, and $s_i$ is the expected productivity of research in that direction. Increasing $m_i$ or $p_i$ raises its private reward, but the equilibrium responses of prices and quantities require a general-equilibrium model.

## Solved example 1: reallocating a fixed research team

Assume $R=10$, $a_1=16$, $a_2=12$, $b_1=b_2=2$. Equate marginal values: $16-2r_1=12-2r_2$, so $r_1-r_2=2$. Together with $r_1+r_2=10$, this gives $r_1=6$, $r_2=4$, and common marginal value $4$. Direction 1 receives more effort because its marginal private payoff starts higher. This cannot identify whether the reason is a higher market size or a higher price without additional information.

## Solved example 2: a clean-technology research credit

Now suppose direction 2 is clean innovation, and an external social benefit justifies an illustrative extra research value of 4 per unit in that direction. In the benchmark social objective the marginal condition becomes $16-2r_1=16-2r_2$, giving $r_1=r_2=5$. A per-unit credit of 4 can produce that allocation if it is paid on actual marginal effort and no other distortions exist. Whether the social benefit is really 4, whether public funding is costly, and whether clean innovation displaces or complements other innovation must be independently established.

## The substitution elasticity and general-equilibrium caveat

A common illustrative final-goods aggregator combines two factor-augmenting inputs $A_1X_1$ and $A_2X_2$ with substitution elasticity $\sigma>0$:

$$
Y=\left[(A_1X_1)^{\frac{\sigma-1}{\sigma}}+(A_2X_2)^{\frac{\sigma-1}{\sigma}}\right]^{\frac{\sigma}{\sigma-1}},\quad \sigma\ne1.
$$

The relative marginal product of factor 1 to factor 2 is proportional to $\big(A_1X_1/(A_2X_2)\big)^{-1/\sigma}(A_1/A_2)$ under competitive factor pricing. It would be incorrect to conclude that a larger relative supply necessarily lowers factor 1's relative reward after firms can change the direction of innovation. Innovation responds over time and can shift $A_1/A_2$. The resulting equilibrium comparative statics depend on how research profitability responds to scale and prices.

In the Cobb–Douglas limit as $\sigma\to1$, factor shares follow a particular restriction. With very low substitutability, improving one input may be valuable largely because the inputs are complements. With high substitutability, improving a sufficiently abundant input can attract more directed innovation and reinforce its advantage. One should not extrapolate a single model's elasticity without credible factor-demand and research evidence.

## Counterexample and transition frictions

Suppose a government raises the subsidy to research classified as clean, but the classification rewards incremental patents unrelated to deployment. Firms may rename existing projects or create low-value filings while scarce engineers leave higher-value research. Total useful innovation can fall despite an increase in subsidized patent applications. Equally, an economy may have abundant low-skill labor but weak purchasing power and poor institutions, so the number of potential users does not translate into a profitable market size. Market-size effects require effective demand, contracting and access, not just population counts.

Direction also has distributional consequences. Skill-complementary technologies can raise some wages and displace routine tasks, while clean innovation may create jobs in new locations and reduce employment in fossil-oriented areas. Evaluating aggregate productivity alone obscures these changes. Adjustment and retraining policies are separate instruments with their own evidence requirements.

## Empirical methods and policy interpretation

Researchers can study inventor transitions between technical classes, patent citation networks, factor shares, innovation quality and firm-level product demand around policy changes. Energy price shocks, subsidies or tax incentives can alter expected returns to research, but policy adoption may follow industry lobbying or anticipated scientific discoveries. A credible design needs pre-trend analysis, outcomes beyond patent counts, and attention to spillovers across jurisdictions and industries. Market-size and price effects can be observationally similar if only aggregate innovation spending is available.

The core policy lesson is modest: innovation pathways are partly incentive-responsive and may therefore be influenced by taxes, standards, procurement, intellectual property and public science. The welfare-optimal direction cannot be deduced from today's private profits alone when climate damages, knowledge spillovers and distributional impacts are excluded from those profits.

## Source-to-claim ledger

- [Acemoglu (2002), *Directed Technical Change*](https://doi.org/10.1111/1467-937X.00226): price and market-size effects with factor-biased innovation.
- [Acemoglu et al. (2012), *The Environment and Directed Technical Change*](https://doi.org/10.1257/aer.102.1.131): application to clean and dirty technologies and conditional policy paths.
- [Romer (1990), *Endogenous Technological Change*](https://www.nber.org/papers/w3210): research incentives in an earlier model of non-rival designs.

## Assessment with solutions

**Exercise 1.** With $R=8$, marginal research values $12-r_1$ and $8-r_2$, allocate the budget. **Solution:** equating values gives $r_1-r_2=4$ and adding gives $r_1=6$, $r_2=2$.

**Exercise 2.** If direction 2 in that problem receives a social marginal benefit of 2, find the social allocation. **Solution:** $12-r_1=10-r_2$, so $r_1-r_2=2$; with total 8, $r_1=5$, $r_2=3$.

**Exercise 3.** Can an increase in the number of workers of a type establish the direction of future inventions? **Solution:** no; wages, demand, substitution, inventability, market power and appropriability influence expected research returns.

## Editorial provenance

This is an **unreviewed teaching manuscript**. The quadratic research problem and its subsidies are constructed for exposition, not direct derivations or empirical calibrations of the cited published general-equilibrium models.
