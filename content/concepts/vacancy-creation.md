---
slug: vacancy-creation
title: "Vacancy creation and the free-entry job-creation condition"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2010, 2006]
---

# Vacancy creation: from recruitment costs to equilibrium tightness

**Definition.** Vacancy creation is the decision by firms to post jobs and expend recruiting resources in anticipation of future productive matches. Unlike simply counting advertisements, a vacancy-creation model specifies the value of opening a position, the time until it fills, wages after hiring, separation risk, and an entry condition. The distinction is crucial: high unemployment and many vacancies can coexist, and a firm may post an advertisement but make no hire. This article extends [search and matching](search-and-matching.md), [wage bargaining](wage-bargaining.md), and the [Beveridge curve](beveridge-curve.md).

## 1. The accounting of a job and a vacant position

Work in continuous time and assume a job generates output flow $y$, pays wage $w$, and is destroyed at Poisson hazard $s$. With discount rate $r$, let $J$ denote the value of a filled job above its vacant continuation value, and $V_f$ the value of an unfilled recruiting position. Recruiting incurs flow cost $c$ and fills with hazard $q(\theta)$. The canonical Bellman equations are

$$
rJ=y-w+s(V_f-J),\qquad rV_f=-c+q(\theta)(J-V_f).
$$

If vacant positions can enter freely without an additional sunk license or fixed startup cost, competition drives $V_f$ toward zero. Then $J=(y-w)/(r+s)$ and $c=qJ$. The **free-entry condition** is

$$
\frac{c}{q(\theta)}=\frac{y-w}{r+s}.
$$

The left side is expected recruiting cost per filled match when the firm faces a constant filling hazard; the right side is discounted operating surplus from the match. If firms must pay a sunk opening cost, face hiring capacity constraints, or value their future vacancies differently after separation, this equality changes. The free-entry statement is a model boundary, not an empirical finding that all firms operate at zero accounting profits.

## 2. Why tighter markets make recruiting more expensive

Assume $M(U,V)=A U^\alpha V^{1-\alpha}$. With tightness $\theta=V/U$, a vacancy fills at $q(\theta)=A\theta^{-\alpha}$. Therefore $c/q=(c/A)\theta^\alpha$. More vacancies per worker raise expected recruiting cost per hire, even if the cost of keeping an individual posting open is unchanged. A recruiter that can outbid competitors, advertise more intensively, or hire from other firms may have its own $q$; the representative function is an approximation.

The firm can respond to a productivity increase by adding vacancies only if the added operating surplus compensates for recruiting costs and eventual wage effects. A wage set by bargaining is often written, under a specific Nash structure, as $w=(1-\beta)b+\beta(y+c\theta)$ where $b$ is the worker's unemployed flow value and $\beta$ its bargaining weight. Substitute into free entry:

$$
\frac{(r+s)c}{A}\theta^\alpha+\beta c\theta
=(1-\beta)(y-b).
$$

This nonlinear job-creation condition links productivity, recruitment costs, bargaining, and tightness. It has a unique positive solution in the textbook case with $y>b$, $c>0$, $0<\beta<1$, and standard powers. With $y\le b$, the simple model may not support positive vacancy creation. Holding $y$ fixed while imposing arbitrary wages is not consistent with this bargaining-and-entry equilibrium.

## 3. A fully reconciled numerical equilibrium

Take illustrative per-period values $r=.05$, $s=.04$, $A=.6$, $\alpha=.5$, $c=.2$, $y=.8$, $b=.6$, and $\beta=.5$. Put $x=\sqrt\theta$. Then the free-entry relation reduces to

$$
.03x+.1x^2=.1.
$$

Its positive solution $x=(-.03+\sqrt{.0409})/.2\approx.861187$ implies $\theta\approx.74164$. Vacancy filling is $q=.6/x\approx.69671$, job finding is $f=.6x\approx.51671$, and wage $w=.5(.6)+.5(.8+.2\theta)\approx.77416$. Compute $J=(.8-w)/(.05+.04)\approx.28706$. Independently, $c/q\approx.28706$: the two sides coincide up to rounding. That consistency matters; otherwise the stated vacancy count is not an equilibrium under the chosen primitives.

