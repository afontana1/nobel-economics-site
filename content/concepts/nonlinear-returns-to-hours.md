---
slug: nonlinear-returns-to-hours
title: "Nonlinear returns to hours: pay convexity and occupational inequality"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2023, 1992]
---

# Nonlinear returns to hours: why schedules can affect hourly pay

**Definition.** Nonlinear returns to hours occur when earnings change more or less than proportionally with hours worked, holding other relevant factors fixed. *Convex* earnings with respect to hours mean that a worker's hourly compensation rises at longer hours; a linear wage contract pays the same hourly rate. Convexity can arise from client continuity, coordination, promotion rules, or selection into high-paying positions. Observing high salaries among long-hours workers does not by itself establish that another worker would earn more by increasing hours. See [temporal flexibility](temporal-flexibility.md), [greedy jobs](greedy-jobs.md), and the [2023 Nobel chapter](../chapters/2023.md).

## 1. Formalizing the earnings schedule

Consider the stylized reduced-form wage schedule

$$
Y(H)=aH^\gamma,\qquad H>0,\ a>0.
$$

Here $H$ is hours over the relevant measurement interval, $Y$ earnings from one occupation and $\gamma$ the elasticity of earnings with respect to hours. If $\gamma=1$, earnings are linear. If $\gamma>1$, earnings rise more than proportionally; average earnings per hour $Y/H=aH^{\gamma-1}$ rise with hours. With $0<\gamma<1$, average hourly pay falls. Marginal earnings and curvature are

$$
Y'(H)=a\gamma H^{\gamma-1},\qquad
Y''(H)=a\gamma(\gamma-1)H^{\gamma-2}.
$$

Thus $Y''>0$ if $\gamma>1$. This says nothing about worker utility: marginal disutility of labor can also be strongly convex, and a long-hours worker may sacrifice care, health or leisure. The function also abstracts from overtime laws, fixed work schedules, job ladders and multiple employers. The empirical elasticity can vary across segments of the hours distribution rather than remain a universal constant.

## 2. Numerical demonstration of nonlinear pay

Suppose a job pays $1{,}000$ per week at 40 hours and follows $Y(H)=1000(H/40)^{1.4}$. At 50 hours, earnings are $1000(1.25)^{1.4}\approx1{,}366.7$; at 30 hours, earnings are $1000(.75)^{1.4}\approx668.5$. Average pay rises from $25$ per hour at 40 hours to roughly $27.33$ at 50, but falls to roughly $22.28$ at 30. The extra 10 hours earn more than $250$ because the earnings schedule is convex.

Compare two otherwise identical workers. An arrangement of 40 hours each generates $2{,}000$ total earnings. A 50/30 split generates roughly $2{,}035.2$ while leaving aggregate weekly hours unchanged. This **constructed** comparison shows how firms and households can have incentives to concentrate paid hours even when total hours stay constant; it is not an argument that the unequal distribution maximizes social welfare. Individual burden, wage discrimination, and household care needs are excluded.

If the exponent were instead $.8$, the schedule would be concave: the 50/30 split would yield less than the 40/40 split. This reversal exposes the crucial assumption. For $\gamma=1$ both allocations yield the same total pay. One should not assume convexity for every occupation; many jobs have straight hourly wages and legally mandated overtime premiums that change the shape at thresholds.

## 3. Competing mechanisms for convex earnings

**Client continuity:** a single professional handling a case from start to finish may avoid handoffs and deliver more value than two workers splitting the work. **Availability premiums:** clients may pay for short-notice responses or services at specific times, not merely the total number of hours. **Tournament rewards:** promotions can assign a large salary jump to employees whose schedules permit unusual availability. **Team complementarity:** the productivity of one employee's hours depends on coordination with colleagues. **Fixed costs:** client onboarding or case management cost can make longer engagements profitable. Each mechanism has different policy implications: some are technological, others arise from organization or bargaining.

A more structural representation would allow outputs $Q(H,\sigma)$ to depend on hours $H$ and scheduling flexibility $\sigma$. Then a reduced-form $Y(H)$ estimated from workers selecting different $\sigma$ values combines two effects. Some workers choose longer hours because they have more productive client opportunities; others enter high-paying jobs that demand long shifts. Without within-job variation or credible exogenous schedule changes, observing a positive $\gamma-1$ is not enough to demonstrate a causal hourly pay premium.

