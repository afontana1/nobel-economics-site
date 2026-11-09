---
slug: wage-bargaining
title: "Wage bargaining: bilateral surplus, outside options and Nash shares"
status: substantial-first-pass-unreviewed
revision: v4.0
related_prize_years: [2010, 1994, 2006]
---

# Wage bargaining: how workers and firms divide a match surplus

**Definition.** Wage bargaining concerns the division of the productive gains from an employment match between worker and employer. It differs from a textbook competitive wage: search frictions, information, outside options, bargaining institutions and threats can leave a range of mutually acceptable wages. Nash bargaining provides a tractable division rule, not a universal observation that wages reflect a particular numerical “power” parameter. Connect to [search and matching](search-and-matching.md), [vacancy creation](vacancy-creation.md), [Hosios efficiency](hosios-condition.md), and the [2010 Nobel chapter](../chapters/2010.md).

## 1. Static surplus and Nash's asymmetric solution

Suppose the worker receives $w$ and would obtain $b$ without the job, while the firm generates output $y$ and would receive zero from not hiring. The worker gains $w-b$ and the firm $y-w$ from agreement. For $b\le w\le y$, weighted Nash bargaining maximizes

$$
\max_w (w-b)^\beta(y-w)^{1-\beta},\qquad 0<\beta<1.
$$

Take logs, differentiate and set the derivative to zero:

$$
\frac{\beta}{w-b}-\frac{1-\beta}{y-w}=0
\quad\Rightarrow\quad
w=b+\beta(y-b).
$$

Thus a worker with bargaining weight $\beta$ gets share $\beta$ of static surplus $y-b$. The result requires enforceable voluntary agreement, transferable payoffs, symmetric knowledge of productivity and disagreement values, and an interior bargain. If the outside option is worse than the unemployed flow $b$ because of liquidity or legal restrictions, the relevant disagreement payoff changes. A higher *observed wage share* of gross output is not automatically a higher $\beta$ because the worker's outside value and match-specific costs are also changing.

## 2. Worked static bargain and comparative statics

Let $y=100$, $b=40$, and $\beta=.4$. The formula gives wage $w=40+.4(60)=64$, worker gain $24$ and firm gain $36$. Their gains add to total surplus $60$. If bargaining weight increases to $.6$ while output and outside value remain fixed, $w=76$, worker gain $36$ and firm gain $24$. The pure sharing change leaves this match's joint surplus unchanged. In a full labor-market equilibrium it can change vacancy entry, employment and the opportunities of people who are not party to the bargain.

If output falls to $y=35<b=40$ in the static example, there is no mutually acceptable wage in $[b,y]$: a job may not form. It would be inconsistent to apply the interior formula blindly and interpret the resulting pay as a stable employment contract. Minimum wages, collective contracts or nonwage benefits can further change feasibility. The outside option can include unemployment benefits, alternative employers, household resources, migration or retraining, not simply the legally defined unemployment payment.

## 3. Why search models modify the wage equation

In a dynamic matching model, worker and firm bargain over the *discounted continuation values* of an employment relationship, not just one-period output. Let $J$ denote the filled-job surplus for a firm and $W-H$ the worker's value of employment over unemployment. Nash sharing over these values implies

$$
\beta J=(1-\beta)(W-H)
$$

under the normalized surplus-sharing convention; equivalently the worker captures fraction $\beta$ of total bilateral surplus. With constant productivity $y$, outside flow $b$, matching hazards and free entry into vacancies at flow cost $c$, one widely used stationary formulation yields

$$
w=(1-\beta)b+\beta(y+c\theta),\qquad \theta=V/U.
$$

The recruiting-cost term is not a bonus invented by algebra: it reflects the firm's replacement option in the bargaining structure. This formula requires the model's precise Bellman equations, free-entry assumption, and definition of worker outside value. It should not be transplanted into an economy with collective bargaining, rigid wages, search on the job, endogenous hours or vacancy costs sunk at a different time.

Free entry in the associated vacancy-creation model imposes

$$
\frac{c}{q(\theta)}=\frac{y-w}{r+s}.
$$

Together, the two equations determine a feasible equilibrium $\theta$ and wage; inserting any arbitrarily selected $\theta$ into the wage formula without checking free entry is **not** an equilibrium computation.

## 4. A dynamic example that checks both sides

Use synthetic values $r=.05$, $s=.04$, $A=.6$, matching exponent $\alpha=.5$, $c=.2$, $b=.6$, $y=.8$, and $\beta=.5$. Vacancy filling is $q=.6/\sqrt\theta$. Substituting the wage rule into free entry produces

