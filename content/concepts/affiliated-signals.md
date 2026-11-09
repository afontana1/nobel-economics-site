---
slug: affiliated-signals
title: "Affiliated signals"
status: deep-revision-unreviewed
related_prize_years: [1996, 2020]
last_revised: 2026-11-08
---

# Affiliated signals: positive dependence and information in auctions

## 1. Why “correlation” is not quite enough

In auctions with uncertain quality, bidders' estimates are often related because they reflect the same underlying geology, resale market or regulatory environment. **Affiliation** is a strong positive-dependence condition used by Milgrom and Weber (1982) to study how bids, information disclosure and auction formats interact. Roughly, a high realization of one signal makes high realizations of other signals more likely in a likelihood-ratio sense, not merely in a covariance sense. It matters because the winner learns indirectly about other bidders' signals and the value of an object may depend on those signals.

Affiliation is stricter than pairwise positive correlation. Confusing the two is a common mathematical mistake. See [common-value auctions](common-value-auctions.md), [winner's curse](winners-curse.md), [linkage principle](linkage-principle.md), and the [2020 Nobel chapter](../chapters/2020.md).

## 2. Formal definition

For a vector of discrete signals $S=(S_1,\ldots,S_n)$ with joint probability mass $f(s)>0$ on an ordered support, affiliation (the multivariate total positivity of order 2, or MTP$_2$ condition) means

$$
f(s\vee t)f(s\wedge t)\ge f(s)f(t),
$$

for any two signal vectors $s,t$, where $s\vee t$ and $s\wedge t$ take componentwise maxima and minima. For two binary signals, the requirement reduces to the cross-product inequality

$$
P(H,H)P(L,L)\ge P(H,L)P(L,H).
$$

In a continuously differentiable two-signal density that is strictly positive on a rectangular support, the log-supermodularity condition $\partial^2\log f(s_1,s_2)/(\partial s_1\partial s_2)\ge0$ is a convenient sufficient/equivalent local characterization under the regularity and support assumptions. One must not infer such a condition from the sign of a single sample covariance.

## 3. Worked example A: hidden common quality creates affiliation

Let $V\in\{0,100\}$ have prior probability $1/2$ for either value. Conditional on $V$, each of two signals $S_i\in\{L,H\}$ is correct with probability $.75$; the signals are conditionally independent. Then

$$
\begin{aligned}
P(H,H)&=\tfrac12(.75^2+.25^2)=.3125,\\
P(L,L)&=.3125,\\
P(H,L)&=P(L,H)=\tfrac12(.75\cdot.25+.25\cdot.75)=.1875.
\end{aligned}
$$

The affiliation inequality is $.3125^2\ge .1875^2$, strictly. Marginally $P(H)=.5$ and the joint high probability .3125 exceeds the independence benchmark .25. Conditional probability

$$
P(S_2=H\mid S_1=H)=.3125/.5=.625,
$$

whereas $P(S_2=H\mid S_1=L)=.1875/.5=.375$. Observing a favorable signal makes another favorable signal more probable. But the two signals are **not** independent in the unconditional distribution even though they are independent given $V$.

For a bidder with high signal, posterior probability that $V=100$ is $.75$. Learning the other signal was low reduces the posterior to $.5$; learning it was high raises it to $.9$. Thus winning when the rival's bid reveals a low signal can reduce conditional value—precisely the [winner's-curse](winners-curse.md) calculation. The example is synthetic, not estimated from field data.

## 4. Worked example B: a diagnostic for violation

Consider a joint distribution of two binary signals with $P(H,H)=.10$, $P(L,L)=.10$ and $P(H,L)=P(L,H)=.40$. This is a valid table because the four cells sum to one, but it violates affiliation: $.10(.10)=.01<.16=.40(.40)$. Conditional probabilities tell the same story:

$$
P(S_2=H\mid S_1=H)=.1/.5=.2,
\qquad P(S_2=H\mid S_1=L)=.4/.5=.8.
$$

A favorable first signal now makes a favorable second signal *less* likely. One cannot apply a revenue ranking derived for affiliated signals to this distribution. In multi-signal systems, checking all pairwise covariances is likewise insufficient to prove the full MTP$_2$ property.

## 5. Why dependence affects strategic bidding

Suppose the object's value for bidder $i$ is $v_i(S_i,S_{-i})$, increasing with relevant signals. A bidder who only observes $s_i$ must maximize expected profit using the conditional distribution $f(s_{-i}\mid s_i)$, not the unconditional distribution. Moreover the event of winning imposes inequalities on rivals' bidding signals, further truncating that distribution. For a first-price payment $b_i$, the objective is

