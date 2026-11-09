---
slug: screening
title: "Screening"
status: deep-revision-unreviewed
related_prize_years: [1996, 2001, 2014, 2016]
last_revised: 2026-11-08
---

# Screening: menus, self-selection and distortions from hidden types

## 1. What makes screening different from signaling?

With **screening**, the less-informed side—an insurer, employer, regulator, lender or seller—designs a set of options, and privately informed counterparties choose among them. With [signaling](signaling.md), the informed party chooses an observable action on its own initiative. Both depend on incentive constraints, but the timing and designer's choices differ. Price/quality menus, deductibles, warranties, loan contracts and public procurement bids can reveal information *through the choices they induce*.

Let a buyer's private type be $\theta$, a seller deliver quality $q$, and the buyer pay $p$. Under quasilinear preferences, utility is $U(\theta,q,p)=\theta q-p$, and seller cost is $C(q)$. A menu $\{(q_L,p_L),(q_H,p_H)\}$ induces sorting only if each type prefers the intended item, and each would rather participate than take its outside option. These requirements are **incentive compatibility (IC)** and **individual rationality (IR)**. A contract menu can be perfectly well defined but fail to sort, or sort in an inefficient way.

The [2001 Nobel chapter](../chapters/2001.md) examines adverse selection; [2014 Tirole](../chapters/2014.md) studies regulation with private costs; [2016 Hart–Holmström](../chapters/2016.md) connects hidden information to contracts. These are related contexts, not claims that every screening model is the same.

## 2. Screening with two values and a quality menu: full derivation

Assume buyers are equally likely to have $\theta_L=6$ or $\theta_H=10$. Each buys at most one quality unit $q\geq0$, seller cost is $C(q)=q^2/2$, and buyer's outside utility is zero. There is no income effect, resale or quality uncertainty, and the seller commits to its announced menu.

The four central constraints are

$$
\begin{aligned}
\text{IR}_L:&\quad 6q_L-p_L\geq0;\\
\text{IR}_H:&\quad 10q_H-p_H\geq0;\\
\text{IC}_L:&\quad 6q_L-p_L\geq6q_H-p_H;\\
\text{IC}_H:&\quad 10q_H-p_H\geq10q_L-p_L.
\end{aligned}
$$

Under the usual ordering $q_H\geq q_L$, the low-type IR and high-type IC bind at an optimal separating menu in this particular setup. Low type's payment is $p_L=6q_L$ and high type's rent from imitating low is $10q_L-p_L=4q_L$. Hence the highest feasible high-type payment consistent with its IC is

$$
p_H=10q_H-4q_L.
$$

Substitute these transfers into expected profit:

$$
\begin{aligned}
\mathbb E[\pi]&=\tfrac12[p_L-C(q_L)]+\tfrac12[p_H-C(q_H)]\\
&=\tfrac12\big[2q_L-q_L^2/2+10q_H-q_H^2/2\big].
\end{aligned}
$$

The first-order conditions are $2-q_L=0$ and $10-q_H=0$. Strict concavity of this objective confirms a unique interior optimum within the specified separating regime: **$q_L=2$, $q_H=10$**. Payments are $p_L=12$ and $p_H=100-8=92$. Low type gets $6(2)-12=0$; high type gets $10(10)-92=8$. If high pretends low, its payoff is $10(2)-12=8$, so the high IC binds. If low pretends high, its payoff is $6(10)-92=-32$, below zero. High IR holds with slack, and low IC holds strictly. The high type is **indifferent** between its own contract and the low contract, so implementation of the exact menu requires an explicit tie-breaking convention in favor of the high contract; alternatively, reduce $p_H$ by a small $\varepsilon>0$ to make high-type selection strict, giving up a correspondingly small amount of profit. At the optimum, the binding IC creates weak rather than strict self-selection.

Seller profits are $12-C(2)=12-2=10$ from a low buyer and $92-C(10)=92-50=42$ from a high buyer; expected profit is **26**. Check the second-order and ordering conditions: the objective is strictly concave, $q_H=10\geq2$, all prices and qualities are feasible, and the excluded pooling or nonparticipation possibilities must be checked separately if the parameter regime changes.

## 3. Efficiency comparison: why the low type gets distorted quality

If types were observable, the seller could select first-best quality from $\theta=C'(q)=q$, giving $q_L^{FB}=6$ and $q_H^{FB}=10$. With type-specific take-it-or-leave-it prices extracting all buyer surplus, seller profits would be $6(6)-18=18$ from low and $10(10)-50=50$ from high, or expected **34**. Under hidden types and screening, profit drops to 26 and low type receives quality 2 instead of 6. The quality distortion is an instrument to reduce the rent that a high-type buyer can obtain by pretending to be low.

To see the tradeoff algebraically, raising $q_L$ by one unit increases low-type revenue net of cost at the margin by $6-q_L$, but it also increases the high type's imitation rent by $\theta_H-\theta_L=4$. With equal type probabilities, the seller chooses $q_L$ to balance these effects; here $6-q_L-4=0$, so $q_L=2$. In other screening models, the optimal distortion, which types earn rents, or whether the market has equilibrium at all depends on distributions, curvature, competition and contract exclusivity.