$$
.1\theta+.03\sqrt\theta=.1.
$$

The positive solution is $\theta\approx.74164$. The equilibrium wage is $w=.5(.6)+.5(.8+.2\theta)\approx.77416$, firm match value $J=(.8-w)/.09\approx.28706$, and expected recruiting cost per hire $c/q\approx.28706$. Worker job finding is $f=.6\sqrt\theta\approx.51671$. These figures reconcile the wage and entry conditions, rather than showing only a static wage split. The numerical exercise does not calibrate actual U.S. labor markets.

If bargaining power increases while productivity is fixed, the direct wage effect is positive, but equilibrium tightness generally falls in this baseline because firm expected surplus shrinks. This may affect outsiders' job-finding hazard. The complete welfare comparison needs congestion and surplus externalities; see the [Hosios condition](hosios-condition.md).

## 5. Wage setting institutions and macroeconomic volatility

Real wages can be posted rather than explicitly negotiated. Employers may have wage-setting power if workers face switching costs or few offers; unions may negotiate wages and work rules jointly. Workers bargain over nonwage benefits such as safety, hours, flexibility and training, making a scalar wage insufficient to describe agreement. Heterogeneous workers may prefer risk sharing or job stability. When only the wage is flexible, the standard search model can exhibit implausibly small vacancy and unemployment responses to productivity shocks; Shimer (2005) is an important empirical and theoretical critique. Alternatives include wage norms, alternating offers, endogenous separations, or firms with heterogeneous productivity; none is automatically validated.

Workers may receive different pay for the same measured productivity because of discrimination, bargaining access or outside options. Those are positive descriptions of how institutions may work, not normative justifications. A policy changing bargaining rights can improve worker welfare while also affecting hiring; the sign of total employment effects is empirical and institution-specific. The representative bargaining parameter $\beta$ cannot be extracted simply as labor's aggregate income share. Identification calls for wage and outside-offer histories, search durations and plausible exogenous variation in bargaining environment.

## 6. Empirical design and counterexamples

A survey wage measure may exclude nonwage compensation, and output per employee need not equal marginal match output. Job-to-job mobility, negotiated promotions and unobserved worker quality induce selection. Matched employer–employee data can show within-firm wage changes but cannot alone identify the Nash bargaining parameter without a structural model and instruments for firm productivity and outside options. A natural experiment in bargaining law may change separation, hours and sorting as well as wages; reporting just average pay among the employed can hide selection. Selection mechanisms connect to [sample-selection models](sample-selection-models.md) and [difference-in-differences](difference-in-differences.md).

A counterexample is an employer with a binding posted wage that workers accept or reject individually. Even if the job produces surplus, there may be no bilateral Nash negotiation; assuming the static rule would mischaracterize incentives. Another is a firm with sunk relationship-specific training costs: the disagreement value after the investment differs from the value before it, creating hold-up and potentially inefficient training. See [general and specific training](general-and-specific-training.md) and [hold-up](hold-up-problem.md).

## 7. Solved problems

**Exercise A.** A match creates output $160$, the worker's outside payoff is $100$, and Nash weight is $.3$. What wage results? **Solution:** $w=100+.3(60)=118$. Worker gain is $18$; firm gain is $42$, their sum $60$.

**Exercise B.** Same values, but outside payoff rises to $120$. **Solution:** $w=120+.3(40)=132$. Higher outside opportunities can raise pay while reducing total surplus in the match; neither change can be interpreted as altered productivity.

**Exercise C.** In a dynamic matching model, an author reports $w=.75$, $y=.8$, $r+s=.1$, $c=.2$ and $q=.5$ and claims free-entry equilibrium. Is it consistent? **Solution:** filled-job value $(.8-.75)/.1=.5$, whereas $c/q=.4$. The free-entry equation does **not** hold. At least one asserted wage, hazard or primitive needs adjustment.

## 8. Sources and review limits

[John Nash (1950), *The Bargaining Problem*](https://doi.org/10.2307/1907266) supplies the static cooperative solution; [Mortensen and Pissarides (1994)](https://doi.org/10.2307/2297896) gives the search-job-creation research context; [Shimer (2005)](https://doi.org/10.1257/0002828053828572) critiques baseline cyclicality. Publication identities are verified, but the model and examples here are synthetic teaching reconstructions, not reproductions of the full papers' results. Empirical bargaining weights and policy effects remain unverified. Read [2010 Nobel chapter](../chapters/2010.md), [vacancy creation](vacancy-creation.md), [human capital](human-capital.md), and [bibliography](../catalog/bibliography.md).
