---
slug: revelation-principle
title: "Revelation principle"
status: deep-revision-unreviewed
related_prize_years: [1996, 2007, 2014, 2020]
last_revised: 2026-11-08
---

# Revelation principle: what truthful direct mechanisms can—and cannot—implement

## 1. Why the result matters

Mechanisms need not ask people to state their private information: an auction may solicit bids, a regulator may offer a menu, and an employer may ask employees to choose tasks. The **revelation principle** is a *representation theorem*: under an appropriate equilibrium concept, any outcome distribution produced by an equilibrium of an indirect mechanism can also be produced by a **direct mechanism** in which each participant reports their type truthfully. It lets a designer search over incentive-compatible direct allocations instead of every possible message space and strategy. It does **not** say that all desirable allocations are incentive-compatible, that truthful reporting is always a dominant strategy, or that a direct mechanism is politically or administratively easy to run.

This distinction connects to [mechanism design](mechanism-design.md), [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md), [incentive compatibility](incentive-compatibility.md), [screening](screening.md), and [VCG transfers](vcg-mechanism.md). The [2007 Nobel chapter](../chapters/2007.md) covers implementation; the [1996 chapter](../chapters/1996.md) introduces incentive-compatible allocation.

## 2. Type spaces, actions, beliefs and payoffs

For agents $i=1,\ldots,n$, let $\theta_i\in\Theta_i$ denote private information, $m_i\in M_i$ a message, and $g(m)$ an allocation (including transfers where appropriate). Utility is $u_i(g(m),\theta_i)$; in an interdependent-value model, the utility function may also depend on $\theta_{-i}$. Assume a common prior $F$ over types, and that the mechanism is committed to before types are reported. A strategy $s_i:\Theta_i\to M_i$ maps types to messages. An equilibrium profile $s^*$ satisfies Bayesian incentive inequalities, with expectations conditional on each agent's information.

A direct mechanism has messages $\hat\theta_i\in\Theta_i$; it is **Bayesian incentive compatible (BIC)** if for all $i$ and relevant $\theta_i,\hat\theta_i$,

$$
\mathbb E_{\theta_{-i}|\theta_i}[u_i(\widetilde g(\theta_i,\theta_{-i}),\theta_i)]\geq
\mathbb E_{\theta_{-i}|\theta_i}[u_i(\widetilde g(\hat\theta_i,\theta_{-i}),\theta_i)].
$$

In contrast, **dominant-strategy IC (DSIC)** requires the inequality for every opponents' report vector, not merely on average under a prior. Participation is a *separate* individual-rationality restriction and is not implied by BIC.

## 3. Derivation: simulate equilibrium play

Start with an indirect mechanism $(M,g)$ and a Bayesian equilibrium $s^*$. Construct a direct outcome rule

$$
\widetilde g(\hat\theta_1,\ldots,\hat\theta_n)
=g(s_1^*(\hat\theta_1),\ldots,s_n^*(\hat\theta_n)).
$$

Think of a trusted intermediary collecting type reports, calculating the bids each type would have used in the indirect game, and submitting those bids internally. When everybody reports truthfully, the outcome is *exactly* the original equilibrium outcome for every realized type profile, not just in aggregate expectation. Suppose type $\theta_i$ lies and reports $\hat\theta_i$. That lie merely replaces the indirect message $s_i^*(\theta_i)$ with $s_i^*(\hat\theta_i)$. Because $s_i^*$ was already a best response among **all** messages in $M_i$, this particular deviation cannot improve the agent's conditional expected utility. Therefore truthful revelation is BIC.

If the original strategies are randomized, the direct mediator must reproduce their joint distribution correctly. Correlation, public signals, multiple equilibria and ex-post implementation require appropriate extensions of the argument. For an indirect dominant-strategy equilibrium, the same construction delivers DSIC. One cannot silently promote a Bayesian result to dominant strategies.

## 4. Worked example A: converting first-price bidding to truthful reports

Two bidders have independent values uniformly distributed on $[0,100]$, are risk-neutral, and each wants one indivisible object. In the standard symmetric first-price equilibrium, bidder $i$ submits $b(v_i)=v_i/2$. The highest bid wins and pays their own bid. A direct mechanism instead solicits $\hat v_i$ and allocates to the highest reported value, charging the winner $\hat v_{\mathrm{winner}}/2$.

Given actual value $v$ and reported value $r\in[0,100]$, the chance of winning is $r/100$ (the opponent reports truthfully). Conditional expected profit is

$$
U(r;v)=\frac r{100}\left(v-\frac r2\right),\qquad
\frac{\partial U}{\partial r}=\frac{v-r}{100}.
$$

Thus $r=v$ uniquely maximizes interim utility for interior values; the second derivative is $-1/100$. A bidder with value 80 truthfully reports 80, wins with probability .8, pays 40 if successful and earns expected surplus $.8(80-40)=32$. Misreporting 90 wins with probability .9 but raises payment to 45, giving $.9(80-45)=31.5$. Truthfulness here is a **Bayesian** property; if the opponent's report were fixed at 70, the bidder might benefit from reporting just above 70 rather than 80. This direct mechanism implements the *first-price equilibrium outcome*, not the familiar DSIC second-price auction.

