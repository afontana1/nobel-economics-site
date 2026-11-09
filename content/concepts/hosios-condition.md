---
slug: hosios-condition
title: "Hosios condition: search externalities and constrained efficiency"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2010]
---

# Hosios condition: when decentralized matching can be efficient

**Definition.** The Hosios condition equates a side's share of match surplus to its contribution to matching at the margin, under a carefully specified search-and-bargaining model. With Cobb–Douglas matches $M=A U^\alpha V^{1-\alpha}$, the worker's appropriate share is $\alpha$ (the elasticity of matches with respect to unemployment), and the firm's share is $1-\alpha$. Some texts instead define their matching elasticity with respect to *vacancies*, in which case the same rule is written with $1-\alpha$. Confusing the definitions produces the wrong welfare conclusion. Read alongside [search and matching](search-and-matching.md), [wage bargaining](wage-bargaining.md), and [2010 Nobel research](../chapters/2010.md).

## 1. The planner's trade-off

Use a stripped-down continuous-time labor market with fixed labor force, productivity $y$ per match, unemployment flow value $b$, separation hazard $s$, discount rate $r$, and vacancy posting cost $c$ per unit time. Matching hazards are $f(\theta)=A\theta^{1-\alpha}$ for workers and $q(\theta)=A\theta^{-\alpha}$ for vacancies, where $\theta=V/U$. Entry into vacancies helps unemployed workers find jobs faster but crowds out existing vacancies. The social planner chooses tightness by balancing the output of extra meetings against the opportunity cost of recruiting resources and displaced matches.

For this simplified stationary benchmark, the constrained-efficient vacancy condition can be written

$$
c=\frac{(1-\alpha)q(\theta)(y-b)}{r+s+\alpha f(\theta)}.
$$

This expression assumes symmetric matches, constant returns in matching, transferable surplus, and no extra taxes, wage rigidity, heterogeneous workers, or endogenous separations. It is an illustrative standard search-and-matching condition, not a universally applicable welfare formula. Because $f=\theta q$, rearrange it as

$$
(r+s)c/q(\theta)+\alpha c\theta=(1-\alpha)(y-b).
$$

The left side captures vacancy carrying cost and congestion; the right side is the resource gain available for new matching. The parameter $\alpha$ enters through the external effect of an additional vacancy on the matching market.

## 2. A decentralized wage rule and free entry

Suppose Nash bargaining assigns worker share $\beta$ of the bilateral surplus. In the simplest free-entry equilibrium, a matched worker receives a wage with the conventional formula

$$
w=(1-\beta)b+\beta(y+c\theta).
$$

Here the recruiting-cost term raises the worker's negotiated payoff because a firm has to replace the match if bargaining fails; its appearance depends on the underlying outside-option and entry assumptions. A filled job's value is $J=(y-w)/(r+s)$, while a free-entry vacancy has value zero, so $c=q(\theta)J$. Substituting the wage yields

$$
(r+s)c/q(\theta)+\beta c\theta=(1-\beta)(y-b).
$$

Compare this with the planner equation. If $\beta=\alpha$, their conditions coincide under these assumptions. If $\beta>\alpha$, workers obtain a high share; vacancy incentives are relatively weak and equilibrium tightness tends to be below the efficient benchmark. If $\beta<\alpha$, firms overinvest in vacancy creation compared with the matching externalities they impose. These are **conditional** comparisons, not a claim that any economy with a measured bargaining share of 50% must be optimal.

## 3. Solved equilibrium and planner example

Choose synthetic monthly flow parameters $A=.6$, $\alpha=.5$, $b=.6$, $y=.8$, $r=.05$, $s=.04$, and $c=.2$. The efficient case has $\beta=\alpha=.5$. Because $q=.6/\sqrt\theta$, write $x=\sqrt\theta$. The condition becomes

$$
.09\frac{.2}{.6}x+.5(.2)x^2=.5(.8-.6),
\qquad .1x^2+.03x-.1=0.
$$

Take the positive root: $x=(-.03+\sqrt{.0409})/.2\approx.861187$, so $\theta=x^2\approx.74164$. Then $f=.6x\approx.51671$, $q=.6/x\approx.69671$, and negotiated wage $w=.3+.5(.8+.2\theta)\approx.774164$. The firm flow surplus is $y-w\approx.025836$; discounting by $.09$ gives $J\approx.28706$, approximately equal to $c/q\approx.28706$. This equality is a substantive equilibrium consistency check, not decoration. The steady unemployment share with exogenous separations is $s/(s+f)\approx.07185$. All quantities use one common time unit; the values are *constructed* and not estimates for an actual labor market.

