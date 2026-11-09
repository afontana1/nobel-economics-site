---
slug: revenue-equivalence
title: "Revenue equivalence"
status: deep-revision-unreviewed
related_prize_years: [1996, 2007, 2020]
last_revised: 2026-11-08
---

# Revenue equivalence: deriving the payment identity and its limits

## 1. The theorem, not the slogan

**Revenue equivalence** says that, under specified conditions, mechanisms with identical interim allocation probabilities and the same expected payoff for the lowest type induce the same **expected payment at every type**. The famous corollary is that standard first-price, second-price, English and Dutch auctions yield the same seller revenue *in expectation* in a symmetric independent-private-value, risk-neutral benchmark when they allocate efficiently and have corresponding payment normalizations. It does not say that the realized price, risk to bidders, information revelation, or entry decisions are the same. Nor is equality guaranteed in a common-value sale, with asymmetric bidders, reserves not held fixed, collusion, or uncertain participation.

The result is a bridge between [revelation principle](revelation-principle.md), [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md), [auction formats](common-value-auctions.md) and [VCG mechanisms](vcg-mechanism.md). Read it alongside [1996 Vickrey](../chapters/1996.md) and [2020 Milgrom–Wilson](../chapters/2020.md).

## 2. Setup and interim expected utility

There are $n\ge2$ symmetric bidders, each with risk-neutral quasilinear utility $vx-p$ when assigned the single object ($x\in\{0,1\}$), independent atomless private values from continuously differentiable distribution $F$ on $[\underline v,\bar v]$, and no externalities. A direct Bayesian incentive-compatible mechanism offers type $v$ interim allocation probability $q(v)$ and interim expected transfer $t(v)$. Its interim utility is

$$
U(v)=v q(v)-t(v).
$$

Truthful reporting implies for all $v,w$ that $vq(v)-t(v)\ge vq(w)-t(w)$. Interchanging $v,w$ and adding the two inequalities yields $(v-w)(q(v)-q(w))\ge0$: **interim allocation must be nondecreasing**. The same inequalities sandwich the increment $U(v)-U(w)$ between $(v-w)q(w)$ and $(v-w)q(v)$, implying the envelope identity (at regular points)

$$
U'(v)=q(v),\quad U(v)=U(\underline v)+\int_{\underline v}^{v}q(z)\,dz.
$$

Therefore the **payment identity** is

$$
t(v)=v q(v)-\int_{\underline v}^{v}q(z)\,dz-U(\underline v).
$$

For two mechanisms with the same $q(v)$ and $U(\underline v)$, the right-hand side agrees at every $v$; integrating over $F$ yields identical expected revenue. A convenient sufficient condition is allocation to the highest type with no transfers to the lowest type and a common reservation normalization. If agents differ systematically, the symmetry shortcut and efficient-allocation comparison must be redone.

## 3. Worked example A: uniform auction with three bidders

Let $n=3$ and $v_i\sim U[0,1]$ independently. Under a truthful second-price auction, a bidder of type $v$ wins precisely when both opponents have values below $v$. Thus $q(v)=v^2$. With $U(0)=0$,

$$
U(v)=\int_0^v z^2dz=\frac{v^3}{3},\qquad
t(v)=v^3-\frac{v^3}{3}=\frac{2v^3}{3}.
$$

Conditional on winning, its expected transfer is $t(v)/q(v)=2v/3$ when $v>0$: the expected second-highest value conditional on this bidder being highest. In a symmetric first-price auction, the bid function $b(v)=2v/3$. A bidder who bids $b$ corresponding to type report $r$ has chance $r^2$ of winning; expected profit $r^2(v-2r/3)$ is maximized by $r=v$ for interior values. Hence first-price expected transfer is also $q(v)b(v)=2v^3/3$.

To obtain the seller's expected revenue, integrate over bidder types and sum:

$$
\mathbb E[R]=3\int_0^1\frac{2v^3}{3}dv=\frac12.
$$

Equivalently, in a second-price auction expected revenue is the expectation of the second order statistic, $(n-1)/(n+1)=2/4=1/2$. In any *particular* realization such as values $(.9,.6,.2)$, second-price pays $.6$, while first-price equilibrium bidding by the winner pays $.6$ coincidentally; for $(.9,.8,.2)$, second-price pays $.8$ while first-price pays $.6$. Equality is over the entire value distribution, not over either example.

## 4. Worked example B: a common reserve, and why normalization matters

With two independent uniform $[0,1]$ bidders and reserve $r=1/2$, the reserve-price **second-price** auction charges $r$ when exactly one bid clears it and the minimum bid when both clear. The probability exactly one clears is $2r(1-r)=1/2$, contributing expected revenue $r/2=1/4$. When both clear, the unconditional expectation of their minimum over the event is

$$
2\int_{1/2}^{1}t(1-t)\,dt=\frac16.
$$

Total expected revenue is $1/4+1/6=5/12\approx.4167$, greater than the no-reserve revenue $1/3$. A first-price auction with **the same reserve-induced allocation rule** and correct boundary utility can match this expected revenue in its symmetric equilibrium. But pairing a no-reserve first-price auction with a reserve-price second-price auction does not meet the same-allocation condition. Nor can one retain the no-reserve bid $b(v)=v/2$ after changing the reserve; its equilibrium changes.

