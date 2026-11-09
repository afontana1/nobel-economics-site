---
slug: deferred-acceptance
title: "Deferred acceptance: algorithms, proofs, and market design"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2012]
---

# Deferred acceptance: algorithms, proofs, and market design

## 1. The problem the algorithm solves

**Deferred acceptance (DA)** is an iterative procedure for constructing a matching between two sides of a market. It is particularly valuable when a match requires *mutual consent*: a doctor cannot fill a residency that declines to accept the doctor, and a hospital cannot force a doctor to work there. Prices may be fixed, restricted, or simply absent. DA is not the same as an optimal transport algorithm maximizing an arbitrary numerical score: its principal guarantee is **stability relative to specified preferences and priorities**.

Gale and Shapley (1962) proved that stable matchings exist in their finite marriage and college-admissions environments and described the proposal algorithm. Roth's (1984) study connected matching mechanisms to the history of medical-residency markets. Subsequent school-choice work used DA to eliminate strategic vulnerabilities of several immediate-acceptance procedures. The implementation details and legal constraints in actual markets are not identical to the original mathematical model.

## 2. Exact model, timing, and admissibility

Let $S$ be a finite set of students and $H$ a finite set of schools with integer capacities $q_h\geq 0$. Student $i$ has a **strict** preference order $\succ_i$ over acceptable schools and an outside option $\varnothing$; each school $h$ has a **strict priority** order $\succ_h$ over students it finds acceptable. A matching $\mu$ sends each student to at most one school and assigns at most $q_h$ students to school $h$. We treat priority as a ranking used to decide claims, not as monetary willingness to pay.

A pair $(i,h)$ blocks $\mu$ when (i) student $i$ strictly prefers $h$ to $\mu(i)$ and (ii) either $h$ has an unfilled acceptable seat or it prefers $i$ to a currently assigned student. A matching is **stable** if it is individually rational, feasible, and has no such blocking pair. One can be stable without maximizing a cardinal sum of utilities: stability is a no-defection property, not a full welfare theorem.

**Student-proposing DA** proceeds as follows. Initially nobody holds an application. Every unmatched student applies to the highest school on their acceptable list that has not already rejected them. A school tentatively holds the highest-priority $q_h$ among all applications ever held or newly received and rejects the others. Rejected students apply again. When no rejected student has another acceptable school, tentative offers become final. Crucially, *acceptance is provisional*: a better applicant can displace a held student in a later round.

Because a student never reapplies to a school that rejected them, there are at most $\sum_i |H_i|$ proposals. Hence the finite algorithm terminates. This bound is a complexity argument, not a guarantee that computationally solving every richer matching-with-couples model is easy.

## 3. Worked example: a rejection chain

Three students Ada, Ben, and Cy seek one seat each at schools X, Y, and Z. Their acceptable preference lists are

$$
\begin{aligned}
\text{Ada: }&X\succ Y\succ Z,\\
\text{Ben: }&X\succ Z\succ Y,\\
\text{Cy: }&Y\succ X\succ Z.
\end{aligned}
$$

School priorities are $X:B\succ A\succ C$, $Y:A\succ C\succ B$, and $Z:C\succ B\succ A$. In round one Ada and Ben apply to X, while Cy applies to Y. X holds Ben and rejects Ada; Y holds Cy. In round two Ada applies to Y, which prefers her to Cy, so Cy is rejected. Cy then applies to X, loses to Ben, and finally applies to Z. The terminal matching is

$$
\mu(A)=Y,\qquad \mu(B)=X,\qquad \mu(C)=Z.
$$

Check stability rather than assuming it: Ada would rather be at X, but X ranks Ben ahead of Ada. Cy would rather be at Y or X, but Y ranks Ada ahead of Cy and X ranks Ben ahead of Cy. Ben is already at his favorite school. None of the three has a blocking pair. Notice why **immediate acceptance** differs: if Y permanently committed to Cy in the first round, its higher-priority Ada could no longer displace Cy; that alternative assignment could exhibit justified envy.

## 4. Why the algorithm is stable: the key invariant

A school's tentative set can only improve by its own priority order as applications arrive. Once school $h$ rejects $i$, by the termination date it holds $q_h$ applicants ranked above $i$ (or $i$ was unacceptable). If the final matching were blocked by $(i,h)$, student $i$ must have preferred $h$ to their final assignment, and therefore would have applied to $h$ before any less-preferred school. Their rejection establishes that $h$ has filled its seats with higher-priority students at termination, contradicting blocking. Individual rationality holds because applications are made only to acceptable schools and schools retain only acceptable students. The proof uses fixed priorities, irreversible rejection, and responsive seat filling; it must be adapted for arbitrary contract-choice functions.

The deeper **proposer-optimality** result says that student-proposing DA produces the student-best matching among *all* stable matchings, meaning each student weakly prefers it to their assignment at any other stable matching. It does **not** say the matching is each student's first choice, nor that every school's assignment is optimal for the school. The full lattice theorem requires the standard domain assumptions.

Under strict preferences and fixed responsive school priorities, truthful preference reporting is a weakly dominant strategy for the **proposing students**. A receiving school/program can sometimes benefit from manipulating its priorities or capacities. A school district cannot infer universal incentive compatibility for every stakeholder simply from using the word “deferred acceptance.”

