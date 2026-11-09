---
slug: resource-stock-dynamics
title: "Resource stock dynamics: extraction, scarcity rents and renewability"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2009, 2018]
---

# Resource stock dynamics: extraction, scarcity rents and renewability

**Definition.** Resource-stock dynamics describe how extraction, natural replenishment, investment and decay change economically valuable stocks over time. The economic problem depends on whether a resource is nonrenewable (finite exhaustible reserves), renewable (fisheries, forests, groundwater with replenishment), recyclable, or durable but degradable. The distinction matters for scarcity rents and sustainable use. A simple time-path formula is not a substitute for geology, ecology, discovery or institutions. See [common-pool resources](common-pool-resources.md) and [the 2009 Nobel chapter](../chapters/2009.md).

## 1. Exhaustible stocks and intertemporal opportunity cost

For an exhaustible deposit with remaining stock $S_t$, no discovery, and extraction $q_t\ge0$, accounting is $S_{t+1}=S_t-q_t$ and $\sum_t q_t\le S_0$. Extracting one unit today removes an opportunity to extract it later. Under perfect foresight, competitive resource ownership, a constant market interest rate $r$, zero extraction costs and no stock effects, the in-situ scarcity rent obeys a Hotelling-style rule:

$$
\dot\lambda_t=r\lambda_t,\qquad \lambda_t=\lambda_0e^{rt}.
$$

With constant marginal extraction cost $c$, competitive price is $p_t=c+\lambda_t$ in this idealized setting. It is the *net price* or scarcity rent that grows at the interest rate, not generally the observed gross commodity price. Varying marginal costs, exploration, technological change, taxes, uncertainty, market power, backstop substitutes and environmental damages all change this relation. A rise in market price does not by itself demonstrate the Hotelling rule.

## 2. Numerical Hotelling experiment

In an invented continuous-time problem, take constant extraction cost $c=20$, initial scarcity rent $\lambda_0=10$, and interest rate 5% a year. The initial gross price is 30. After ten years, the net rent is $10e^{.05(10)}\approx16.49$ and the gross price is about 36.49, *if* all restrictive Hotelling assumptions continue to hold. One should not multiply the whole gross price 30 by $e^{.5}$; that would improperly treat extraction costs as scarcity rent. Also, this path does not alone determine how many units are extracted each year. For a quantity schedule, one needs demand, the initial stock, a transversality condition and potentially a terminal backstop price.

If demand has a choke price or a substitute becomes available at a particular cost, resource extraction can cease before every physical unit is extracted. 'Exhausted' can mean economically uneconomic rather than geologically absent. Future technology can also change the size of economically recoverable reserves. Reserve accounting therefore has different meanings from measured total physical resource abundance.

## 3. Renewable resources and biological constraints

For a renewable stock with net growth $G(S_t)$ and harvest $h_t$, the physical law is

$$
S_{t+1}=S_t+G(S_t)-h_t.
$$

An often-used textbook growth curve is $G(S)=rS(1-S/K)$, with intrinsic regeneration rate $r$ and carrying capacity $K$. Its maximum annual regeneration is $rK/4$ at stock $K/2$, but a profit-maximizing managed fishery can optimally maintain a different stock depending on prices, harvesting costs and discounting. If harvesting becomes cheaper when stock is abundant, conserving a larger stock may lower future cost and support an economic optimum above the maximum-sustainable-yield biomass.

In a synthetic numerical fishery, let $K=120$, $r=.1$, $S=60$. Growth is $.1(60)(.5)=3$. Harvest of 4 lowers the next stock to 59; harvest of 2 raises it to 61. Repeating the same harvest indefinitely requires recomputing regeneration at the new stock, not assuming three new fish are added at every possible stock. Below a critical biomass threshold, more complex ecological models can exhibit Allee effects or regime shifts that do not appear in the logistic equation.

## 4. Shadow values and optimal control

