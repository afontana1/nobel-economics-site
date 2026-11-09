---
slug: optimal-income-taxation
title: "Optimal income taxation: redistribution under private ability and behavioral responses"
status: substantial-first-pass-unreviewed
revision: v4.3
related_prize_years: [1996, 1998, 2010]
---

# Optimal income taxation: redistribution under private ability and behavioral responses

**Definition.** Optimal income-tax theory asks which tax and transfer schedule achieves a specified social objective when earnings respond to incentives and individuals' earning abilities are only imperfectly observable. The objective is not simply to maximize receipts or make taxes progressive. It is a *constrained* welfare problem involving equity, effort, participation, information, administration and fiscal feasibility. Consult [social welfare functions](social-welfare-function.md), [marginal tax rates](marginal-tax-rate.md), [deadweight loss](deadweight-loss.md) and the [1996 Mirrlees–Vickrey chapter](../chapters/1996.md).

## 1. The hidden-ability problem

An individual of ability $w$ can work $\ell$ hours, earn $z=w\ell$, and consume $c=z-T(z)$, where $T$ may be negative for low earners. The government observes earnings $z$, not necessarily $w$ or effort $\ell$. A pedagogical utility function is $u(c,\ell)=c-a\ell^{1+1/\epsilon}/(1+1/\epsilon)$, with $a>0$ and $\epsilon>0$. For a locally linear tax rate $t=T'(z)$, a worker choosing interior hours satisfies

$$
(1-t)w=a\ell^{1/\epsilon},\qquad
\ell=\left(\frac{(1-t)w}{a}\right)^\epsilon.
$$

Here $\epsilon$ is the uncompensated earnings elasticity only in this quasi-linear no-income-effect simplification. In more realistic settings labor choices respond through participation, hours, occupations, migration, taxable-income shifting and intertemporal decisions. An observed taxable-income elasticity may reflect avoidance and reporting rather than a change in actual production, a distinction important for welfare accounting.

## 2. A tractable worked labor-supply response

Let $w=20$, $a=15$ and $\epsilon=1/2$. At a marginal tax $t=0.25$, the first-order condition gives $\ell=[(0.75)(20)/15]^{1/2}=1$, earnings $z=20$, and tax receipts $tz=5$ if there is no tax-free allowance. At $t=0.36$, labor falls to $\sqrt{12.8/15}\approx0.92376$ and earnings to about 18.4752. Static receipts become $0.36\times18.4752\approx6.6511$. Revenue increases in this comparison, but by less than it would if labor stayed fixed at 20.

The example is **not** an optimal-tax calibration and should not be interpreted as evidence that a 36% rate is socially preferable. It fixes wages, ignores income effects and other taxes, and does not specify who receives revenue. Those ingredients determine whether additional receipts raise the chosen social welfare function. The goal of the example is to show the mechanical and behavioral components of changing a rate.

## 3. Incentive compatibility in a two-type economy

Suppose worker types have wages $w_L<w_H$. A policy offers consumption–earnings bundles $(c_L,z_L)$ and $(c_H,z_H)$. The authority can condition transfers on earnings but cannot label a person as a true type with certainty. Each type must prefer its intended bundle when accounting for the effort needed to earn the associated income:

$$
u(c_H,z_H/w_H)\ge u(c_L,z_L/w_H),\qquad
u(c_L,z_L/w_L)\ge u(c_H,z_H/w_L).
$$