For any two mechanisms with a payment normalization difference $U_A(\underline v)-U_B(\underline v)=\Delta$, their expected transfers differ by $-\Delta$ even if allocation probabilities agree. A bidder-specific entry subsidy is the simplest counterexample: the object is assigned identically but the seller's net receipts differ by the subsidy.

## 5. Who bears risk, and how assumptions can fail

Risk-neutral bidders compare expected *money* payoffs. If bidders are risk-averse, first-price auctions shift some payoff variation from whether and how much one pays to the bid/conditional payoff trade-off; standard rankings may differ. When values are affiliated or interdependent, observing that one's bid wins is informative about the object's value—see [winner's curse](winners-curse.md), [affiliated signals](affiliated-signals.md), and [linkage principle](linkage-principle.md). Auction formats reveal different information, and their revenue may no longer coincide.

Reserve prices, entry costs, budget constraints, bidder asymmetry, risk of default, affiliated participation and corruption can break the textbook conditions. Even in private-value settings, one must distinguish **expected seller proceeds before auction costs** from net public welfare: a high payment is a transfer and does not automatically represent greater allocative efficiency. A revenue-equivalent auction can generate radically different surplus dispersion or strategic complexity.

## 6. Empirical use and inference

An empirical test cannot establish revenue equivalence by comparing average observed auction prices in two markets: auction choice, reserves, item quality, participants and competition are typically endogenous. One needs credible randomization across formats or a structural model of bidder values, entry, risk and information, plus checks that equilibrium bidding predictions fit. Revenue equivalence is useful as a baseline *null*, not a policy guarantee. For public assets, one should separately measure award completion, subsequent performance, bidder concentration, participation, and litigation.

Another issue is that the payment identity describes **interim expected transfers**. The auctioneer may collect different realized revenues even when interim identities agree. The envelope derivation cannot by itself assert equality of revenue distributions, second moments or tail risk.

### Technical extension: the envelope theorem is not a revenue-distribution theorem

The identity can be understood by comparing two nearby types. The high type $v+\delta$ can mimic type $v$ and the lower type can mimic the higher. These two incentive comparisons bound the high type's extra utility between $\delta q(v)$ and $\delta q(v+\delta)$. Dividing by $\delta$ and shrinking the interval yields $U'(v)=q(v)$ when allocation is sufficiently regular. Note what is *not* held fixed: the **realized transfer** upon winning is different in the two formats. The envelope only recovers *interim expectations*, after integrating over opponents' types.

The private-value condition is also essential to the simple utility representation. When value depends on rivals' unobserved signals, a bidder's utility for an allocation rule may vary with the conditional distribution of those signals. A direct private-value envelope cannot simply be copied into an interdependent-value model. Likewise, if preferences are nonlinear in money, one cannot infer payment uniqueness by rearranging $U(v)=vq(v)-t(v)$, because that quasilinear identity no longer describes utility. These distinctions matter when applying revenue equivalence in auctions with financing constraints, environmental liabilities or royalty terms.

## 7. Exercises and solutions

**Exercise 1.** For $n$ independent uniform $[0,1]$ bidders, derive the interim payment rule for an efficient mechanism with zero lowest-type utility. **Solution:** $q(v)=v^{n-1}$, $U(v)=v^n/n$, so $t(v)=(n-1)v^n/n$. Divide by $q(v)$ for first-price equilibrium bid $b(v)=(n-1)v/n$. Summing expected transfers gives $n(n-1)/n\int_0^1v^n\,dv=(n-1)/(n+1)$.

**Exercise 2.** Two mechanisms have $q_A(v)=q_B(v)=v$, but $U_A(0)=0$ and $U_B(0)=.2$. How do payments compare? **Solution:** $t_A(v)=v^2/2$ and $t_B(v)=v^2/2-.2$. Hence B's expected seller revenue is $.2$ lower per bidder; the lowest-type normalization is essential.

**Exercise 3.** A winner pays $.8$ in a second-price auction and $.6$ in a first-price auction. Is that inconsistent with revenue equivalence? **Solution:** no; it is a single realization, whereas the theorem compares expectation over all bidder values and equilibrium bidding.

## 8. Source trail and provisional status

- [Vickrey (1961)](https://doi.org/10.1111/j.1540-6261.1961.tb02789.x): original auction-theory groundwork, publisher record inspected.
- [Myerson (1981)](https://doi.org/10.1287/moor.6.1.58): direct mechanism incentive/payment methods, publisher record inspected.
- [Milgrom and Weber (1982)](https://www.kellogg.northwestern.edu/academics-research/research/detail/1982/a-theory-of-auctions-and-competitive-bidding/): information structures in affiliated-value auctions, distinct from this benchmark.

The uniform models and reserve calculation are synthetic instructional examples; economic conditions have not been calibrated to live auctions. Links and arithmetic are subject to checks, but theorem-generalization and source-claim comparison still require expert review.