A social planner trading current catch against future stocks may write current net benefit $\pi(h,S)$ and a discounted continuation value $V(S')$. For discrete time, the interior current harvest choice satisfies $\pi_h(h_t,S_t)=\beta V_S(S_{t+1})$ when $S_{t+1}=S_t+G(S_t)-h_t$. The right-hand side is the marginal future value of leaving a unit in the stock. If extraction damages others through habitat loss or water contamination, the condition must also include marginal external harm. If the planner accounts for ecosystem value of the standing stock, it belongs in the flow benefit and the value derivative.

A privately competitive open-access extractor may ignore the effect on the shared future stock, so a governance institution, quota or tax is needed to address the wedge. Yet simply assigning a price to harvest does not guarantee biodiversity conservation if the damage function omits ecosystem thresholds. The [common-pool resources](common-pool-resources.md) article details how access rules and enforcement can alter strategic behavior.

## 5. Climate, energy and technological substitution

Fossil fuels are simultaneously exhaustible resources and sources of greenhouse-gas externalities. A carbon price changes the net return from extraction; the timing response depends on market expectations and can sometimes accelerate extraction before a future tax becomes effective. This 'green paradox' possibility is a conditional strategic response, not a universal prediction that future climate policy raises current emissions. In global energy markets, leakage, new reserves and clean substitutes complicate comparative statics.

Technological learning can lower the cost of replacing fossil energy and shift the demand for the resource, changing optimal extraction paths. Resource-rich countries may depend on extraction revenues for public budgets, so transitions have distributional and fiscal consequences. Carbon-cycle dynamics and underground stock dynamics should never be combined as if they were the same stock: extracting fossil carbon reduces underground reserves while releasing emissions that may increase the atmospheric burden.

## 6. Exercises and common errors

**A.** In the Hotelling toy case, what is net scarcity rent after one year at 5% continuously compounded? **Solution:** $10e^{.05}\approx10.5127$, so gross price with constant cost 20 is 30.5127.

**B.** In the fishery, if $S=60$ and annual harvest is 3, what is $S'$? **Solution:** $S'=60+3-3=60$. This is biological stock balance, not proof of optimal governance or welfare.

**C.** Oil's market price unexpectedly falls even though reserves are limited. Has the scarcity theorem been disproved? **Solution:** no. The theorem assumes a fixed perfect-foresight economic environment; shocks to demand, technology or future expectations can shift the entire rent path.

## 7. Primary sources and limits

[Hotelling (1931)](https://doi.org/10.1086/254195) analyzes exhaustible resource scarcity, with the rent-growth principle under restrictive assumptions. [Ostrom (1990)](https://www.cambridge.org/core/books/governing-the-commons/7AB7AE11BADA84409C34815CC288CD79) examines self-governed resource institutions, while [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) values climate damages through a different atmospheric stock. The numerical examples are invented. Full optimal control proofs, biological calibration, reserve data and resource-policy incidence still require independent verification; see [climate damage functions](climate-damage-functions.md) for a separate stock-to-welfare pathway.

## 8. Scarcity, risk and environmental constraints

The scarcity rent is the opportunity cost of using one unit of an exhaustible deposit now rather than leaving it for an alternative future use. In uncertain energy markets, a no-arbitrage condition for the rent generally includes risk adjustment and expectations rather than a deterministic equality to the safe interest rate. New discoveries can change the stock constraint, and extraction investment may take years. Extraction taxes, sovereign ownership, royalties and environmental regulation also introduce wedges between market price and marginal physical extraction cost.

In a renewable resource, the ecological regeneration equation is only part of the state system. Harvest effort, pollution, habitat quality, population age structure, migration and climate conditions can alter growth and catchability. Maximizing sustainable biological yield may sacrifice substantial economic value if harvest costs are high at low stocks; maintaining larger stocks can yield greater long-run profits with fewer fishing days. The optimal *economically managed* stock need not coincide with $K/2$. Moreover, fishers can harvest below an aggregate quota while degrading habitats or catching vulnerable species. Economic policy design must therefore state both the stock objective and ecological constraints.

Cumulative fossil-fuel extraction is not identical to cumulative atmospheric emissions if carbon capture, sequestration or leakage occurs. Environmental modeling needs separate state equations for underground resources and the atmosphere, with mass-balance checks across the two systems.
