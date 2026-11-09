---
slug: research-entry-and-innovation-rents
title: "Research entry and innovation rents: hazards, free entry and growth"
status: substantive-first-pass-unreviewed
revision: v4.8
related_prize_years: [2018, 2025]
---

# Research entry and innovation rents: hazards, free entry and growth

## What an innovation rent means

An innovation rent is the temporary additional profit available to a firm that develops or controls a valuable new process, design or product before competitors offer an equivalent alternative. It may be created by legal exclusion, secrecy, a learning advantage, product differentiation or a valuable installed base. It is not the same as the total social value of the innovation: consumers may gain beyond what the inventor can charge, other researchers may learn from the discovery, and incumbent firms may lose profits when displaced.

Schumpeter's creative-destruction idea emphasizes competition between old and new technologies. Arrow's 1962 analysis identifies underappropriation and replacement effects. Romer (1990) models ideas as nonrival inputs with returns to research and expanding varieties. Aghion and Howitt (1992) formalize a quality-ladder process in which successful researchers replace incumbents. The compact hazard model below is a stand-alone teaching device; it should not be misrepresented as the authors' exact general-equilibrium system.

## Timing, assumptions and the value of leadership

Assume a current leader earns constant flow profit $\pi>0$ until a competing discovery displaces it. Future profits are discounted continuously at $r>0$ and displacement follows an exponential waiting time with hazard $\lambda\geq0$. Under independence and constant parameters, the expected value of leadership is

$$
V=\int_0^\infty \pi e^{-rt}\Pr(T>t)\,dt
=\int_0^\infty\pi e^{-(r+\lambda)t}\,dt
=\frac{\pi}{r+\lambda}.
$$

The survival probability is $\Pr(T>t)=e^{-\lambda t}$. A higher replacement hazard lowers the value of a leadership rent, holding flow profit fixed. That is a valuation identity for an assumed constant hazard, not evidence about the real duration of patents or firms.

Let industrywide research effort be $x\geq0$ and successful entrants arrive with hazard $\lambda=\kappa x$, where $\kappa>0$ measures research productivity. Assume each atomistic research entrant takes the aggregate hazard and payoff as given and faces unit flow research cost $c>0$. At an interior free-entry margin, the expected marginal prize from one unit of research is $\kappa V$ and must equal $c$:

$$
c=\frac{\kappa\pi}{r+\kappa x},\quad
x^*=\frac{\pi}{c}-\frac{r}{\kappa}.
$$

Economic effort is zero when this expression is negative. This reduced-form condition abstracts from resource constraints, researcher heterogeneity, simultaneous discoveries and patent races with discrete participants. Because the hazard itself depends on aggregate entry, equating private costs to a static prize while holding $\lambda$ fixed would miss the equilibrium feedback.

## Solved example 1: entry disciplines innovation rents

Let $\pi=10$, $c=20$, $r=0.05$, and $\kappa=0.2$ in compatible annualized units. Then $x^*=10/20-0.05/0.2=0.25$, and displacement hazard is $\lambda=0.2(0.25)=0.05$. The value of the leading firm's rent is $V=10/(0.05+0.05)=100$. A marginal research unit produces an expected prize $\kappa V=0.2(100)=20$, exactly its assumed cost. These are constructed quantities, not an estimate of a typical technology company or a repackaging of an original published numerical example.

## Solved example 2: stronger flow profits attract entrants

Raise the prospective leader's profit to $\pi=12$ with all else fixed. Then $x^*=12/20-0.25=0.35$, so $\lambda=0.07$ and $V=12/(0.05+0.07)=100$. Competition for the prize raises the aggregate displacement hazard until the marginal free-entry condition again equates $0.2V$ with 20. The interesting result that $V$ is unchanged follows from the restrictive *interior* entry equation, not from an empirical law. In a market with fixed research capacity, entry barriers or a few strategic laboratories, an increase in rents may instead raise leader value.

## A growth calculation and its limits

Suppose each successful discovery raises a quality index by factor $1.1$. With a constant Poisson arrival rate $\lambda=0.05$, the expected flow change in log quality is

$$
g=\lambda\log(1.1)=0.05\log(1.1)\approx0.004766.
$$