## 5. Worked example B: a two-type direct screening menu

Suppose an agent privately has productivity $\theta\in\{1,2\}$, receives a transfer $t$ for effort/output $q\geq0$, and incurs cost $q^2/(2\theta)$. The principal proposes $q_L=1$, $t_L=1/2$ for the low type and $q_H=2$, $t_H=3/2$ for the high type. Utility is $t-q^2/(2\theta)$. Check the four payoff numbers:

- Low type on low contract: $1/2-1/2=0$; low on high: $3/2-4/2=-1/2$.
- High type on high contract: $3/2-4/4=1/2$; high on low: $1/2-1/4=1/4$.

Both types choose their designated contract and participate (the low is indifferent to its zero outside option). The direct type-report mechanism simply assigns these outcomes after a report. The example proves **feasibility** of this particular menu, not optimality for a principal: optimality would require a prior, output value, feasibility and potentially a limited-liability constraint. Notice also that types are privately known, whereas actual effort being hidden would create a *second* moral-hazard constraint.

## 6. Where the simplification fails

The revelation principle does not solve **equilibrium selection**: an indirect mechanism may have many equilibria, and a direct representation of one equilibrium does not remove alternatives. If a policymaker cannot commit to punishments or honor transfers, the required direct outcome rule may not be credible. When participation is costly or private information is only partly describable, eliciting a full type can be impractical. Mechanisms with collusion, false-name bidding, communication restrictions, dynamic commitment problems or approximate computational solutions need separate analysis. BIC normally depends on the prior; under misspecified beliefs, the same truthful strategy need not remain an equilibrium.

It is also important not to confuse the theorem with the **taxation principle**, which characterizes DSIC allocations for suitable quasilinear environments as facing each agent with a menu of alternatives and prices. Both reduce mechanism complexity, but their hypotheses are different.

## 7. Evidence, institutional use and design workflow

The revelation principle is a theoretical tool, not an empirical prediction that bidders will truthfully reveal all information. In a real procurement reform, a usable evaluation must check the institution's feasible transfers, reserve rules, entry, renegotiation, anti-collusion controls, bid privacy, and whether outcomes approximate the stated equilibrium. Choice data or randomized changes in bidding rules can help distinguish predicted reporting behavior from strategic heuristics and learning. Welfare calculations must include nonparticipants and distributional outcomes—not only agency revenue.

A disciplined workflow is: specify type and prior; define the full allocation and transfer space; state the incentive concept; write BIC/DSIC and participation constraints; optimize subject to feasibility; inspect off-equilibrium or robustness properties; then independently test predicted reporting and welfare with data. The representation theorem helps at the *second and third* steps; it cannot replace the others.

## 8. Exercises with complete solutions

**Exercise 1.** For $n$ independent $U[0,1]$ bidders in a symmetric first-price equilibrium, the bid function is $b(v)=(n-1)v/n$. Derive the truthful-report direct mechanism's interim payoff. **Solution:** report $r$ wins with probability $r^{n-1}$, pays $(n-1)r/n$ if winning, so $U(r;v)=r^{n-1}[v-(n-1)r/n]$. Differentiation gives $(n-1)r^{n-2}(v-r)$; the unique optimal report for interior $v$ is $r=v$.

**Exercise 2.** Is the first-price-derived direct mechanism DSIC? **Solution:** no. With a fixed opposing report $r_{-i}=0.4$ and value $v_i=0.9$, reporting $0.9$ wins and pays $0.45$, whereas reporting $0.401$ wins and pays approximately $0.2005$. The bidder prefers the deviation, proving the distinction between BIC and DSIC.

**Exercise 3.** In the two-type menu, would the high type accept $t_H=1$ holding $q_H=2$ fixed? **Solution:** its assigned utility would be $1-1=-0$, while imitating the low contract gives $.25$; high-type IC fails. The contract is feasible only when both participation and self-selection are checked.

## 9. Research attribution and verification boundaries

- [Myerson (1981), *Optimal Auction Design*](https://doi.org/10.1287/moor.6.1.58): classic direct mechanisms and revenue-maximizing auctions; paper record inspected. The proof above is a self-contained modern textbook reconstruction rather than a quotation.
- [Vickrey (1961), *Counterspeculation, Auctions, and Competitive Sealed Tenders*](https://doi.org/10.1111/j.1540-6261.1961.tb02789.x): early auction-incentive foundations; publisher record inspected.
- [2007 Nobel research materials](https://www.nobelprize.org/prizes/economic-sciences/2007/summary/): interpretation of the Hurwicz–Maskin–Myerson contribution; prize summary is **not** a substitute for theorem assumptions.

All numerical cases above are invented for teaching; they are not empirical estimates or published equilibria measured from bidders. Original-paper theorem-level comparison and expert review are still pending. Related articles: [revenue equivalence](revenue-equivalence.md), [principal–agent](principal-agent.md), [stable matching](stable-matching.md).
