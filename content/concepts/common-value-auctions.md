---
slug: common-value-auctions
title: "Common-value auctions"
status: deep-revision-unreviewed
related_prize_years: [1996, 2020]
last_revised: 2026-11-08
---

# Common-value auctions: conditional information and the winner's curse

## 1. What is common about a common value?

In a **pure common-value auction**, the object has a single uncertain realized economic value $V$ shared by all bidders, but bidders observe different informative signals about it. The value might reflect recoverable mineral reserves or a concession's uncertain future cash flow. In an **independent private-value auction**, each bidder knows its own valuation and does not care about other bidders' private information for the object's intrinsic value. Many real auctions have both common and private components; classifying every spectrum auction or procurement tender as pure common value would misrepresent the context.

A bidder with signal $s_i$ should estimate $E[V\mid s_i]$. But winning the auction also conveys information about rivals' signals. If one's signal is the most optimistic, winning may mean that others received relatively unfavorable information. The relevant expected value for a bid capable of winning can be closer to $E[V\mid s_i,\text{win at bid }b]$, not simply $E[V\mid s_i]$. **The winner's curse** occurs when a winner fails to account for this selection and systematically overpays relative to the asset's conditional value. A rational equilibrium generally adjusts bids to avoid predictable negative expected profit, though ex post losses can still occur.

A common value is distinct from identical private values known in advance. The distinctive challenge is **uncertain** shared fundamentals revealed by dispersed signals. Signal accuracy, correlation, the number of rivals, the auction format and participation behavior all affect the rational bid.

## 2. Solved example A: the posterior changes when winning implies a rival's low signal

Let $V\in\{0,100\}$, with equal prior probabilities. Two bidders each observe a signal H or L. Conditional on $V$, signals are independent and have accuracy $P(H\mid V=100)=P(L\mid V=0)=0.75$. The marginal probability of H is $0.5$, and Bayes' rule yields

$$
P(V=100\mid H)=\frac{0.75\times0.5}{0.75\times0.5+0.25\times0.5}=0.75.
$$

A bidder with H therefore values the asset at **$75$ conditional on its own information alone**. Now suppose rivals bid monotonically according to signal and winning a contemplated bid occurs only if the rival received L (ties are avoided by the specified auction rules). The joint likelihoods for observing own H and rival L are

$$
P(H,L\mid V=100)=0.75\cdot0.25=0.1875,
$$

$$
P(H,L\mid V=0)=0.25\cdot0.75=0.1875.
$$

Because the two likelihoods are equal, $P(V=100\mid H,L)=1/2$ and

$$
E[V\mid\text{own H, rival L}]=50.
$$

A hypothetical bid of 70 **conditional on this being the event that wins** would yield conditional expected profit $50-70=-20$ if the winner paid 70. The calculation is not itself a complete equilibrium: we have not derived a best-response bidding function, rules for ties, or what happens under other bids. It isolates the informational error that arises from using 75 (the unconditional-on-winning estimate) to assess a transaction selected by rivals' low signals.

Conditional on both signals being H, the posterior of high value becomes $0.75^2/(0.75^2+0.25^2)=0.9$, and expected value is 90. Thus observing *more good news from the rival* raises the value estimate from 75 to 90, while observing their bad news lowers it to 50. In an ascending auction, continued participation may reveal such information before the sale closes, but exactly what it reveals depends on strategy and activity rules.

## 3. Solved example B: an order-statistic demonstration of optimistic selection

Suppose the common unknown value is actually a fixed constant $V$, and two engineers report noisy estimates $X_i=V+\varepsilon_i$, with independent Gaussian noise $\varepsilon_i\sim N(0,\sigma^2)$. This is a **sampling model conditional on $V$**, not a complete Bayesian auction without a prior over $V$ and bidding rules. Still, it quantifies the fact that the greatest reported estimate tends to overstate a common underlying value.

For any two numbers $x,y$, $\max(x,y)=(x+y+|x-y|)/2$. Because $\varepsilon_1-\varepsilon_2\sim N(0,2\sigma^2)$,

$$
E|\varepsilon_1-\varepsilon_2|=\sqrt{2}\sigma\sqrt{2/\pi}=\frac{2\sigma}{\sqrt\pi}.
$$

Taking expectations gives

$$
E[\max(X_1,X_2)-V]=\frac{\sigma}{\sqrt\pi}.
$$

For a signal standard deviation $\sigma=10$, this expected upward selection of the maximum observed estimate is about **5.642** monetary units. That does **not** imply the rational winning bid is $\max(X_1,X_2)-5.642$: the amount of optimal shading depends on conditional information, risk, the payment rule, priors and rival strategy. The calculation is simply a transparent statistical explanation of why being the most optimistic observer is informative.