These self-selection inequalities generate a trade-off between redistribution and incentive distortions. A high-ability worker may find it attractive to imitate a low-earnings worker if the latter receives a generous transfer. The planner can reduce that temptation by altering rewards to higher earnings, distorting some bundles, or designing additional verifiable conditions. This is the central information problem in the [Mirrlees (1971)](https://doi.org/10.2307/2296779) framework, distinct from a model where types can be directly taxed by ability.

## 4. Marginal rates, average rates and transfers

Tax schedules affect choices through local marginal retention rates $1-T'(z)$, while average tax burdens govern overall redistribution. A negative $T(z)$ at low earnings can coexist with high effective marginal rates where benefits phase out. Conversely, a top-income taxpayer may face a high marginal rate but a lower average rate because earlier income bands are taxed less. A revenue-neutral reform can alter work incentives even if a taxpayer's current total payment is unchanged.

Participation incentives are particularly important for workers who decide whether to enter employment at all. A refundable earned-income credit might subsidize entry but impose larger marginal rates during withdrawal. It can increase employment at one margin and reduce hours at another. A model assuming every person already works cannot adjudicate these extensive-margin effects. Nor does a statutory marginal rate alone measure avoidance, payroll taxes or eligibility loss from means-tested benefits. See [marginal versus average taxation](marginal-tax-rate.md).

## 5. A benchmark top-tax formula and its narrow scope

A useful *illustrative* high-income tax result is the formula

$$
\tau^*=\frac{1-g}{1-g+a e},
$$

where $a$ is a parameter describing the Pareto upper tail of earnings, $e$ is a relevant taxable-income elasticity, and $g$ is the average social marginal welfare weight placed on top earners in the specific derivation. With $g=0$, $a=2$ and $e=0.25$, the expression gives $\tau^*=1/(1+0.5)=2/3$. This is an optimal top *marginal* rate in a restricted model, not a universal recommendation to impose two-thirds taxation. Its derivation relies on a particular sufficient-statistics environment, the response of top earners, treatment of tax-avoidance externalities, and a chosen distributive objective.

The expression makes assumptions transparent: higher taxable-income responsiveness reduces the revenue-maximizing portion of a rate; lower welfare weight on high earners increases the redistributive case. In reality, wage bargaining, avoidance opportunities, income shifting across bases, location choices and employer responses affect the relevant elasticity. Administrative design can reduce some of those elasticities without reducing productive work, changing the formula's inputs and the policy conclusion.

## 6. The social budget and general-equilibrium effects

The authority faces a budget constraint linking tax receipts, transfers and government purchases. A reform that reduces labor supply might lower income-tax receipts while changing consumption-tax revenue, social insurance eligibility and public-service demand. A model with fixed pretax wages ignores general-equilibrium effects: taxes can alter human-capital investment, firm organization and bargaining. In a dynamic economy, the appropriate objective may value lifetime consumption and risk protection, not simply current after-tax income.

Redistribution may also provide insurance against shocks that individuals cannot fully insure privately. The optimal schedule can respond to family circumstances or disability, but using those characteristics raises fairness, privacy and administrative concerns. Effective policy must be legally implementable and politically sustainable. Economic models clarify incentive constraints, yet they cannot choose social weights or resolve questions about deservingness and rights through mathematics alone.

## 7. Empirical identification and sensitivity

Estimating how taxable income responds to tax rates is difficult when high rates, business cycles, deductions and reporting rules change together. Policy reforms offer variation, but anticipation and income shifting can contaminate event-window estimates. A tax elasticities literature distinguishes short-run timing responses from persistent occupational or production choices. Effective average and marginal rates must reflect deductions and benefit phaseouts, rather than relying on headline schedules alone.

A robust tax recommendation should disclose its welfare weights, behavioral elasticities, assumptions about incidence, revenue treatment, administrative cost and sensitivity to evasion or avoidance. Results from one country or tax reform may not transport to a different labor market. Even within one country, evidence about a small local rate change does not automatically identify the effects of a very large change to the entire schedule. The appropriate uncertainty interval for policy can be much wider than the standard error on one estimated elasticity.

## 8. Exercises and answers

**A. Labor supply.** With $w=20$, $a=15$, $\epsilon=1/2$, verify labor at $t=0.36$. **Solution:** $\ell=\sqrt{12.8/15}\approx0.92376$, producing earnings about 18.4752.

**B. Top-rate benchmark.** Compute the restricted-model expression when $a=2$, $e=.25$, $g=0$. **Solution:** $\tau=1/(1+.5)=2/3$. It is not a policy estimate.

**C. Incentive compatibility.** Why not give unlimited transfers to all low earners? **Solution:** high-ability workers might imitate low earners, participation incentives may change and the public budget is finite. Preferences, private information and incentive constraints matter.

## 9. Research sources and status

[Mirrlees (1971)](https://doi.org/10.2307/2296779) established a foundational optimal non-linear income-tax framework. [Diamond and Saez (2011)](https://doi.org/10.1257/jep.25.4.165) discuss how optimal tax mechanisms inform policy under implementation constraints. [Atkinson (1970)](https://doi.org/10.1016/0022-0531(70)90039-6) provides a framework for explicit inequality judgments. The labor-supply numbers and two-type incentive inequalities above are teaching reconstructions, not estimates from these papers. They are arithmetic-checked, but the complete general Mirrlees solution and empirical elasticities require specialist verification.
