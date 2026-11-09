---
slug: winners-curse
title: "Winner's curse"
status: deep-revision-unreviewed
related_prize_years: [1996, 2020]
last_revised: 2026-11-08
---

# Winner's curse: conditioning on winning changes what an estimate is worth

## 1. Definition and economic significance

The **winner's curse** is the selection problem that arises when bidders estimate an uncertain **common or interdependent value** and the bid most likely to win is also relatively optimistic. An unbiased estimate *before* learning the auction outcome can be too high *conditional on winning*. A rational bidder accounts for this; the term “curse” describes the loss that can result from failing to adjust, not an equilibrium theorem that rational winners always lose. This is central to oil leases, mineral rights, takeover bids, procurement with uncertain costs, and spectrum assets with a significant common component.

The early practice-oriented treatment is Capen, Clapp and Campbell (1971); formal common- and interdependent-value research includes Wilson and Milgrom–Weber. The 2020 Nobel [chapter](../chapters/2020.md) develops the information problem. Compare [common-value auctions](common-value-auctions.md), [affiliated signals](affiliated-signals.md), [linkage principle](linkage-principle.md), and [revenue equivalence](revenue-equivalence.md).

## 2. Bayesian structure of the problem

Let $V$ be the object's unknown true cash payoff, shared by all bidders. Bidder $i$ observes $S_i$ informative about $V$ and chooses bid $b_i(S_i)$. A naive calculation uses $E[V\mid S_i=s]$ as a maximum willingness to pay. The correct value for a particular winning event $W_i$ is, absent other option values,

$$
E[V\mid S_i=s,W_i]-p,
$$

