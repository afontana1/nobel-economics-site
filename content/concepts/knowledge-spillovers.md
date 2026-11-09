---
slug: knowledge-spillovers
title: "Knowledge spillovers: private discovery and social returns to innovation"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2018, 2025]
---

# Knowledge spillovers: private discovery and social returns to innovation

**Definition.** A knowledge spillover occurs when an idea, practice or discovery benefits people beyond the actor who paid to create it, without equivalent payment to that actor. Because ideas are often nonrival, their social value may exceed a researcher's private revenue. Yet copying is not always costless, and research can impose losses by displacing incumbent technologies. The precise innovation-policy implication depends on which external effects dominate. See [endogenous growth](endogenous-growth.md), [research appropriability](research-appropriability.md), [creative destruction](creative-destruction.md) and the [2018 Nobel chapter](../chapters/2018.md).

## 1. A formal private-versus-social wedge

Take a deliberately simplified research effort choice $x\geq0$ with private gross benefit $ax$, external spillover benefit $bx$, and convex private resource cost $cx^2/2$, where $a,c>0$ and $b\geq0$. The researcher's problem and society's welfare are

$$
\pi(x)=ax-\frac{c}{2}x^2,\qquad W(x)=(a+b)x-\frac{c}{2}x^2.
$$

Assuming the benefit functions are expressed in compatible money-metric units, the interior first-order conditions imply

$$
x_{private}=\frac a c,\qquad x_{social}=\frac{a+b}{c}.
$$

When $b>0$, private effort is below this benchmark social optimum. A per-unit subsidy $b$ paid to effort would align the *marginal* incentives if research effort were observable, benefits and costs correctly measured, financing costless and there were no other distortions. None of these conditions is automatic for innovation systems. Patents compensate some innovations but may make follow-on invention harder, while universities and open-source research have different institutional incentives.

## 2. Numerical welfare decomposition

Let $a=6$, $b=4$, and $c=2$. Private effort is $x=3$ and socially optimal effort is $x=5$. Private profit at 3 is $6(3)-3^2=9$; total welfare at 3 is $10(3)-3^2=21$. At 5, social welfare is $10(5)-5^2=25$, a gain of four units. The gains are not the same as subsidy expenditure: paying four per research unit at $x=5$ costs twenty in government cash flow, part of which is a transfer, whereas tax-financing distortions could create additional real cost.

The correct comparison includes who pays for research and how knowledge benefits are shared. A policy that increases effort beyond five in this example *reduces* welfare because marginal cost exceeds marginal social benefit. Larger patent grants are not inevitably welfare-enhancing, even if invention produces positive knowledge spillovers. This is a synthetic mechanism demonstration, not a calibrated R&D subsidy rate.

## 3. Nonrivalry, excludability and cumulative discovery

An idea can be nonrival—one firm's use need not prevent another's—while still being partly excludable through patents, secrecy, proprietary data or technical know-how. The crucial asymmetry is that discovering an idea can involve a large upfront fixed cost and copying can involve a much smaller marginal cost. The fixed cost discourages unrestricted production at marginal cost unless a financing institution exists. Conversely, exclusion can restrict diffusion and raise prices above the social marginal cost of use.

An expanding-varieties growth model treats new knowledge as a contributor to the range of intermediate inputs. A simple accounting relationship is

$$
\dot A=\delta_A R A^{\phi},\qquad \frac{\dot A}{A}=\delta_A R A^{\phi-1},
$$

where $A$ is an idea-stock index and $R$ is researcher input. Existing knowledge facilitates later discovery when $\phi>0$, but it is not a free physical input that escapes every bottleneck. Scientists require training, equipment and time. Knowledge diffusion may require complementary infrastructure, organizational change and language access. This formula is a teaching law of motion; see [semi-endogenous growth](semi-endogenous-growth.md) for important scale and stationarity qualifications.

## 4. Pecuniary spillovers versus technological spillovers

