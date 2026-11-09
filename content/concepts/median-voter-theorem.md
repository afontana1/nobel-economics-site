---
slug: median-voter-theorem
title: "Median-voter theorem: single-peaked preferences and majority stability"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1994, 2005, 2007]
---

# Median-voter theorem: single-peaked preferences and majority stability

**Definition.** The **median-voter theorem** states that on a single policy dimension with single-peaked preferences and the usual pairwise majority rule, a policy at the median voter's ideal point can defeat every alternative in pairwise voting. It is a powerful **special-domain** result, not a universal prediction that elections always elect a moderate candidate. The relevant concepts are [social choice](social-choice.md), [independence of irrelevant alternatives](independence-of-irrelevant-alternatives.md), [public-goods provision](public-goods-provision.md) and [1994 game theory](../chapters/1994.md).

## 1. The preference restriction

Let policy $x$ vary on a real line (e.g. a tax rate or quantity of a publicly financed service). Each voter $i$ has an ideal point $m_i$. Preferences are **single-peaked** if moving away from $m_i$ in either direction never improves the voter's ranking. A convenient special case is $u_i(x)=-(x-m_i)^2$, but the theorem does not require that quadratic functional form or symmetric preferences. It requires each voter's utility or preference to attain one peak and decline as the policy moves away on either side.

Order the voters' peaks $m_{(1)}\le\cdots\le m_{(n)}$. With an odd number of voters and strict pairwise majority, the median peak is $m_{((n+1)/2)}$. The formal pairwise dominance condition for an odd electorate is

$$
\forall x\ne m_{((n+1)/2)}:\quad \#\{i:m_{((n+1)/2)}\succ_i x\}\ge (n+1)/2,
$$

where the count can include voters who rank the median option strictly above the challenger. This statement depends on single-peaked preferences and an odd, fully participating electorate, not on quadratic utilities. A majority of voters have ideal points weakly on each side of it. Single-peakedness implies that a proposed move away from the median, to either left or right, is opposed by at least half-plus-one of the electorate. The familiar theorem concerns sincere pairwise comparisons with fixed preferences and participation, not strategic candidate positioning with endogenous turnout or multidimensional platforms.

## 2. A constructive proof for five voters

Suppose five voters have ideal points $0,2,5,9,10$ along a spending scale. Their median is $5$. For any alternative $x<5$, the voters with peaks $5,9,10$ prefer 5 to $x$ because the alternative lies farther below their peaks along the same side (or moves in the opposite direction away from their peak). For any alternative $x>5$, the voters with peaks $0,2,5$ prefer 5 to $x$. In either case, 5 beats the proposed alternative by at least 3–2. It is therefore a **Condorcet winner** on this single-peaked domain.

In the quadratic example $u_i(x)=-(x-m_i)^2$, compare $x=5$ with $x=7$. Voters with peaks 0 and 2 prefer 5, the voter at 5 obviously prefers 5, and voters at 9 and 10 prefer 7. The median position wins 3–2. Against $x=3$, voters at 5,9,10 prefer 5, while those at 0 and 2 prefer 3. The outcome is again 3–2. The proof is not about averaging ideal points: their arithmetic mean is $(0+2+5+9+10)/5=5.2$, different from the median 5.

## 3. Why the theorem does not contradict Arrow

Arrow's impossibility theorem studies aggregation of unrestricted ordinal preference profiles and asks for a complete, transitive social ordering satisfying multiple axioms, including pairwise independence. The median-voter theorem **restricts the preference domain** to single-peaked orderings along one line. The excluded profiles include the three-voter preference cycle often used to show that majority may be intransitive. Consequently, majority voting is far more structured on the single-peaked domain.

This is a general lesson: impossibility theorems identify incompatible requirements under stated domains, while positive theorems may emerge when the environment becomes more restrictive. The existence of a median Condorcet winner does not imply every voting procedure selects it, since plurality, turnout requirements, districting and sequential agendas differ from sincere pairwise majority. Institutions remain important even if the median theorem's preference assumptions hold.

## 4. Application to the supply of a public service