If labor force $L=10{,}000$ and separations are exogenous, steady unemployment is $u=s/(s+f)\approx.07185$, giving approximately 719 unemployed workers and $V=\theta U\approx533$ vacancies, subject to rounding. The model hires flow $fU$, approximately 371 workers per period, which is offset by separation flow $s(L-U)$. Vacancy stock and hire flow are **not** the same thing. These figures are constructed examples, not labor-market measurements.

## 4. Comparative statics, counterexamples and welfare

An increase in productivity $y$ raises the right side of the job-creation equation; at fixed $b,c,r,s,A,\beta$, equilibrium $\theta$ rises. Higher vacancy costs $c$ generally reduce $\theta$. A rise in the separation hazard shortens expected match duration, reducing the value of vacancy creation. The elasticity of hiring technology and the bargaining share jointly shape externalities. The [Hosios condition](hosios-condition.md) offers one constrained-efficiency benchmark, but vacancy subsidies can create congestion and displacement as well as job opportunities.

Consider a counterexample: an online platform increases duplicate postings from 100 to 200 without changing real recruitment capacity. Recorded vacancies double, but the value of a true position and its filling hazard may not change. This is not a real doubling of $V$ in the textbook model. Similarly, capital-intensive firms can operate with hiring bottlenecks, credit constraints or licensing rules that prevent free entry. Jobs also differ in hours, safety and wage progression; optimizing the number of vacancies alone ignores these dimensions of labor-market welfare.

A job can be destroyed endogenously when its realized match productivity falls below a continuation threshold. In such a model, the value of a filled job depends on an option to terminate, and job destruction covaries with aggregate shocks. The [Mortensen–Pissarides 1994 paper](https://doi.org/10.2307/2297896) explicitly develops job creation and destruction with idiosyncratic shocks. The exercise here holds destruction exogenous to isolate the recruiting condition; it must not be presented as the entire 1994 model.

## 5. Evidence, identification and policy

To measure vacancy creation, collect first-posted dates, posting intensity, recruiting expenditure, offer dates, hires, duration to fill, wages, and subsequent separation. A point-in-time ad count cannot measure the opportunity cost of recruiting or identify the entry decision. The firm's expected yield depends on business expectations; instrumenting vacancy creation with an incentive may identify a local response but can violate exclusion if the same incentive changes wages or productive output. Regional labor mobility creates interference: a local vacancy can recruit workers away from neighboring regions rather than reduce national unemployment.

A policy analyst should simulate both job-creation and [Beveridge-curve](beveridge-curve.md) responses, including transition dynamics and fiscal cost. A larger count of filled vacancies does not establish additional net employment if existing matches are displaced. Welfare also depends on new workers' earnings, travel time, job stability, and public spending. Distinguish model-equilibrium calculations from causal empirical effects, as explained in [external validity](external-validity.md).

## 6. Solved problems

**Problem A.** A vacant position costs $.30$ per month and fills at rate $.60$ per month. What is expected recruiting cost per fill under a constant Poisson hazard? **Solution:** $c/q=.30/.60=.50$ currency units; this is an expectation, not a promise every vacancy fills in exactly $1/.6$ months.

**Problem B.** With $y-w=.045$ and $r+s=.09$, what is a filled job worth? **Solution:** $J=.045/.09=.50$. A free-entry vacancy with $q=.6$ can sustain monthly recruiting cost $qJ=.30$; if $c=.40$, vacancy value is negative at the assumed wage and filling hazard.

**Problem C.** Suppose $q$ depends on advertising intensity $e$ as well as $\theta$, while firms can freely choose $e$. Does $c=qJ$ fully characterize optimal posting? **Solution:** No. Optimal $e$ requires an additional marginal cost–benefit condition. Holding $q$ fixed when recruiting intensity is endogenous would omit a decision variable.

## 7. Primary sources and limitations

[Mortensen and Pissarides (1994)](https://doi.org/10.2307/2297896), [Petrongolo and Pissarides (2001)](https://doi.org/10.1257/jel.39.2.390), and [Hosios (1990)](https://doi.org/10.2307/2297382) establish the scholarly context. Publication records have been checked; the synthetic equilibrium above has not been estimated from original labor data. Before policy use, check whether the time unit, worker outside option, separation process and vacancy definition match the institution under study. For further context see [2010 Nobel chapter](../chapters/2010.md), [human capital](human-capital.md), and the [bibliography](../catalog/bibliography.md).