## 4. A first-price equilibrium problem is more demanding

With $n$ bidders and conditional signal density $f(s_1,\ldots,s_n\mid V)$, a candidate strategy $\beta(s_i)$ must solve

$$
\beta(s_i)\in\arg\max_{p}\;E[(V-p)\mathbf 1\{\text{win at price }p\}\mid s_i].
$$

In a symmetric increasing-strategy model, winning is equivalent to an event involving the highest rival signal $Y=\max_{j\ne i}s_j$. One may express the objective as

$$
E[(V-p)\mathbf 1\{Y\leq \beta^{-1}(p)\}\mid s_i],
$$

where the inverse refers to the **opponents' candidate bidding function**, not an arbitrary universal formula. Differentiating requires the joint conditional distribution of $V$ and $Y$, tie handling, differentiability and boundaries. An independent-private-value formula such as $b(v)=v/2$ for two uniform bidders does not carry over unchanged because winning alters the common-value posterior.

Milgrom and Weber's influential 1982 model analyzed general information environments including **affiliated** signals. Affiliation is a strong positive-dependence property of joint information; it is not synonymous with mere positive correlation. Under their assumptions, comparing auction formats and information-revelation policies yields theorems about expected seller revenue. These results require those assumptions. The blanket statement that ascending auctions always raise more money in any market is not warranted.

## 5. Entry, information, reserve prices and empirical interpretation

The apparent number of bidders is endogenous to auction rules, entry fees, information costs and bidder asymmetries. A higher number of competitors can intensify the winner's-curse selection problem while also raising competitive pressure. Publishing appraisal information may mitigate information asymmetry and affect seller revenue; the direction and size depend on what is disclosed and how bidders respond. In procurement, low bids can be dangerous when private estimates of a common project cost are optimistic; a symmetric *reverse* auction needs a separately specified winner's-curse calculation.

Evidence that winners later report negative profits is not sufficient proof of irrational bidding. Profit shocks occur after the auction, capital can be mispriced, and expected profit could be positive ex ante despite some losses ex post. Stronger research observes the information available at bidding time, rival competition, valuations or subsequent returns, and the contract's payment and risk-sharing rules. Structural estimation of signal distributions imposes substantial assumptions; laboratory auctions with assigned common values can isolate information-processing errors but need careful external-validity checks.

Regulators auctioning resource licenses or spectrum should test information disclosure, concentration, deposit rules, reserve prices, package constraints and ex post investment incentives. A focus on immediate seller receipts alone can miss downstream deployment, bankruptcy risk and consumer welfare.

## 6. Exercises and detailed solutions

**Exercise 1.** Keep prior probabilities equal but increase each independent signal's accuracy to 0.8. What is the high-value posterior after own H and rival L? **Solution:** the two joint likelihoods are $0.8(0.2)=0.16$ and $0.2(0.8)=0.16$, so the posterior stays $1/2$, and expected value remains 50. A good signal canceled by a bad one of equal reliability. After H,H, the posterior is $0.64/(0.64+0.04)=16/17\approx0.94118$.

**Exercise 2.** In the normal-noise selection example, let $\sigma=5$. Find the expected maximum-report bias. **Solution:** $5/\sqrt\pi\approx2.82095$. Doubling signal noise doubles the selection bias in this location-scale model, not necessarily the equilibrium bid discount.

**Exercise 3.** Is it correct that a $70$ first-price bid must lose money whenever own signal is H? **Solution:** no. The $-20$ calculation conditions on the *specific winning event* that the rival signal is L. A different bid might win under H,H too, and the full expected payoff depends on those events and their probabilities. Without strategy and tie specifications, there is no global equilibrium conclusion.

## Attribution, source checks and related concepts

| Claim | Reading route | Validation level |
|---|---|---|
| Information-affiliation auction model and comparative revenue results | [Milgrom and Weber (1982), *A Theory of Auctions and Competitive Bidding*](https://www.kellogg.northwestern.edu/academics-research/research/detail/1982/a-theory-of-auctions-and-competitive-bidding/) | University publication metadata and abstract checked |
| Prize context | [2020 Nobel advanced information](https://www.nobelprize.org/prizes/economic-sciences/2020/advanced-information/) | Institutional synthesis |
| Binary-signal Bayes and Gaussian maximum | Synthetic probability models above | Independently calculable; **not original-paper empirical findings** |

**Status:** substantial unreviewed teaching revision, 8 November 2026. Related: [winner's curse](winners-curse.md) · [affiliated signals](affiliated-signals.md) · [Bayesian Nash equilibrium](bayesian-nash-equilibrium.md) · [revenue equivalence](revenue-equivalence.md) · [2020 chapter](../chapters/2020.md).
