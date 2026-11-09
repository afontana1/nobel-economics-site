---
slug: common-knowledge
title: "Common knowledge: information partitions and agreement"
status: substantive-first-pass-unreviewed
revision: v5.1
related_prize_years: [2005, 1994]
---

# Common knowledge: information partitions and agreement

## What common knowledge means

An event is **common knowledge** when every participant knows it, everyone knows that everyone knows it, and this succession holds at every finite depth. Mutual knowledge (each person knows the event) is weaker. A public announcement observed by all can generate common knowledge only if the announcement and its delivery circumstances are themselves mutually understood. In a remote, unreliable communication network, acknowledgment messages may fail to produce the infinite hierarchy. This difference is important in auctions, bargaining, coordination and financial markets because behavior depends on beliefs about *other people's beliefs*, not only on facts.

Robert Aumann formalized this issue using information partitions, and his 1976 agreement theorem clarified an implication of a common prior. The notion is related to, but distinct from, the concept of equilibrium: common knowledge does not tell participants which actions they should take, and coordination may fail despite everyone sharing the same public observation. The [2005 chapter](../chapters/2005.md) relates Aumann's contribution to game theory; [correlated equilibrium](correlated-equilibrium.md) and [focal points](focal-points.md) examine other informational routes to coordination.

## The partition model

Let the finite state space be $\Omega$ and let $\Pi_i$ partition it into information cells for person $i$. At state $\omega$, person $i$ knows precisely that the true state lies in the cell $\Pi_i(\omega)$. Person $i$ knows event $E$ when that entire cell lies inside $E$. Define the knowledge operator and mutual-knowledge operator by

$$
K_i(E)=\{\omega:\Pi_i(\omega)\subseteq E\},\qquad K(E)=\bigcap_i K_i(E).
$$

Common knowledge at $\omega$ requires $\omega$ to belong to $E$, $K(E)$, $K(K(E))$, and every higher iteration. In a finite partition model it can equivalently be checked using the **common-knowledge component**: draw an edge between any two states placed in the same information cell by at least one player, then take the states reachable by paths. If every state in this connected component belongs to $E$, then $E$ is common knowledge at $\omega$. This is the transitive closure of the union of indistinguishability relations, not merely an intersection of what individuals observe.

## Solved example 1: everybody knows, but not commonly

Consider $\Omega=\{1,2,3,4\}$. Alice's information cells are $\{1,2\}$ and $\{3,4\}$; Ben's are $\{1\}$, $\{2,3\}$ and $\{4\}$. Let $E=\{1,2\}$ and suppose the true state is 1. Alice sees $\{1,2\}$, wholly inside $E$; Ben sees $\{1\}$, also inside $E$. Thus both know $E$. But at state 2 Ben cannot know $E$, because his cell contains 3. Alice at state 1 cannot exclude 2, so she cannot know that Ben knows $E$. The connected component of 1 links 1 to 2 (through Alice), 2 to 3 (through Ben), and 3 to 4 (through Alice): it includes the entire space. Therefore $E$ is **not** common knowledge at state 1. This illustrates the gap without appealing to vague social intuition.

## Deriving the agreement result

Give states a strictly positive common prior $p(\omega)$; define posteriors $p_i(A\mid\omega)$ by conditioning the common prior on each player's information cell. For an event $C$ that is a common-knowledge component, let player $i$'s posterior for $A$ take a constant value $a_i$ on every information cell meeting $C$. The law of total probability, weighting those cells by their common prior probabilities, implies

$$
P(A\mid C)=\sum_{D\subseteq C,\ D\in\Pi_i}P(A\mid D)P(D\mid C)=a_i.
$$

If each person's numerical posterior is common knowledge, then each is constant throughout $C$ and hence all $a_i$ equal the same $P(A\mid C)$. Aumann's **agreeing to disagree** theorem says that, under the stated common-prior and common-knowledge conditions, two people cannot have different commonly known posteriors for the same event. It does *not* say that arbitrary people, who may have different priors, different probability models, or no common understanding of others' announcements, must converge. Nor does it establish that truth can be inferred from market consensus.

## Solved example 2: information can differ yet the agreement condition binds

Take four equally likely states. Alice observes whether the state belongs to $\{1,2\}$ or $\{3,4\}$. Ben distinguishes $\{1,3\}$ from $\{2,4\}$. For $A=\{1,2\}$, Alice's posterior is 1 at state 1, while Ben's is $1/2$. Both calculations are individually rational. Their posterior values are **not** common knowledge: the shared reachability component contains all four states, across which Alice's posterior switches between 1 and 0. At the prior level both instead assign $P(A)=1/2$. Confusing knowledge of one's own posterior with common knowledge of both numbers would manufacture a false contradiction with Aumann's theorem.

## Failure cases and empirical interpretation

Theorem assumptions are demanding. Common priors are often a modelling simplification; people may disagree about fundamental likelihoods. Private devices, asymmetric language, ambiguous public messages and untrusted institutions can all destroy the common-knowledge structure. Experiments in higher-order belief reasoning must separately elicit what a participant knows and what they think another participant knows. Repeated surveys showing the same forecast do not prove infinitely nested common knowledge. Similarly, observing persistent disagreement does not alone refute Bayesian updating: the relevant posteriors may never have become commonly known.

Digital platforms sometimes publish simultaneous disclosures or public dashboards to create a visible reference point. Their efficacy depends on reach, access, credible timestamps and attention; a nominally public disclosure can be privately ignored. In trading, inference can be confounded by heterogeneous objectives, liquidity constraints and strategic reporting. A good empirical investigation would record the communication protocol and test how decisions change under public versus private signals, while checking that payoff incentives and signal precision stay constant.

## Source-to-claim map

- [Aumann (1976), *Agreeing to Disagree*](https://doi.org/10.1214/aos/1176343654): theorem about commonly known posteriors under a common prior.
- [Aumann (1987), *Correlated Equilibrium as an Expression of Bayesian Rationality*](https://ideas.repec.org/a/ecm/emetrp/v55y1987i1p1-18.html): information and Bayesian-rationality connection; not the proof source for the numeric examples.
- [Schelling (1960), *The Strategy of Conflict*](https://books.google.com/books?id=fkxixT_A7_UC): coordination context, rather than an information-partition theorem.

## Exercises and solutions

**Exercise 1.** If both players have the singleton partition, is every true event common knowledge? **Solution:** Yes. Every connected component is a singleton, so if the realized state lies in $E$, all levels of knowledge hold.

**Exercise 2.** In the first example, what changes if $E=\Omega$? **Solution:** Every information cell is contained in $E$, all higher iterations are $E$, and the event is common knowledge at every state.

**Exercise 3.** Two analysts report probabilities $0.7$ and $0.4$ for a recession. Why does this not automatically violate Aumann (1976)? **Solution:** They may lack a shared prior, or their posterior values may not be common knowledge, or the model's conditional probabilities may not be well defined on a positive-probability common-knowledge component.

## Editorial status

**Unreviewed teaching manuscript, revision v5.1.** The partition calculations are synthetic; theorem prerequisites and the distinction between mutual and common knowledge should be verified independently before publication as accepted scholarship.
