---
slug: strategy-proof-matching
title: "Strategy-proof matching"
status: deep-revision-unreviewed
related_prize_years: [2012]
last_revised: 2026-11-08
---

# Strategy-proof matching: whose truthfulness is guaranteed?

## 1. Mechanism and incentive concept

A matching mechanism takes reported preferences or priorities and selects an allocation. It is **strategy-proof for one side** if each agent on that side weakly prefers telling the truth to every possible misreport, holding others' reports fixed. This is a *dominant-strategy* property. It is stronger than asserting truthful reporting is a Nash equilibrium for a particular population, and different from stability, which rules out mutually preferred blocking pairs. The classic **applicant-proposing deferred-acceptance** algorithm is strategy-proof for the proposing side under strict preferences and the standard one-to-one/two-sided model; the receiving side does not have the same general incentive guarantee.

The relevant roots are Gale–Shapley (1962) for deferred acceptance and Roth (1982) for stability and strategic incentives. See [stable matching](stable-matching.md), [matching with contracts](matching-with-contracts.md), [revelation principle](revelation-principle.md), and [2012 Roth–Shapley](../chapters/2012.md).

## 2. Algorithm, stability and proposer advantage

There are equally many applicants and programs (or unmatched outside options); preferences are strict, acceptable pairs are known, and each program has unit capacity. In each round, every unmatched applicant proposes to the highest-ranked program not yet tried. Each program tentatively holds its favorite proposal among new applicants and any incumbent, rejecting the rest. Applicants rejected in one round propose again. The process terminates because each applicant makes at most one proposal to each program.

The algorithm's outcome is **stable**: suppose applicant $a$ and program $p$ could block. Applicant $a$ prefers $p$ to its eventual match, so it must have applied to $p$ earlier. Program $p$ rejected $a$ (or held someone better), and its held applicant can only improve in its own ranking over subsequent rounds. Therefore $p$ cannot prefer $a$ to its eventual assignment, contradiction. For each fixed preference profile, the outcome is the best stable match for proposers under the standard model.

Applicant strategy-proofness is **not** established solely by this stability sketch. It requires an additional argument about proposals under false rankings; intuitive “truth wins because it is applicant-optimal among stable matches” is incomplete because a misreport changes the set of stable matches. The formal proof is in the matching literature. Moreover, one-sided strategy-proofness is not a guarantee against coordinated manipulation by agents on both sides, false identities, altered capacities, or nonstandard couples and school-priority constraints.

## 3. Worked example A: application and rejection chain

Applicants $a,b,c$ have preferences $a:X\succ Y\succ Z$, $b:X\succ Z\succ Y$, and $c:Y\succ X\succ Z$. Programs prefer $X:b\succ a\succ c$, $Y:a\succ c\succ b$, and $Z:c\succ b\succ a$.

Round 1: $a,b$ propose to X; X holds $b$ and rejects $a$. Applicant $c$ proposes to Y and is held. Round 2: $a$ proposes to Y; Y prefers $a$ to $c$, holds $a$ and rejects $c$. Round 3: $c$ proposes to X but loses to $b$. Round 4: $c$ proposes to Z and is accepted. Final allocation is

$$
\mu(a)=Y,\qquad \mu(b)=X,\qquad \mu(c)=Z.
$$

Check potential blocking pairs. Applicant $a$ wants X over Y, but X prefers $b$ to $a$. Applicant $b$ is at its first choice. Applicant $c$ prefers Y and X to Z, but Y prefers $a$ and X prefers $b$. No blocking pair exists. The outcome is stable and applicant-optimal among stable outcomes for these rankings. It is not necessarily optimal for every program.

## 4. Worked example B: a receiving-side manipulation

To show one-sided incentives matter, construct a three-by-three example. Applicants have preferences $a:X\succ Y\succ Z$, $b:X\succ Y\succ Z$, and $c:Y\succ X\succ Z$. True program rankings are $X:c\succ a\succ b$, $Y:a\succ c\succ b$, and $Z:a\succ b\succ c$. Under applicant-proposing deferred acceptance, the outcome is $a$ at X, $c$ at Y and $b$ at Z. (Trace: X first holds $a$ over $b$; Y first holds $c$; $b$ is rejected to Y and then Z.)

