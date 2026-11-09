---
slug: temporal-flexibility
title: "Temporal flexibility: schedule substitutability and pay penalties"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2023, 1992]
---

# Temporal flexibility: when availability is part of the job

**Definition.** Temporal flexibility is the ability to vary *when, where, or how continuously* work is supplied without a large loss in productivity or compensation. It is not simply working fewer hours. A task may require 40 hours in total yet be difficult to split across two workers or across distant times because of handoffs, urgent client communication, or coordination. The economic cost of flexibility depends on task technology and job organization, not only workers' preferences. This concept complements [nonlinear returns to hours](nonlinear-returns-to-hours.md) and [greedy jobs](greedy-jobs.md).

## 1. Separate hours from schedule characteristics

Let $H$ denote total hours, $a$ an index of availability at high-value times, and $\sigma$ an index of how easily workers can substitute for one another. Firm output may be represented by a teaching function $Q(H,a,\sigma)$ rather than $Q(H)$ alone. One possible reduced-form earnings schedule is

$$
Y(H,a)=w_0H+\kappa aH,
$$

where $w_0$ is compensation per hour of routine service and $\kappa$ a premium for required availability. This expression is **not** a general equilibrium wage equation; it isolates why equal measured hours can generate unequal remuneration. If the probability of being available for a deadline depends on hours, measured convex pay can emerge even with constant underlying task productivity.

Suppose a deadline arises with probability $p$, a missed deadline costs $L$, and the employee can credibly cover the event with probability $a$. Expected avoided loss is $pLa$. The firm's willingness to compensate for availability depends on the marginal value of $a$, while the worker's willingness depends on the disutility of unpredictable scheduling. Those incentives need not coincide. A firm may impose a rigid schedule even when socially costly if workers bear more disruption than the employer does.

## 2. Handoff costs and worker substitutability

Suppose a project yields baseline value $R$ if completed, while each handoff between workers adds coordination cost $k$. A single-worker assignment with no handoff yields $R$; a two-worker split with one handoff yields $R-k$. If a shared digital record, standardized routines or a team structure reduces handoff cost to $k'\ll k$, worker substitutability increases. The potential improvement is $k-k'$ per project, before accounting for software and training costs. This is why temporal flexibility can be a *production design* issue rather than an unavoidable individual choice.

An employer might still prefer one worker for accountability or confidentiality. A hospital shift requires safe transfers of care, not necessarily the absence of transfers; carefully designed protocols can make transfers effective. The gain from redesign varies enormously by task, and one cannot infer it from an industry label. Some customer-facing tasks reward repeated relationships with a specific person; other jobs are modular and can be distributed without large quality losses.

## 3. Synthetic availability and sharing example

For a split arrangement with gross output $R$, handoff cost $k$, system cost $m$, and worker schedule burden $d_S$, compare social benefit with solo work, which incurs burden $d_G$:

$$
W_{\mathrm{split}}=R-k-m-d_S,\qquad W_{\mathrm{solo}}=R-d_G.
$$

A project generates $1{,}000$ of gross revenue. Assigning two workers requires one handoff costing $90$ under the old system, while one worker requires no handoff. A scheduling platform cuts the handoff cost to $25$ but costs $30$ per project to operate. Net output under split work was $1{,}000-90=910$; after redesign it is $1{,}000-25-30=945$, a gain of $35$ relative to the previous split. The single-worker arrangement continues to generate $1{,}000$ before accounting for exhaustion, turnover risk, or personal schedule costs. Therefore the platform improves the **relative** attractiveness of sharing without proving sharing is always more productive than single-worker staffing.

Now suppose the single worker must be on call and experiences an equivalent personal schedule cost of $80$, while two workers share a total schedule cost of $20$. Social net benefit of the single-worker arrangement is $920$; before the platform the split earns $910-20=890$; after it earns $945-20=925$. Under these **constructed** costs, the redesigned split now slightly dominates single-worker staffing in total surplus. Employer profit may rank arrangements differently unless compensation reflects workers' personal costs. This distinction between the firm's objective and total welfare is central.

## 4. Connection to pay convexity and unequal care burdens