Imagine citizens choosing a level $G$ of a locally provided service funded by a specified tax-sharing rule. Each person's preferred $G$ results from balancing marginal benefit against their perceived marginal tax burden. If all citizens' indirect preferences over $G$ are single-peaked, pairwise majority can select the median preferred quantity. This amount need **not** satisfy the [Samuelson efficiency condition](public-goods-provision.md), which sums all individuals' marginal benefits and compares the total with marginal resource cost.

For instance, citizens with unusually high benefits from flood protection may prefer more spending than the median, while citizens with unusually high tax shares may prefer less. Majority choice reflects the median peak under the theorem's rules, not the aggregate willingness-to-pay optimum. Thus a Condorcet-stable policy may be inefficient in a utilitarian cost–benefit sense, even though it is politically stable. Conversely, a theoretically efficient project can lose an election if it burdens a majority under the financing rule.

## 5. Multidimensional policies and cycling

Real policies almost always vary on multiple dimensions: a tax rate, the distribution of tax payments, public-service eligibility and geographic allocation. Voters can trade off these dimensions differently, and there may be no single ordering of all options on which everybody is single-peaked. Then the median of one coordinate need not be a majority winner for the full policy bundle. Multidimensional spatial voting can display cycles and agenda power even when individual preferences are smooth and each person has one ideal point in the plane.

Another challenge is preference intensity. Under simple majority, three voters with weak preferences can defeat two voters with very strong preferences; the median theorem uses *orderings*, not how much utility people gain or lose. This may be a sensible procedural norm for equal votes, but it does not solve the problem of interpersonal welfare measurement. The distinction between majority stability and normative optimality is central to [social welfare functions](social-welfare-function.md).

## 6. Candidate competition and empirical interpretation

A familiar extension imagines two office-seeking candidates who choose platforms and seek the support of a majority. Under restrictive assumptions about committed platforms, common voter locations, sincere choice, only two parties and no candidate-specific advantages, both may have incentives to converge toward the median policy. Once candidates have policy preferences, voters consider candidate quality, turnout is endogenous, coalitions are geographically segmented or elections involve more than two candidates, convergence need not follow.

The “median voter” in empirical research is itself difficult to identify. Reported policy preferences may shift after debates, ballot framing or exposure to a feasible proposal. The median of voters who turn out can differ from the median of eligible citizens. Representative institutions may weight districts rather than voters, and party nomination rules can select candidates before the general-election median is relevant. A test of median-voter predictions must define the electorate, issue space, comparison rule and the outcome being predicted.

## 7. Relationship to bargaining and constitutional choice

A stable pairwise majority choice may be useful for reducing cycles and agenda manipulation on a narrow policy domain, but it does not settle constitutional choices about minority rights or procedural fairness. Voting can impose external effects on citizens who do not participate or on future generations who cannot vote. Constitutions may impose supermajorities or judicial constraints precisely to limit some majority decisions, changing the theorem's implementation environment.

When the political problem is a public-good budget, the efficient quantity and the voting outcome must be analyzed separately. Mechanisms that elicit individual valuations, personalized taxes and willingness-to-pay information might improve allocative efficiency but can also affect legitimacy and incentives. A careful policy design may combine representative voting, cost–benefit evaluation and rights protections rather than treating median voting as the only relevant criterion.

## 8. Exercises with solutions

**A. Median.** What is the median of $0,2,5,9,10$? **Solution:** 5. The mean is 5.2, illustrating that the theorem is not about the mean.

**B. Two policies.** Using quadratic distance preferences, do 5 or 7 win? **Solution:** 5 wins 3–2 among voters with peaks 0,2,5,9,10.

**C. Aggregate efficiency.** Does a median-voter winner necessarily satisfy $\sum_i MB_i(G)=MC(G)$? **Solution:** no. Majority choice counts rankings, not the sum of marginal values; the result depends on the public-good financing shares and preferences.

## 9. Foundational references and limits

[Duncan Black (1948)](https://doi.org/10.1086/256633) is a landmark analysis of majority decision-making and the structured preference domain. [Arrow's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/arrow-lecture.pdf) clarifies the more general aggregation problem, and the [Stanford Encyclopedia social-choice entry](https://plato.stanford.edu/entries/social-choice/) discusses the assumptions of voting theorems. The five-voter distances and comparisons here are synthetic and independently checked. The result is a teaching theorem under idealized conditions, not an empirical claim that real electorates are one-dimensional or that any observed party position was caused by the median voter.
