---
slug: linkage-principle
title: "Linkage principle"
status: deep-revision-unreviewed
related_prize_years: [1996, 2020]
last_revised: 2026-11-08
---

# Linkage principle: why connecting price to information can raise auction revenue

## 1. The research question

When a seller has an appraisal, a geological survey or a future price index, should the information be disclosed or used in payment rules? The **linkage principle** is associated with Milgrom and Weber's affiliated-value auction analysis. Under their modeling assumptions, auction rules that link the winner's payment more closely to informative signals may increase expected seller revenue; information disclosure can also raise expected prices. A slogan like “the English auction always earns most” is **not** a general theorem across arbitrary values, risk preferences, information and seller policies.

The link to economics is subtle: bidders may bid less aggressively when winning tells them rivals probably have unfavorable information. If payment or public signals reveal more about the underlying common value, bidders may face less informational exposure and respond differently. The analysis extends [winner's curse](winners-curse.md) and [affiliated signals](affiliated-signals.md); compare the simpler [revenue-equivalence](revenue-equivalence.md) baseline and the [2020 chapter](../chapters/2020.md).

## 2. A simple model of an indexed payment

Let an asset's uncertain common payoff be $V$, bidder $i$ observe signal $S_i$, and let $Z$ be an externally verifiable signal (perhaps a later published market price). Imagine a contract with base payment $p_0$ and indexed component $\alpha Z$:

$$
P=p_0+\alpha Z, \qquad \Pi=V-p_0-\alpha Z.
$$

If $Z$ is positively informative about $V$, the seller's future receipt and bidder's net exposure move with the realized underlying value. But **information correlation alone is not enough** to claim higher revenue. One must solve for the bidders' strategic response and specify how $Z$ enters the value, whether risk can be hedged, who bears risk, and whether the index can be manipulated. The formula is a useful *teaching illustration of linkage*, not the Milgrom–Weber optimal mechanism or an unconditional policy prescription.

## 3. Worked example A: Bayesian appraisal and updated willingness to pay

Let $V\in\{0,100\}$ with equal prior probabilities. A public appraisal signal $A\in\{H,L\}$ is correct with probability $.8$ and is independent of bidders' private signals conditional on $V$. If $A=H$, Bayes' rule gives

$$
\Pr(V=100\mid A=H)=\frac{.8(.5)}{.8(.5)+.2(.5)}=.8,
$$

so the posterior expected gross value rises from 50 (prior) to 80. If $A=L$, it falls to 20. A risk-neutral buyer facing a take-it-or-leave-it offer at price 60 would buy after $H$ and refuse after $L$ based on expected gross value alone. If the seller conditions the posted price on the appraisal, its optimal price must be computed from the buyer's acceptance probabilities and the seller's valuation. **This is not an auction revenue-ranking demonstration**: it isolates the information channel before adding competition.

If one bidder also observes a private signal $S_i=H$ accurate with probability $.75$, conditional independence yields

$$
\Pr(V=100\mid A=H,S_i=H)
=\frac{.8(.75)}{.8(.75)+.2(.25)}=\frac{12}{13}\approx .92308.
$$

That bidder's expected value is about 92.31. Disclosing the appraisal raises estimated value in this particular signal realization; for $A=L$, it may reduce it. Therefore public disclosure need not increase the bid of *every* type or in *every* realization, even when expected seller revenue increases under the full model.

## 4. Worked example B: an indexed-payment risk trade-off

Consider an illustrative contract with $V=Z\in\{60,140\}$, equally likely, and $P=70+\alpha(Z-100)$. At $\alpha=0$, bidder profit is $-10$ or $70$ (mean 30, variance $1600$). At $\alpha=1/2$, price is $50$ or $90$ and profit is $10$ or $50$ (mean 30, variance $400$). Seller mean receipt remains $70$ in both cases because $E[Z-100]=0$; only risk allocation changes under **fixed base price**.

The example demonstrates why the linkage principle is about endogenous bidding, not an arithmetic assertion that adding an index mechanically increases average payment. A risk-averse bidder might be willing to offer a higher base price for reduced profit risk; under risk neutrality and these stipulated values, the same mean surplus does not generate an additional willingness-to-pay effect. Indexing may also transfer risk to the seller. A regulatory analyst would have to weigh fiscal volatility and contract enforcement.

## 5. Auction-format comparisons need hypotheses

In independent-private-value, symmetric, risk-neutral settings, the expected revenue of standard efficient auction formats is equivalent. Under common or interdependent values and affiliated signals, the winner's information changes in meaningful ways across formats. In an ascending auction, bidders may infer others' assessments from dropout points; a sealed-bid second-price auction can convey less information before decisions are final. Milgrom and Weber establish influential expected-price comparisons **within a particular symmetric affiliated-value framework**, not a ranking for all real-world auctions.

If signals are negatively dependent, bidders have different technologies, resale values diverge, reserve rules vary, or the auction is vulnerable to collusive signaling, the conclusions may change. The seller's optimal disclosure policy depends on commitment: selectively hiding a bad appraisal while publishing a good one is not the same as a credible rule promising disclosure of all appraisals. Auctions can also be distorted by late entry, budget caps and renegotiation.

## 6. Identification, measurement and applications

For a natural-resource lease or broadband license, a serious empirical test needs bidders' available public appraisals, competitor entry, bids and realized values. The appraisal is often **endogenous**: sellers commission surveys when they suspect high or low quality, bidders buy private information, and only winning projects proceed to completion. Comparing average sale prices before and after disclosure therefore does not identify a causal information effect without a credible design. Ideally, randomize disclosure rules while keeping entry and reserves stable, or estimate a structural affiliated-value model with strong external validation.

Linkage may be useful for royalty contracts, mineral auctions and revenue-sharing concessions, but indexed payment rules create new opportunities for accounting manipulation, auditing disputes, risk shifting and political renegotiation. Net public welfare includes administrative costs and investment incentives, not only expected auction receipts.

### Why credible disclosure and strategic response must be modeled together

Disclosure policies are games, not just posterior calculations. If sellers disclose only favorable appraisals, the buyer must update beliefs when nothing is disclosed; silence itself becomes a signal. In a simple two-state example, if $A=H$ is always published and $A=L$ is hidden, a buyer observing no announcement infers $A=L$ and values the asset at 20, not at the prior 50. A disclosure regime therefore requires a commitment rule: “publish both favorable and unfavorable results” is different from “publish at the seller's discretion.” With many signals, credibility may depend on independent auditing or institutional publication schedules.

For an indexed contract, expected seller revenue is $E[P]=p_0+\alpha E[Z]$ unless the index is centered. The illustrative rule $P=70+\alpha(Z-100)$ keeps $E[P]=70$ because $E[Z]=100$, but bidders' chosen $p_0$ can change endogenously with $\alpha$. The full linkage mechanism is precisely about this strategic response. A careful comparison must solve for bids under every alternative rule and compare them holding the seller's feasible policies and buyers' valuations appropriately fixed. Simply observing a higher mean price after indexing does not isolate the informational channel.

## 7. Exercises and solutions

**Exercise 1.** For public appraisal accuracy $.8$, what is $E[V\mid A=L]$? **Solution:** $\Pr(V=100\mid L)=.2$, so expected value equals 20.

**Exercise 2.** If $A=H$ and a privately observed signal is $L$ with accuracy $.75$, what is posterior $P(V=100)$? **Solution:** $P(V=100\mid H_A,L_i)=.8(.25)/[.8(.25)+.2(.75)]=4/7\approx.57143$, giving expected value about 57.14. Public favorable evidence does not negate all conflicting private evidence.

**Exercise 3.** In the indexed contract, compute the variance of bidder profit at $\alpha=1$. **Solution:** profit is always $V-[70+(V-100)]=30$, so variance is zero and seller bears all $V$ variation. Without a solved auction equilibrium, do not conclude that the seller's expected revenue increased.

## 8. Attribution and unresolved questions

- [Milgrom and Weber (1982)](https://www.cs.princeton.edu/courses/archive/spr09/cos444/papers/milgrom_weber82.pdf): original affiliation, disclosure and format comparison, original-paper copy consulted.
- [Nobel 2020 scientific background](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf): interpretation of information revelation and practical auction design.
- [Myerson (1981)](https://doi.org/10.1287/moor.6.1.58): optimal auction-design background under different modeling conditions.

This article does not claim to prove the full Milgrom–Weber ranking theorem. The Bayesian appraisals and indexed payments are synthetic examples and need independent academic review; no empirical replication has been performed.
