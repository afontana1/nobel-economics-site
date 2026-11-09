---
slug: justified-envy
title: "Justified envy and priority-based school fairness"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2012]
---

# Justified envy and priority-based school fairness

## 1. Definition and normative scope

A student has **justified envy** of another student's school assignment when the envious student (a) prefers that school to their own assignment and (b) outranks someone placed there under the school's *official priority order*. This is a particular **procedural equity criterion**: nobody who is entitled to a higher-priority seat can be passed over for a lower-priority student who receives it. It is not a definition of equal access, equal educational outcomes, need-based justice, or envy-freeness without qualification.

In many school-choice systems students have different preferences and schools have legislated priorities: siblings, residence zones, disabilities, or other eligible claims. The mechanism must respect capacities and priorities without pretending that all schools are unrestricted commercial goods. Stable matching and the absence of justified envy are closely related in the standard fixed-priority model.

## 2. Formal criterion

Let $x_{ih}\in\{0,1\}$ indicate that student $i$ receives school $h$. Capacities satisfy $\sum_i x_{ih}\leq q_h$ and students satisfy $\sum_h x_{ih}\leq 1$. Let $\mu(i)$ be the assigned school or unmatched option. Define $i\succ_h j$ to mean that school $h$ gives student $i$ higher priority than student $j$.

An **envy witness** is a triple $(i,j,h)$ such that

$$
\mu(j)=h,\qquad h\succ_i\mu(i),\qquad i\succ_h j.
$$

The allocation is free of justified envy if *no such triple exists*. To obtain the usual stability equivalence, require also individual rationality and **non-wastefulness**: an eligible student must not prefer a school with an unfilled acceptable seat to their assigned option. Otherwise an empty seat can be a blocking opportunity without any lower-priority occupant to envy.

Strict preferences and priorities simplify the condition. With ties, an implementation must say whether two students are equal priority and whether ties are broken before calculating a violation. Normative objections to a tie-break should not be relabeled as mathematical violations under the tie-broken order.

## 3. Worked example: an avoidable violation

Two schools, North and South, each have capacity one. Ada and Ben both prefer North to South; North's priority is $A\succ_N B$. Suppose an immediate-acceptance procedure gives North to Ben because he listed it earlier in a processing queue while Ada gets South. Then Ada strictly prefers North, and North ranks Ada higher than Ben. The witness $(A,B,N)$ proves justified envy. A centralized mechanism respecting the fixed priority should not use processing order to violate the published priority rule.

Under student-proposing deferred acceptance, Ada and Ben both apply to North, North tentatively holds Ada, Ben applies to South, and the result is $A\mapsto N$, $B\mapsto S$. The envy witness disappears. Ben still envies Ada in the ordinary-language sense, but his envy is **not justified by priority**, since Ada outranks him at North.

## 4. A second example: no envy does not imply no waste

Suppose North has two seats, South one; Ada is assigned to South, Ben to North, and North's second seat stays empty. Ada prefers North to South and is eligible. There is no lower-priority student occupying the empty second seat, so a simple pairwise envy check might report zero violations. Nevertheless the allocation fails non-wastefulness: moving Ada to the empty seat makes her strictly better off without displacing anyone. This illustrates why stability is not merely an envy test and why school-capacity data must accompany pairwise priority checks.

For a fixed-priority model, the equivalence is straightforward: a blocking pair with a filled school corresponds to justified envy of a lower-priority occupant; a blocking pair with an empty seat corresponds to waste. Consequently

$$
\text{stable}\ \Longleftrightarrow\
\text{individually rational + no justified envy + non-wasteful},
$$

provided preferences, priorities, acceptability and capacity restrictions are defined in the standard way. This is a decomposition of a stability criterion, not a welfare or equal-opportunity theorem.

## 5. Measuring violations in actual assignment records

For each student $i$, form the set of schools $h$ strictly preferred to $\mu(i)$. For each such school, compare $i$ to the lowest-priority enrolled occupant. An apparent violation requires at least one occupant $j$ with $i\succ_h j$; record $(i,j,h)$ and the rule used. Compute the total number of *distinct students* with justified envy as well as the total number of witness triples, because a single student can envy several positions. In a large school system a useful normalized rate is