In some professions, long uninterrupted availability is rewarded disproportionately. Workers facing unpredictable caregiving obligations may choose jobs with predictable hours even when their skills could qualify them for more highly paid but inflexible roles. The result can be an earnings gap through occupational sorting, reduced promotions, and a lower within-occupation wage at shorter hours. Goldin's 2014 analysis emphasizes that making jobs more substitutable and less rigid can change the labor-market return to flexibility.

A policy that increases childcare availability could relax workers' schedule constraints without changing the production technology. A firm redesign that lowers handoff costs could change technology without changing home demands. Both may affect outcomes, but through different channels. They should be separately identified if one wants to evaluate policy. High pay for long hours does not mechanically imply that a worker's *marginal productivity* rises with hours; the firm may reward responsiveness, availability, or bargaining leverage. The distinction from [nonlinear returns to hours](nonlinear-returns-to-hours.md) prevents an earnings regression from masquerading as a technological explanation.

Households can be especially affected by sudden demands outside regular hours. A worker may be able to work 40 hours yet be unable to promise availability at an unknown evening hour. Flexible arrival times, predictable shifts, ability to swap, remote access and true job sharing are different interventions. Their effects should be evaluated individually. A schedule designated “flexible” by an employer may in fact mean unpredictability **for the worker**, not worker control.

## 5. Observational data and credible empirical design

To measure flexibility, collect actual timing and predictability of shifts, response expectations, commuting, childcare constraints, peer substitutability, career progression, job quality, earnings and turnover. Survey statements about schedule control can conflict with observed emails, calls, and shift changes, and tracking those records raises privacy concerns. Employer policy changes can provide evidence, but adoption is endogenous if firms modernize exactly when workers or customers change. Random allocation of scheduling tools to comparable teams may help; cross-team spillovers and management changes must be recognized.

An honest evaluation should report the treated group's average hours, hourly compensation, total earnings, promotion odds, absence, stress and service quality. Observed changes in aggregate wage gaps can be driven by selective entry or exit rather than individual pay changes. Access to redesigned jobs may be uneven by firm size or occupation; improvements in one sector may relocate the scheduling burden to subcontractors. Welfare analysis also needs to value informal care and personal time rather than treating them as zero-priced resources.

## 6. Counterexamples and solved exercises

**Counterexample A.** A job permits remote work on two days but requires workers to monitor messages at all hours. It may be location-flexible but not temporally flexible. An index equating the two dimensions would mismeasure the relevant constraint.

**Counterexample B.** A company reduces formal handoff costs, but its tasks require regulated certification held by only one person. Worker substitutability may remain low even with perfect documentation. The cost technology alone does not establish feasible replacement staffing.

**Exercise A.** A task with gross output $500$ requires one handoff. A system reduces handoff cost from $40$ to $15$ but adds operating expense $10$. What is the net improvement? **Solution:** $(40-15)-10=15$ per task.

**Exercise B.** A project is valued at $900$, and a worker's on-call disutility is $60$. Alternative job sharing costs the firm $45$ in handoffs and workers $10$ in disruption. Which arrangement yields greater social net output? **Solution:** solo $900-60=840$; shared $900-45-10=845$. Sharing wins by $5$ in this toy model, though it may require wages and institutions that make cooperation privately attractive.

**Exercise C.** If higher observed salaries for flexible workers reflect skill selection, can a regression coefficient on flexibility be interpreted causally? **Solution:** No. One needs identification of exogenous flexibility changes or a transparent design addressing sorting, measurement and simultaneous pay changes.

## 7. Research provenance and linked reading

[Goldin (2014), *A Grand Gender Convergence*](https://doi.org/10.1257/aer.104.4.1091), together with [Becker (1965), time allocation](https://doi.org/10.2307/2228949), supplies the core research context. The availability and handoff equations here are openly labeled pedagogical illustrations, not estimates or theorems attributed to Goldin. Empirical policy claims require actual schedule data, source verification and peer review. See [2023 Nobel chapter](../chapters/2023.md), [full income](full-income-time-allocation.md), [greedy jobs](greedy-jobs.md), [child penalties](child-penalty.md), and the [bibliography](../catalog/bibliography.md).