## 4. The interaction with households and caregiving

Let household members allocate market hours $H_1$ and $H_2$ under a care requirement $C$. A convex earnings schedule can reward an asymmetric arrangement even if both are similarly skilled. If one worker supplies most care, that person may enter an occupation where temporal flexibility is cheap but the wage level is lower. A gap in earnings can then arise through occupational sorting, hours, promotions and nonlinear compensation, not solely differences in base hourly wages. Because the household's choice depends on bargaining and resources, identical income maximization need not represent both people's welfare.

The [full-income](full-income-time-allocation.md) approach values nonmarket time; [collective bargaining](collective-household-bargaining.md) incorporates distinct household preferences. Unpaid care and schedule rigidity can reinforce one another over careers, producing path dependence in promotions and experience. These mechanisms help explain why closing a simple hourly wage gap might not eliminate an earnings gap, yet they do not excuse discriminatory pay or unequal access to high-paying roles.

## 5. Empirical identification and interpretation

A convincing estimate requires earnings and hours measured over common periods, consistent treatment of salaried workers, overtime and bonuses, comparable occupations, and careful correction for selection into jobs. Total annual hours can conceal whether employers reward work during particular client deadlines. Data on schedule control, on-call expectations and team substitutability may help distinguish mechanisms. A fixed-effect regression can remove time-invariant worker traits but cannot automatically handle time-varying promotion or family shocks. Random schedule experiments or firm policy changes can help identify local effects when treatment is not simultaneously changing compensation or staffing.

Measure both the causal effect on individual wages and any general-equilibrium effect on firms' staffing models. Policies encouraging job sharing may reduce client handoff costs with better information systems, or they may fail if tasks require a single accountable professional. Costs borne by coworkers and customers matter, as do labor-protection rules, equity, and worker autonomy. Predictions should be occupation-specific, with no presumption that a low measured $\gamma$ is necessarily efficient or humane.

## 6. Counterexamples, boundary conditions and solved problems

**Counterexample A.** A salaried employee records 50 hours instead of 40 but receives the same weekly salary. The **realized** pay schedule over this range is flat: $\gamma\approx0$ if the model is forced locally, and average hourly pay falls. It is not evidence for convex rewards merely because the employee is in a high-earning occupation.

**Counterexample B.** A lawyer's earnings rise sharply at 50 hours because the worker receives a promotion, while an unpromoted lawyer doing 50 hours receives no premium. Cross-sectional nonlinearity may be a promotion-selection effect, not a within-person technology. A policy changing hours may not reproduce the observational premium.

**Exercise A.** If $Y(40)=800$ and $\gamma=1.5$, what is $Y(45)$? **Solution:** $800(45/40)^{1.5}\approx954.6$, above the linear prediction $900$.

**Exercise B.** Show the elasticity of average hourly pay. **Solution:** $\log(Y/H)=\log a+(\gamma-1)\log H$, so its elasticity with respect to hours is $\gamma-1$. For $\gamma=1.4$ it is $.4$, *conditional* on the specified schedule.

**Exercise C.** A policy makes handoffs costless, changing $\gamma$ from $1.4$ to $1$ at a fixed 40-hour weekly salary. What happens to the 50/30 pay advantage? **Solution:** it disappears in this toy model, because linear pay implies $Y(50)+Y(30)=2Y(40)$. This is not a guarantee that real firms can make handoffs costless.

## 7. References and academic-review boundaries

[Goldin (2014), *A Grand Gender Convergence: Its Last Chapter*](https://doi.org/10.1257/aer.104.4.1091) examines the importance of job organization and temporal flexibility; [Becker (1965)](https://doi.org/10.2307/2228949) provides time-allocation foundations. Publication and scope were checked; the power-law compensation schedule is an explicit pedagogical construction and does not assert that Goldin estimated a universal exponent. Further [temporal flexibility](temporal-flexibility.md), [greedy jobs](greedy-jobs.md), [2023 Nobel chapter](../chapters/2023.md), [bibliography](../catalog/bibliography.md). Independent empirical replication and specialist review remain outstanding.