Now suppose program X **misreports** $c\succ b\succ a$ and other rankings stay truthful. Initially X holds $b$ instead of $a$. Applicant $a$ moves to Y, displaces $c$; applicant $c$ moves to X and displaces $b$; applicant $b$ eventually goes to Z. The resulting outcome is $c$ at X, $a$ at Y and $b$ at Z. Under its **true** ranking, X prefers $c$ to $a$: manipulating its reported ranking changes its assignment favorably. This concrete example shows why the result should be stated as proposer-side strategy-proofness, not “everyone should tell the truth.”

This receiving-side misreport illustration is an algorithmic outcome comparison; it is not a recommendation that hospitals manipulate rankings in actual centralized matches. Administrative rules, program responsibilities and preference reporting constraints may differ.

## 5. Unacceptable partners, ties, quotas and priorities

With incomplete preference lists, applicants can prefer remaining unmatched to some programs. The algorithm must not silently assign applicants to unacceptable positions. With strict priorities and simple capacities, school-proposing versus student-proposing algorithms have different incentive and welfare consequences. In school choice, programs often implement legally specified **priorities**, not utility-maximizing preferences. A stable allocation relative to priorities need not maximize a school's true payoff, because school welfare may not be an explicit objective.

Indifferences and lotteries create new incentive issues, because reporting tied ranks may be handled by random tie-breaks. With couples or complementary program staffing, standard properties can fail; see [matching with contracts](matching-with-contracts.md). With strategic capacities, a program can sometimes change the environment rather than just misreport its preference ranking. One should state **which reports are manipulable** before making any strategy-proofness claim.

## 6. Empirical evidence and practical evaluation

Evaluating a matching system requires data on submitted ranking lists, offer probabilities, capacities, unmatched applicants, contract terms, and ex-post satisfaction or retention. Submitted lists are not necessarily ground-truth preferences, and an observed absence of manipulation is not proof of dominant-strategy behavior. Researchers can check whether people respond to changes in mechanism rules, use simulations with elicited preferences, and test stability and distributional outcomes under plausible alternative rankings. Without external preference data, identifying truthful behavior can be very difficult.

Fairness is logically distinct from strategy-proofness. A strategy-proof mechanism can reproduce contested priorities, unequal school access, geographic disparities, or persistent segregation. Conversely, a mechanism that improves a measured welfare index might give some participants incentives to distort preferences. A serious implementation report must keep these objectives separate.

## 7. Exercises with solutions

**Exercise 1.** In example A, why is $(a,X)$ not a blocking pair? **Solution:** $a$ prefers X to Y, but X ranks its incumbent $b$ above $a$. Blocking requires both sides to prefer the alternative.

**Exercise 2.** In example B, what is X's true ranking of its truthful assignment versus manipulated assignment? **Solution:** truthful assignment $a$; manipulated assignment $c$; $c\succ a$ under X's true preferences, so the misreport is profitable.

**Exercise 3.** If an applicant reports only unacceptable programs, is deferred acceptance still guaranteed to assign it? **Solution:** no. It can remain unmatched. The algorithm does not turn an unacceptable assignment into acceptable utility.

## 8. Reading trail and remaining review

- [Gale and Shapley (1962), *College Admissions and the Stability of Marriage*](https://doi.org/10.2307/2312726): algorithm and stable existence; original article bibliographic record checked.
- [Roth (1982), *The Economics of Matching: Stability and Incentives*](https://doi.org/10.1287/moor.7.4.617): strategic revelation and impossibility of two-sided strategy-proof stable mechanisms on the usual domain, publisher abstract inspected.
- [Hatfield and Milgrom (2005)](https://doi.org/10.1257/0002828054825466): richer contract-level matching, not covered by the simple proof sketch.

All preference arrays and manipulation examples here are synthetic, not original published cases. Algorithm results are separately checked, but the exact strategic theorem's domain and institutional validity remain open to formal peer review.