$$
E=\frac{\#\{i:\text{student } i\text{ has at least one witness}\}}{\#\{\text{participating students}\}}.
$$

That measure depends on observed rankings and rule definitions. If students are permitted to list only six schools, a missing listing may indicate a cap rather than indifference. Unobserved family preferences and late placement decisions can bias the result. It is also useful to count unused acceptable seats separately.

## 6. Equal priority and multiple criteria

Suppose two pupils have the same statutory priority tier at North. A publicly specified random lottery places Ben above Ada. Under the refined order $B\succ_N A$, Ada's disappointed preference is not justified envy under that **lottery-realized** priority. But an audit might separately report access by neighborhood, income or disability status and examine lottery design. Formal compliance with a lottery is not equivalent to democratic legitimacy or equality of opportunity.

With reserves, affirmative-action constraints or controlled choice, a school can have a more complex *choice function* rather than one unchanging priority list. A raw pairwise test can misclassify blocking unless it incorporates categories, feasibility and eligibility. If moving Ada into a seat would violate an independent legal quota, the simple swap test may not be valid; the correct stability concept must be stated for that policy domain.

## 7. Relationship to strategy and welfare

The absence of justified envy says nothing by itself about whether it was a dominant strategy for applicants to reveal true preferences. For student-proposing DA, incentive properties come from a separate theorem under suitable assumptions. A different matching procedure may respect priorities at the outcome yet induce strategic ranking. Nor does priority-based stability maximize student average utility; another assignment can increase total stated utility by overriding a priority, exactly why it can be *unacceptable* to families with entitlements.

These differences matter for policy comparisons. One might simultaneously report envy rate, unfilled-seat rate, travel time, first-choice rate, concentration measures, and post-enrollment outcomes. No single scalar collapses the legitimate trade-offs. Without an exogenous source of variation, a lower envy rate across years cannot establish a causal improvement in academic learning or student well-being.

## 8. Problems and solutions

**Problem A.** North has two seats occupied by Ben and Cy. Ada is assigned South but prefers North. North ranks Ada above Cy and below Ben. Does she have justified envy? **Solution:** yes; $(A,C,N)$ is a witness, despite Ada ranking below Ben.

**Problem B.** In Problem A, North has capacity three and leaves one place open. What additional condition fails? **Solution:** non-wastefulness; an eligible Ada who prefers North should not be assigned South while North has a free seat. There may simultaneously be justified envy and waste.

**Problem C.** Suppose 8 of 100 participants have at least one witness, and they generate 19 distinct triples. What is $E$? **Solution:** $E=8/100=0.08=8\%$; 19 is the number of witness triples, not the number of harmed students.

**Problem D.** Suppose a school has $B\sim_h A$ within a statutory tie class. Does $A$ automatically have justified envy if B gets the seat? **Solution:** no, the strict-priority relation $A\succ_h B$ is absent. A lottery or another tie policy may still merit separate fairness evaluation.

## 9. Sources and scholarly checks

- [Gale and Shapley (1962)](https://doi.org/10.1080/00029890.1962.11989827) provides the stability framework that generates the no-priority-blocking condition.
- [Abdulkadiroğlu and Sönmez (2003)](https://doi.org/10.1257/000282803322157061) analyze school-choice mechanisms and their flaws; their original AEA publication record was checked.
- [Roth (1984)](https://doi.org/10.1086/261272) motivates the distinct institutional problems of centralized matching.

See [deferred acceptance](deferred-acceptance.md), [stable matching](stable-matching.md), [matching markets](matching-markets.md), [strategy-proof matching](strategy-proof-matching.md), and [2012 Roth–Shapley](../chapters/2012.md). All school names and calculations are synthetic. The source records establish publication and broad research scope; the exact local legal priority rules and any empirical impacts of a real district policy require separate verification. **Substantial teaching revision; external review pending.**