Now hold the planner's $\alpha=.5$ but set $\beta=.7$. The private condition reads $.03x+.14x^2=.06$. Its positive root is smaller than the efficient root, producing lower private tightness; calculating the root is a useful exercise below. The statement depends on fixed $A,c,y,b,r,s$. If wage rigidity or taxes change with $\beta$, the simple ordering need not hold.

## 4. What the theorem does and does not say

The original Hosios analysis concerns **constrained** efficiency: the planner must use the same imperfect matching technology. Efficiency is not a world without unemployment, costless vacancies, or frictionless matching. Some unemployment may be optimal when creating additional vacancies consumes valuable resources. Nor is Nash bargaining always empirically descriptive; posted wages, unions, monopsony, wage floors, bargaining with multiple applicants, and firm-specific capital can change the division of surplus.

A firm may search on multiple platforms, hire employed applicants, or recruit by referrals. If aggregate matches have different elasticities by type, there is no guarantee that a single scalar bargaining parameter internalizes every externality. Congestion taxes, skill mismatch, displacement effects, congestion in training, and geographical barriers further complicate the welfare benchmark. Dynamics can include endogenous job destruction and participation, neither of which appears in the tiny calibration above.

The difference between constrained efficiency and distributional justice matters: maximizing total match surplus does not determine whether rents or risks should be allocated to workers, firms, or outsiders. Employers and workers have different bargaining positions and liquidity constraints; imposing the Hosios rule as a blanket labor policy would mistake a narrow theorem for a general social objective. See [natural-rate unemployment](natural-rate-unemployment.md) for the distinction between positive and normative unemployment targets.

## 5. Empirical and measurement problems

Estimating $\alpha$ from hires on unemployment and vacancies is hard when matching efficiency shifts, posted vacancies are heterogeneous, recruiting effort is endogenous, and stocks are measured at different dates. Estimating $\beta$ from observed wage shares is equally hazardous: a wage divided by output is not automatically a Nash surplus share. The relevant surplus includes outside values and search costs. A useful empirical agenda jointly estimates job-finding and vacancy-filling hazards, wage dynamics, separation rates, and the reactions to vacancy subsidies. Credible policy inference requires more than finding the point at which model equations fit a cross section.

Institutional reforms may redistribute bargaining power without matching a model's representative-worker parameter. Employer market power and outside offers also differ across worker groups. Identification must acknowledge these sources of heterogeneity, as well as the possibility that matching externalities operate through occupational networks. Consult [instrumental variables](instrumental-variables.md) and [external validity](external-validity.md) for methods and limits.

## 6. Exercises with solutions

**Exercise A.** At $\alpha=.4$, what worker bargaining share satisfies the textbook Hosios rule? **Solution:** $\beta=.4$; a firm's share is $.6$, assuming the matching function is $A U^{.4}V^{.6}$. If the exponent on vacancies were called $\gamma=.6$, the worker rule would be $1-\gamma=.4$.

**Exercise B.** With the numerical calibration above and $\beta=.7$, solve $.14x^2+.03x-.06=0$. **Solution:** $x=[-.03+\sqrt{.0009+.0336}]/.28\approx.5562$, so $\theta\approx.3094<.7416$. The new wage and unemployment rate change too; the difference is not an unconditional welfare estimate.

**Exercise C, counterexample.** Can a labor market satisfy $\beta=\alpha$ while making socially excessive hires of workers away from existing productive firms? **Solution:** Yes, if on-the-job recruiting creates additional displacement externalities outside the primitive matching technology. Hosios equality in the stripped-down model is insufficient for full efficiency with new wedges.

## 7. Sources, provenance and pending checks

Primary result: [Hosios (1990), *Review of Economic Studies*](https://doi.org/10.2307/2297382). Background: [Mortensen and Pissarides (1994)](https://doi.org/10.2307/2297896), [Petrongolo and Pissarides (2001)](https://doi.org/10.1257/jel.39.2.390). The equations above are a transparent teaching reconstruction under restrictive assumptions, not a reproduction of every proposition in Hosios's paper. Numerical identities are suitable for offline checking, but the full planner derivation, original-paper condition set, and quantitative external validity still require expert review. Connected pages: [vacancy creation](vacancy-creation.md), [wage bargaining](wage-bargaining.md), [2010 chapter](../chapters/2010.md), and the [bibliography](../catalog/bibliography.md).