where $p$ is the payment conditional on winning (which may itself depend on competitors' bids). If high rival signals push competitors' bids upward, winning tells the bidder that rival signals were not especially high. Consequently, typically $E[V\mid S_i=s,W_i]\le E[V\mid S_i=s]$ in standard affiliated common-value models. The precise inequality is model-dependent; negative correlation, different information, budgets or bidding asymmetries can alter the selection logic.

The conditioning event is crucial: an observed high estimate is not automatically “wrong.” Its potential bias arises because only the most optimistic estimate wins. Under fully **private** values, another bidder's low willingness to pay gives no information about *your own* taste for the object; the same winner's-curse adjustment need not arise.

## 3. Worked example A: two binary signals

Suppose $V$ is either $0$ or $100$ with prior probability $1/2$ each. Each of two bidders observes an independent conditional signal $H$ or $L$, correct with probability $3/4$. Specifically $P(H\mid V=100)=.75$ and $P(H\mid V=0)=.25$. Bayes' rule gives

$$
P(V=100\mid S_i=H)=\frac{.75\cdot.5}{.75\cdot.5+.25\cdot.5}=.75,
$$

so a high-signal bidder values the object at 75 *before* conditioning on whether she wins. Suppose the competing bidder's bid is higher with $H$ than with $L$, and the focal bidder wins only when she sees $H$ and the opponent sees $L$ (for example, because she loses ties). Then

$$
P(V=100\mid H_i,L_j)
=\frac{(.75)(.25)(.5)}{(.75)(.25)(.5)+(.25)(.75)(.5)}=.5.
$$

Her expected common value **conditional on that winning event is only 50**, not 75. Paying 70 would generate expected payoff $50-70=-20$ conditional on winning. This is a deliberately transparent **conditional-value calculation, not a claimed equilibrium** of a named auction format. In a genuine first-price equilibrium, a rational bidder anticipates the conditional distribution and chooses a bid optimized jointly over probability of winning and price. A bidder could still profitably bid 70 if additional private-use value exceeded 20, but that would be a different model.

## 4. Worked example B: what two favorable signals reveal

Under the same probabilities, when **both** signals are high, the posterior is

$$
P(V=100\mid H_i,H_j)=\frac{.75^2}{.75^2+.25^2}=.9.
$$

Then the conditional expected value is 90. A second high opinion is positive information; a low opinion pulls the first bidder's estimate to 50. This is why auction formats that disclose rivals' information can change price discovery. Under a posted sale price $70$, a high-signal buyer who does not learn the rival signal has expected value 75 and expected surplus 5, whereas a buyer who knows she is the sole high-signal contestant has expected value 50 and expected surplus $-20$. The buyer should treat this as a *signal-selection* problem rather than assume the private estimate is useless.

The calculation also illustrates a subtle source of confusion: two informative signals are conditionally independent **given $V$**, but positively correlated unconditionally because both respond to $V$. That dependence underlies affiliated-information modeling; see [affiliated signals](affiliated-signals.md).

## 5. Decision rule and expected-profit calculation

A risk-neutral bidder chooses a bidding policy $b(s)$ to maximize

$$
\mathbb E[(V-P)\mathbf1\{W\}\mid S_i=s]
=P(W\mid s)\left(\mathbb E[V-P\mid s,W]\right).
$$

In a first-price sale, $P=b$ upon winning, so the last term is $E[V\mid s,W]-b$. In a second-price sale, price depends on rival bids and is correlated with rivals' information; it would be wrong to replace $P$ with the bidder's own bid. These distinctions matter when converting qualitative “shading” advice to an actual strategy. Solving the equilibrium generally requires specifying the **joint signal distribution**, rivals' strategies, tie-breaking and the auction rule.

With $n$ signals, the informational effect of winning may be more severe as the competition set grows. But a blanket claim that adding bidders always lowers expected profits or seller revenue is unsafe: competition raises prices and may also increase information aggregation; affiliation, entry and bid response determine the net effect.

## 6. Where practitioners misapply the concept

If an engineering estimate predicts a project will cost $70$ and the lowest-cost contractor wins, the relevant selection is in the **lower tail** of noisy estimated costs: the winning contractor may be the one who underestimated total cost. Its expected actual cost conditional on winning can exceed its own cost estimate. In procurement, the direction of the error flips relative to selling an asset, but the conditioning logic is identical.

An even subtler failure is survivorship bias in a sample of **only winning** bids. Observed overruns among winners do not by themselves prove bidders irrational: contractors may have asymmetric information, strategic renegotiation options, incomplete contracts, or deliberate loss-leading strategies. Evidence needs data on losing bids, pre-bid estimates, realized cost/value, and the selection mechanism. When original cost estimates are proprietary, unbiased evaluation may be impossible without confidential access.

### Additional derivation: selection can be written as a posterior odds ratio

For the binary example, posterior odds after seeing two signals satisfy

$$
\frac{P(V=100\mid s_i,s_j)}{P(V=0\mid s_i,s_j)}
=\frac{P(V=100)}{P(V=0)}
\frac{P(s_i\mid V=100)}{P(s_i\mid V=0)}
\frac{P(s_j\mid V=100)}{P(s_j\mid V=0)}.
$$

A high signal multiplies prior odds by 3, while a low signal multiplies by $1/3$. Therefore high followed by low returns posterior odds to 1, giving an expected value of 50. High followed by high raises posterior odds to 9, giving posterior probability .9. This calculation isolates the information update and demonstrates why conditional independence given the asset state does **not** imply independence after the state is integrated out.

A crucial nuance is that *bidding more cautiously* is not always the same as bidding a uniformly smaller fraction of one's estimate. Strategic bidding depends on the probability of winning at each bid and the price rule. The bidder may rationally win some states with negative realized returns because those are offset by profitable wins elsewhere. The rationality criterion is maximization of **ex ante or interim expected utility**, given information at the bidding stage—not the ex-post profit in every realized transaction.

## 7. Exercises with solutions

**Exercise 1.** Keep $V\in\{0,100\}$ but raise signal accuracy to $.8$. Compute posterior when both signals are $H$. **Solution:** $P(V=100\mid HH)=.8^2/(.8^2+.2^2)=16/17\approx .94118$ and expected value is approximately 94.12.

**Exercise 2.** Under the baseline $.75$ accuracy, suppose you observe $H$ but learn your rival also saw $H$. Is a $70$ offer loss-making on average in the binary toy model? **Solution:** conditional value is 90, so the expected gross payoff at price 70 is +20. This does **not** prove that bidding 70 wins an equilibrium auction.

**Exercise 3.** A contractor's expected total cost based solely on its estimate is $100$, but estimated cost conditional on being the lowest bid is actually $120$. If the contractual price is $110$, what is conditional expected margin? **Solution:** $110-120=-10$. The estimate of 100 is insufficient once selection is known.

## 8. Source-by-claim boundaries

- [Capen, Clapp and Campbell (1971), *Competitive Bidding in High-Risk Situations*](https://www.cs.princeton.edu/courses/archive/spr08/cos444/papers/capen_et_al71.pdf): original practitioner articulation; document text consulted.
- [Milgrom and Weber (1982), *A Theory of Auctions and Competitive Bidding*](https://www.cs.princeton.edu/courses/archive/spr09/cos444/papers/milgrom_weber82.pdf): affiliated-information auction framework; original-paper text route consulted.
- [Nobel 2020 scientific background](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf): history and research synthesis.

The binary numbers and procurement cost illustration are invented examples. No real bids or oil-field outcomes were used. The empirical and game-theoretic inference claims require a more thorough primary-paper and specialist audit.