This toy monopoly-quality model is **not** the competitive-insurance model of Rothschild and Stiglitz. Their 1976 analysis shows that under certain conditions competitive insurance equilibria can fail to exist and that offered contract menus can have surprising selection properties. It would be an error to use this monopolist's first-order condition as a theorem about competitive insurance.

## 4. Solved example B: insurance self-selection and expected claims

An insurer faces two exogenous accident probabilities: low risk $p_L=0.01$, high risk $p_H=0.10$, and a covered loss of $10{,}000$. Expected claims costs for full coverage are $100$ and $1{,}000$ respectively, before administrative expenses, capital costs and risk loading. A single premium of $550$ would exactly cover average expected claims *only if* the pool were half each risk type and everybody bought. If low-risk consumers depart because the price exceeds their willingness to pay, average cost among remaining purchasers rises. This is [adverse selection](adverse-selection.md), not merely a high actuarial mean.

An insurer can instead offer a premium/deductible menu. Whether it separates types requires specifying each type's expected utility over consumption in accident and nonaccident states. A high-risk person may value a low-deductible contract more, but risk preferences and wealth can alter the ordering. We cannot infer incentive compatibility from $100$ and $1{,}000$ alone: these numbers determine expected payouts, not the marginal utility of insurance. For a competitive equilibrium, one must further assess whether an entrant could profitably offer a different contract to attract a subset of customers.

This is a deliberate failure test of an overly simple statement sometimes seen in short glossaries: *different risk types have different expected losses, therefore an offered menu screens them*. It does not follow without the IC and IR inequalities and an explicit model of choice.

## 5. The single-crossing condition and what breaks it

For $U(\theta,q,p)=\theta q-p$, increasing $q$ by a unit is worth more to the high type because $\partial^2 U/\partial\theta\partial q=1>0$. This **single-crossing** structure supports ordered choices $q_H\geq q_L$. If preferences cross repeatedly, a two-option monotone menu may not implement intended sorting. If there are several private dimensions—risk probability and risk aversion, for example—simple sorting by a single scalar type can fail. Hidden effort changes loss probabilities after insurance is purchased, creating **moral hazard** in addition to ex ante selection.

Screening can have distributional consequences: low types often receive degraded quality or reduced insurance to deter imitation; high types may receive information rents. These are statements about the specified incentive problem, not recommendations to degrade real services without comparing alternatives and distributional objectives.

## 6. Evidence, policy and diagnostic limitations

Evidence for screening requires more than showing that purchasers of different contracts have different outcomes. Differences can arise because types select, because the contract changes subsequent behavior, or because eligibility rules are correlated with unobserved health or wealth. Useful designs can include randomized contract offerings, premium changes, risk-adjusted claims records, and tests of whether coverage is positively associated with realized risk. Even a measured positive coverage–risk correlation is not a universal signature of adverse selection: heterogeneous risk preferences may reverse it.

Regulatory screening has similar problems. A low-cost firm may accept a high-powered incentive contract while a high-cost firm chooses a reimbursement contract, but the observed choice is meaningful only relative to the available options, cost measures and firms' outside opportunities. Welfare analysis must include effort, rents, administrative cost, investment, access, and possible exclusion.

## 7. Exercises with solutions

**Exercise 1.** In the quality model, if the low-type probability is $\lambda\in(0,1)$, derive $q_L$ assuming the same constraints bind and a separating interior solution persists. **Solution:** seller profit is $\lambda[6q_L-q_L^2/2]+(1-\lambda)[10q_H-4q_L-q_H^2/2]$. Low-quality FOC is $\lambda(6-q_L)-4(1-\lambda)=0$, so $q_L=6-4(1-\lambda)/\lambda$ truncated at zero if the boundary binds; $q_H=10$. For $\lambda=1/2$, $q_L=2$ as above. If the expression becomes negative, the assumed interior solution is invalid and market coverage must be reoptimized.

**Exercise 2.** At $q_L=2$ and $q_H=10$, can the seller raise $p_H$ to 93? **Solution:** high utility becomes 7, but imitating the low contract still gives 8, so the high type would switch. High IC is violated.

**Exercise 3.** The average expected insurance cost for a 50–50 pool is $550$. If only high risks buy at price $550$, what is expected underwriting profit per policy, excluding expenses? **Solution:** premium $550$ less expected claim cost $1{,}000$ equals **$-450$**. The original pooling break-even calculation was not robust to self-selection.

## Source-by-claim ledger and editorial status

| Claim | Research route | Status |
|---|---|---|
| Competitive insurance may sort and equilibrium may fail | [Rothschild and Stiglitz (1976), *QJE*](https://doi.org/10.2307/1885326) | Publisher metadata and abstract checked, no original-data replication |
| General asymmetric-information and incentives context | [2001 Nobel Prize](https://www.nobelprize.org/prizes/economic-sciences/2001/summary/) | Institutional context |
| Quality-menu solution and risk arithmetic | Newly authored simplified teaching examples | Independently checkable, **not taken from Rothschild–Stiglitz** |

**Status:** substantial, unreviewed concept revision (8 November 2026). Related: [signaling](signaling.md) · [adverse selection](adverse-selection.md) · [moral hazard](moral-hazard.md) · [incentive compatibility](incentive-compatibility.md) · [competitive insurance equilibria](competitive-insurance-equilibria.md) · [contract theory](contract-theory.md).