## 5. Second worked example: stability versus a different objective

Suppose two students, Priya and Quinn, seek schools M and N, both with one seat. Priya prefers $M\succ N$; Quinn prefers $N\succ M$. The schools' priorities are $M:Q\succ P$ and $N:P\succ Q$. Student-proposing DA immediately assigns Priya to M and Quinn to N: each gets their top choice, so no blocking pair exists. School-proposing DA instead begins with M offering to Quinn and N offering to Priya, resulting in $P\mapsto N$, $Q\mapsto M$. The latter is also stable: Priya prefers M but M prefers Quinn, and Quinn prefers N but N prefers Priya. Thus **multiple stable assignments can exist**; the proposing side affects which stable outcome is selected.

If students assign cardinal values $10$ to their first choice and $0$ to their second, student total value is 20 in the first stable matching and 0 in the second. Those scores are invented and do not establish a social-welfare ranking when hospitals' utilities or public priorities are also relevant. The example makes the distributive stakes of proposer orientation transparent.

## 6. What breaks the simple theorem

- **Couples and complementarities:** a pair seeking two coordinated jobs may not possess a preference ranking representable as independent, responsive individual choices. Stability can fail to exist.
- **School priorities with ties:** a tie-breaking rule may create a stable matching for the *refined* priorities, while families may disagree about the normative fairness of the tie-break.
- **Different policy objectives:** reserve seats, diversity constraints, district boundaries, and sibling priorities change feasible sets. A naïve capacity-one proof need not apply.
- **Matching with contracts:** salary, specialty, shift, and other terms require hospital choice functions. Substitutability is central; fixed rankings alone may not capture the choice problem.
- **Strategic data:** submitted rankings can diverge from underlying preferences; schools may respond to enrollment rules by altering capacity or recruiting.

There is also a difference between *no justified envy under stated priorities* and fairness in a broader distributive sense. Priorities can be contested or unequal even when DA honors them perfectly.

## 7. Evaluation and empirical evidence

A serious evaluation should inspect submitted preference lists, actual assignment outcomes, applicant eligibility, wait lists, capacity changes, unmatched rates, district priorities, late moves and post-placement satisfaction. Re-running DA with alternative priority or capacity rules supports transparent **mechanical counterfactuals**, but cannot by itself identify how students or hospitals would change their reports under a new rule. Historical comparisons of matching systems need credible treatment of composition and policy changes, not just a higher share of first-choice assignments.

The literature on residency and school choice provides substantive institutional motivations; mathematical stability alone is not empirical proof that a reform improved welfare, educational achievement, equity, or labor-market retention. The last outcomes require linked data and identification designs.

## 8. Problems with worked solutions

**Problem A: proposal bound.** Four students each regard at most three schools as acceptable. What is the maximum number of applications? **Solution:** at most $4\times3=12$. A rejected student never re-applies to the same school; the bound holds despite displacements.

**Problem B: blocking pair.** In the first example, replace the final allocation by Ada–Z, Ben–X, Cy–Y. Is it stable? **Solution:** Ada prefers Y to Z and Y ranks Ada above its assigned Cy. Thus $(A,Y)$ blocks; the allocation is not stable.

**Problem C: seat added.** Add a second seat at X to the first example and keep priorities unchanged. What are the student-proposing assignments? **Solution:** round one X holds Ben and Ada, while Y holds Cy. Nobody is rejected: $A\mapsto X$, $B\mapsto X$, $C\mapsto Y$. This example is not a proof of a general comparative-statics theorem when priorities and constraints also change.

**Problem D: proposer choice.** In the two-student example, which side prefers its proposing-side outcome? **Solution:** students unanimously prefer the student-proposing allocation; schools unanimously prefer the school-proposing allocation, by the stated rankings. Neither side can get its universally preferred outcome simply by declaring the other side's stable result “inefficient.”

## 9. Sources, neighboring ideas, and outstanding checks

- **Primary theorem:** [Gale and Shapley (1962), *College Admissions and the Stability of Marriage*](https://doi.org/10.1080/00029890.1962.11989827), *American Mathematical Monthly* 69(1): 9–15. The journal record and attribution were checked.
- **Institutional account:** [Roth (1984), *The Evolution of the Labor Market for Medical Interns and Residents*](https://doi.org/10.1086/261272), *Journal of Political Economy* 92(6): 991–1016. Publisher record checked.
- **School assignment:** [Abdulkadiroğlu and Sönmez (2003), *School Choice: A Mechanism Design Approach*](https://doi.org/10.1257/000282803322157061), *American Economic Review* 93(3): 729–747. AEA abstract checked.
- **Extensions:** [Hatfield and Milgrom (2005), *Matching with Contracts*](https://doi.org/10.1257/0002828054825466). Conditions on hospital choice functions differ from simple priorities.

Read [stable matching](stable-matching.md), [strategy-proof matching](strategy-proof-matching.md), [matching with contracts](matching-with-contracts.md), [justified envy](justified-envy.md), [matching markets](matching-markets.md), and the [2012 prize chapter](../chapters/2012.md). All examples above are invented; quantitative findings have not been estimated from data. The lattice/strategy-proofness proofs and institutional claims await independent specialist review. **Editorial status: substantial teaching revision, unreviewed.**
