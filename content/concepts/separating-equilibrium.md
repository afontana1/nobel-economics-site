---
slug: separating-equilibrium
title: "Separating equilibrium: signals, contracts and beliefs"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2001, 1996, 2007]
---

# Separating equilibrium: signals, contracts and beliefs

## Definition and economic motivation

A **separating equilibrium** arises in an asymmetric-information game when different privately informed types select observably different actions or contracts. The action reveals type on the equilibrium path because each type prefers its assigned choice to imitation. This differs from a pooling equilibrium, where different types take the same observable action and information is not fully revealed, and from partial pooling, where some types remain observationally mixed. The concept appears in education signaling, insurance, credit and regulation. Research by Spence on labor-market signals and Rothschild and Stiglitz on competitive insurance contracts provides major original foundations. See the [2001 chapter](../chapters/2001.md), [signaling](signaling.md) and [screening](screening.md).

Separation is not the same as efficient sorting. Education can acquire productivity as well as signal underlying productivity. An observed premium for a credential may reflect selection, human-capital accumulation, family resources or job assignment. A model in which credentials are purely wasteful is a useful theoretical benchmark but not a complete empirical interpretation.

## A two-type signaling model

Let worker type be $H$ or $L$ with productivity values $v_H=120$ and $v_L=80$. Type is private, employers observe education $e\ge0$, and a competitive employer pays the expected productivity conditional on its beliefs about the worker's type. Assume education does not change productivity in this *teaching model*. It costs $c_H(e)=e$ for the high type and $c_L(e)=3e$ for the low type, so high-productivity workers find the credential less costly. A candidate separating strategy has $e_H=20$ and $e_L=0$, with employers paying 120 after education 20 and 80 after education 0.

The high type prefers its strategy if

$$
w(20)-c_H(20)\ge w(0)-c_H(0),\qquad 120-20=100\ge80.
$$

The low type prefers its strategy if

$$
w(0)-c_L(0)\ge w(20)-c_L(20),\qquad80\ge120-60=60.
$$

Thus both incentive constraints hold. For arbitrary $e_H=e$ and $e_L=0$, separating requires $120-e\ge80$ and $80\ge120-3e$, giving the interval

$$
\frac{40}{3}\le e\le40.
$$

The bounds have different meanings: below $40/3$, low types wish to imitate; above 40, high types refuse to signal. The inequalities alone do not certify a complete perfect Bayesian equilibrium. Employers' beliefs after every possible off-path education choice and each worker's global optimality must also be checked. One can complete a particular separating equilibrium under suitable off-path beliefs, but different refinements can restrict the surviving education level.

## Solved example 1: why a smaller signal fails

Try $e_H=10$. The high worker would net $120-10=110$, which is better than the low wage of 80. But the low worker would net $120-30=90$ by imitating, which is better than 80. The proposed separating allocation is therefore not incentive compatible. The employer's intended inference that education 10 always indicates high type cannot be sustained when low types would copy it. This arithmetic underscores why analyzing only the high type's incentive is insufficient.

## Solved example 2: replacing signaling with a menu of insurance contracts

Consider a simple insurance comparison with two privately known risk types. A low-risk individual expects a claim costing 10, while a high-risk individual expects a claim costing 30. A contract with premium 15 and partial coverage may attract low risks, while a contract charging 30 with full coverage may attract high risks. But one cannot conclude that this proposed menu is a separating **competitive equilibrium** from expected losses alone. Each type's expected utility depends on loss distributions and risk aversion; incentive compatibility must compare both contracts for both types. In addition, an entrant may profitably offer an alternative contract to a selected subset of customers. Rothschild–Stiglitz competitive insurance equilibrium may fail to exist in some environments even when a seemingly separating menu satisfies local self-selection. This example identifies a modelling gap deliberately; it does not invent missing preference data to claim a welfare result.

## Beliefs and off-path behavior

Perfect Bayesian equilibrium requires sequential optimality and beliefs consistent with Bayes' rule where possible. Suppose high types choose 20, low types choose 0, and no one chooses 15. What wage should employers pay to an applicant with education 15? The on-path data cannot determine that posterior, because observing an event assigned zero probability does not permit Bayes conditioning directly. An equilibrium specification must say how the employer interprets the off-path action and verify that neither type benefits by taking it. Refinements such as the intuitive criterion and signaling-game refinements place extra restrictions on admissible beliefs, potentially selecting among separating equilibria. Such refinements should not be conflated with the bare incentive inequalities.

## Market evidence and institutional design

Employer beliefs may be studied through randomized résumé information, changes in credential requirements, or admissions thresholds, but one should distinguish an informational effect from productivity created by education. Unobserved ability, employers' networks, changing occupations and credential inflation complicate causal estimates. In insurance, researchers need contract terms, risk distributions, preferences and competitive entry to test separating outcomes; observing high premiums among risky clients is not by itself evidence of efficient separation.

Public policy may subsidize education because of human-capital externalities, yet subsidizing a purely wasteful signal can intensify costly sorting. Conversely, banning observable credentials can pool heterogeneous workers and weaken useful information. Fairness rules limit what information employers or insurers may legally use. Mechanisms must be evaluated not merely for mathematical feasibility but also for distribution, administrative transparency and the possibility of discrimination.

## Failure cases

If education costs are identical for high and low types, any education level attractive to high types at a given wage difference is equally attractive to low types. The single-crossing force supporting separation disappears. If a candidate signal is easy to forge, observability does not reliably reveal type. Pooling may instead occur, or separating contracts may require different instruments such as deductibles or waiting periods. If productivity is itself a function of education, the fixed wage numbers in the example become inappropriate and must be replaced by an endogenous production and wage model.

## Source-to-claim map

- [Spence (1973), *Job Market Signaling*](https://doi.org/10.2307/1882010): foundational signaling model with differential signal costs.
- [Rothschild and Stiglitz (1976), *Equilibrium in Competitive Insurance Markets*](https://doi.org/10.2307/1885326): adverse selection and competitive contract menus.
- [2001 Nobel announcement](https://www.nobelprize.org/prizes/economic-sciences/2001/press-release/): official prize attribution; not evidence for the invented wage numbers.

## Exercises and solutions

**Exercise 1.** For the teaching model, determine all high-type education choices that satisfy both on-path incentive constraints. **Solution:** $40/3\le e\le40$.

**Exercise 2.** If low-type education cost becomes $2e$, find the new lower bound. **Solution:** The low-type constraint $80\ge120-2e$ requires $e\ge20$; the high-type upper bound remains 40.

**Exercise 3.** Why is a separating menu not necessarily a competitive insurance equilibrium? **Solution:** Incentive compatibility alone does not imply zero-profit feasibility, rule out profitable entrant deviations or ensure equilibrium existence under free entry.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** Wage/cost calculations are synthetic, and off-path beliefs are explicitly not resolved as a universal equilibrium refinement.