$$
\Pi_i(b_i\mid s_i)=
\Pr(W_i\mid s_i,b_i)
\big[\mathbb E[v_i\mid s_i,W_i,b_i]-b_i\big].
$$

The winner probability, conditional value and information in price vary together with the bid. This explains why a blanket rule such as “bid the conditional mean” fails in many common-value settings. In an English auction, bidder dropout prices may transmit information not available in a sealed bid, though extracting it requires an equilibrium model. This is one reason [revenue equivalence](revenue-equivalence.md) can fail outside private-value assumptions.

## 6. Empirical tests and research design

Empirically, signals are rarely observed in full; auction data usually contain bids, identities, reserve prices and sometimes final resale values, not all private geological or cost assessments. Testing positive covariance of winning bids is not testing affiliation of **private signals**. Endogenous entry, common public announcements, selection, and dynamic learning can produce correlated bids even with conditionally independent underlying private information. Structural auction estimation requires a specified information model and credible identification assumptions; data on both winners and losers are often essential.

A laboratory experiment could randomize common-value draws and reveal private signals of known accuracy, then compare bidding and post-auction losses under different disclosure rules. However, student laboratory participants are not automatically representative of professional bidders managing real budgets. Public policy evaluation should separately consider revenue, allocation quality, information equity, collusion opportunities and the costs of disclosure.

### Derivation: why the two-binary-variable condition is especially transparent

For two binary signals, let the four cells be $a=P(HH)$, $b=P(HL)$, $c=P(LH)$ and $d=P(LL)$. The conditional probability of observing $S_2=H$ is $a/(a+b)$ after $S_1=H$, versus $c/(c+d)$ after $S_1=L$. With positive denominators,

$$
\frac{a}{a+b}\ge\frac{c}{c+d}
\quad\Longleftrightarrow\quad ad\ge bc.
$$

Thus the affiliation determinant corresponds exactly to monotone conditional high-signal probabilities in the **two-by-two** case. For many ordered categories, the lattice inequalities are more demanding than a single pairwise correlation. Discrete distributions with structural zeros need extra care because ratios may be undefined even when cross-product inequalities are meaningful.

In applications, the substantive content is a **joint information structure**: the auctioneer and analyst must say which information is commonly observed, which is private, what bidders know about other bidders' precision, and how public signals change that knowledge. Two bidders can hold beliefs correlated because they respond to the same news without an auction possessing the full Milgrom–Weber symmetry and affiliation conditions. An empirical analyst who observes only accepted bids may estimate a positively selected sample of signals; that is not an estimate of the original joint distribution.

## 7. Exercises with solutions

**Exercise 1.** Using the $0.3125/0.1875$ table, compute $\operatorname{Cov}(\mathbf1\{S_1=H\},\mathbf1\{S_2=H\})$. **Solution:** $P(H,H)-P(H)^2=.3125-.25=.0625$. This confirms positive covariance in this case; it is not, by itself, a general test for MTP$_2$ in higher dimensions.

**Exercise 2.** Suppose binary signal probabilities are $(HH,HL,LH,LL)=(.3,.2,.2,.3)$. Is this table affiliated? **Solution:** $.3(.3)=.09\ge.04=.2(.2)$, so yes in the two-binary-variable case. Marginals are $.5$; the high-high covariance is $.3-.25=.05$.

**Exercise 3.** Does sharing a noisy common macroeconomic forecast necessarily prove signals are affiliated? **Solution:** no. Depending on the joint dependence structure, transformations and additional private shocks, pairwise correlations may be positive while the required lattice inequalities fail. One must check a suitable joint distribution or a structural sufficient condition.

## 8. Sources and audit limitations

- [Milgrom and Weber (1982), *A Theory of Auctions and Competitive Bidding*](https://www.cs.princeton.edu/courses/archive/spr09/cos444/papers/milgrom_weber82.pdf): original model, affiliation and auction-format analysis; research copy consulted.
- [Nobel 2020 research background](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf): research synthesis and historical context.
- [Vickrey (1961)](https://doi.org/10.1111/j.1540-6261.1961.tb02789.x): earlier private-value auction foundation, not a statement of affiliation itself.

All probability tables are invented pedagogical examples and not empirical distributions. The claimed source lineage is checked at the publication level, but a full comparison of affiliation theorem hypotheses and a statistical replication remain to be done.