A rise in land values after a technology park opens is not by itself a technological spillover. It may be a *pecuniary effect* through prices or competition, in which property owners capture higher willingness to pay. A technological spillover is a genuine shift in what others can produce with given resources. Both can change welfare, but the policy response differs. When a successful firm expands, it may bid skilled workers away from others, creating price effects without copying any idea. A patent citation can represent a real knowledge linkage, a legal disclosure obligation or a strategic reference in prosecution; these are not observationally equivalent.

Knowledge transmission can also be directed or spatially localized. An innovation useful to machine toolmakers may have little direct value to rural healthcare providers, and technologies that substitute for less-educated labor may change wages unequally. For broad welfare calculations, count both new output and the redistribution of profits and wages. See [directed technical change](directed-technical-change.md), [agglomeration economies](agglomeration-economies.md), and [human capital](human-capital.md).

## 5. Identification and evaluation design

Innovation studies face three major inferential difficulties: the latent stock of knowledge is not observed cleanly; productive firms select into research and clusters; and treated firms affect untreated comparators through spillovers, violating a simple independent-unit assumption. A research grant awarded to one institution may change the project choices of nearby institutions. Therefore comparing winners and losers as if no one else's incentives changed can miss the social effect.

A robust design records research expenditures, citations, product adoption, productivity and job transitions over time. In a policy experiment, the unit of randomization may need to be the network or region rather than individual firms. Economists can use patent citation networks and inventor mobility, but must quantify missing links and strategic citing. Replication should distinguish upstream research inputs from welfare-relevant downstream uses and track diffusion with appropriate lags. See [spillovers and interference](spillovers-interference.md) and [causal directed acyclic graphs](causal-directed-acyclic-graphs.md).

## 6. Solved exercises and counterexamples

**A.** Set $a=8$, $b=2$, $c=2$. **Solution:** private research effort is 4, social effort is 5, and the marginal subsidy needed in this one-margin model is two per effort unit.

**B.** With $a=6,b=4,c=2$, what if a policymaker requires effort $x=7$? **Solution:** welfare is $10(7)-7^2=21$, four below the optimum at five; more research can lower welfare after marginal costs become excessive.

**C.** Does a patent citation establish the causal value of knowledge from the cited firm? **Solution:** no. Citations can reflect legal search and industry structure; a causal claim needs exogenous variation in access to the underlying knowledge and outcomes that measure productive use.

**D.** Does a fall in an incumbent's revenue following entry imply a negative social knowledge spillover? **Solution:** not necessarily. Consumer gains or new production techniques can exceed business-stealing losses, while price competition can reallocate income without creating a technological spillover.

## 7. Sources and research limits

[Romer (1990)](https://doi.org/10.1086/261725) models nonrival, partly excludable ideas and private research incentives. [Romer (1986)](https://doi.org/10.1086/261420) formalizes knowledge-related increasing returns. [Aghion and Howitt (1992)](https://doi.org/10.2307/2951599) emphasize the countervailing obsolescence channel. The [2018 chapter](../chapters/2018.md) provides extended analysis. This article's quadratic effort model is an original teaching simplification; its quantitative subsidy arithmetic is not original empirical evidence. Specialist review remains necessary for full welfare and identification claims.


## 8. A second policy comparison: networks versus patents

Imagine two research institutes each choose independently whether to share experimental results. Sharing could increase the other institute's probability of successful follow-on research but reduce the first institute's licensing revenue. In an economic model, the benefit of an open-data rule cannot be represented merely as a positive coefficient $b$: the policy changes the game and therefore firms' initial incentives to invest in creating results worth sharing. A grant condition mandating openness may be socially beneficial when follow-on uses are extensive; it may be counterproductive if it eliminates necessary financing in another sector. One must compare the full sequence of private decisions and downstream access.

The theory therefore supports *measuring* spillovers rather than inferring their size from an abstract nonrivalry argument. Linking researcher mobility, citations, replication costs and firm adoption offers different pieces of evidence, not interchangeable observations of “knowledge.”