That equals about 0.477% annual expected *log quality growth* in this constructed process. It is not automatically measured GDP growth: the contribution of an improved product to expenditure, welfare or aggregate productivity depends on its sector share, intermediate inputs, quality measurement, adoption and resource costs. Innovation may also fail commercially or be protected by secrecy rather than a patent.

## Social versus private research effort

Three mechanisms separate private and socially desirable research. First, a successful discovery may create knowledge spillovers and consumer surplus that are not paid to its inventor, causing privately insufficient effort. Second, a new entrant can capture business from the old leader, a business-stealing gain that is partly redistributive rather than newly created surplus. Third, research teams can duplicate one another's costly attempts and compete in a patent race, dissipating resources. Combining these effects does not yield a universal sign of the R&D distortion. Public funds for research also have opportunity costs and uncertain targeting benefits.

An extended model would track scarce scientists and capital, the opportunity cost of research relative to production, heterogeneous discovery probabilities, intellectual-property breadth and licensing, cumulative innovation and possible multiple technologies. A policy that strengthens patents might increase the expected private prize but also restrict later use of knowledge. Conversely, weak enforceability could expand dissemination while discouraging risky development. The balance is empirical and industry-specific.

## Counterexample, evidence and identification

If the innovation prize is very small, the calculated $x^*$ can be negative and must be replaced by zero, not reported as negative research. For instance with $\pi=4$ and the example's other parameters, $\pi/c-r/\kappa=0.2-0.25=-0.05$, giving the boundary solution $x=0$. If the arrival rate itself rises exogenously due to scientific discoveries, leader value falls even without new research entry. If patents block subsequent cumulative research, a new quality rung can arrive less often than the reduced-form hazard suggests.

Empirical study would require product-level innovation timing, research spending, competing projects, profits from discovery, patent or nonpatent appropriation, and the actual retirement or replacement of technologies. The displacement hazard is rarely observed without censoring; firms may stop reporting product revenues before technological obsolescence, and industry entry depends on unobserved scientific opportunity. Patent citation counts do not by themselves identify social value or an exogenous change in rivalry. The [competition and innovation](competition-and-innovation.md) article considers how competition alters each of these incentives.

## Institutional and Nobel links

The [2018 chapter](../chapters/2018.md) develops endogenous-growth ideas and nonrival knowledge; the [2025 chapter](../chapters/2025.md) connects historical sources of innovation with creative destruction. Complementary concepts include [non-rival ideas](non-rival-ideas.md), [market power](market-power.md), [research appropriability](research-appropriability.md) and [creative destruction](creative-destruction.md). An award-year connection is intellectual context, not a claim that all simplified equations were explicitly used in the original Nobel work.

## Sources and provenance

- [Arrow (1962), *Economic Welfare and the Allocation of Resources for Invention*](https://www.nber.org/books-and-chapters/rate-and-direction-inventive-activity-economic-and-social-factors/economic-welfare-and-allocation-resources-invention): private and social benefits of invention.
- [Romer (1990), *Endogenous Technological Change*](https://ideas.repec.org/a/ucp/jpolec/v98y1990i5ps71-102.html): nonrival ideas and research-based growth, a distinct model.
- [Aghion and Howitt (1992), *A Model of Growth Through Creative Destruction*](https://doi.org/10.2307/2951599): quality improvement and leader replacement, not the exact numerical calibration above.

## Assessment and solved exercises

**Exercise 1.** At the first example's parameters, double the discount rate from $0.05$ to $0.10$. **Solution:** $x^*=0.5-0.10/0.2=0$, a boundary outcome with no endogenous entry in this simplified setup.

**Exercise 2.** With $\lambda=0.1$, $r=0.05$ and $\pi=9$, find leader value. **Solution:** $V=9/(0.05+0.1)=60$ in the units of discounted profit.

**Exercise 3.** Why might subsidizing all patent applications be inefficient even when knowledge spills over? **Solution:** application counts are not social-value measures; subsidies may finance duplicate, low-value or strategic filings and could raise input costs for valuable research.

## Editorial boundary

The model and parameters are constructed independently and are **not peer-reviewed**. Its closed-form values assume constant Poisson hazards, atomistic entrants, no congestion and compatible flow costs. A subsequent scholarly review must verify links to original proofs, empirical attribution, equilibrium existence and the fit between abstract quality gains and welfare measurement.
