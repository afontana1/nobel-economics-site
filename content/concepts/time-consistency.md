---
slug: time-consistency
title: "Time consistency: why optimal plans can become incredible"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [2004, 1999]
---

# Time consistency: why optimal plans can become incredible

## The dynamic inconsistency problem

A policy is **time consistent** when the action prescribed for a future date remains optimal for the decision maker when that date arrives and private agents have responded to the earlier plan. **Time inconsistency** occurs when a plan that looked optimal ex ante creates an incentive to deviate ex post. The issue does not require corrupt intentions or irrational agents: it can arise with a perfectly stable social welfare objective because the incentive-relevant state changes after commitments and expectations form.

The classic monetary example begins with wage setters expecting a future price level. Once wages are fixed, a central bank that values unexpectedly high output may prefer a bit more inflation than it promised. But people anticipate this temptation; equilibrium can feature excessive expected and realized inflation without permanently higher output. The same logic arises with ex post taxation of sunk capital, government promises to protect creditors, patent policy after research investment, or rescue of institutions after risky behavior. A naive planner that ignores strategic private responses does not correctly solve the intertemporal problem.

## Research lineage and attribution

Kydland and Prescott (1977) developed the general inconsistency of optimal plans in dynamic economies with rational expectations; Barro and Gordon (1983) articulated a tractable rules/discretion monetary reputation model. Related credibility questions appear in Mundell's open-economy policy setting. These papers establish different points: dynamic inconsistency is the mechanism, inflation bias is one application, and reputation is a possible equilibrium discipline rather than an all-purpose guarantee. See the [2004 Nobel chapter](../chapters/2004.md), [policy commitment](policy-commitment.md), and [surprise supply](surprise-supply.md).

## A transparent inflation-bias game

Suppose output relative to its natural level is $x=\alpha(\pi-\pi^e)$, where $\pi$ is actual inflation, $\pi^e$ is private expected inflation and $\alpha>0$. The policymaker wants $x=k>0$ and zero inflation, minimizing

$$
L(\pi;\pi^e)=\frac12\pi^2+\frac\lambda2[\alpha(\pi-\pi^e)-k]^2,
$$

with $\lambda>0$. The policy authority chooses $\pi$ **after** expectations are set. Differentiating gives $\pi+\lambda\alpha[\alpha(\pi-\pi^e)-k]=0$, so its best response is

$$
\pi=\frac{\lambda\alpha^2\pi^e+\lambda\alpha k}{1+\lambda\alpha^2}.
$$

Under discretionary rational expectations, $\pi=\pi^e$ in the no-shock equilibrium, giving $\pi_D=\lambda\alpha k$. Then $x_D=0$: systematic surprises are impossible when everyone knows the rule of the game. If a *credible binding commitment* chooses inflation before expectations and can commit to it, $\pi^e=\pi$ and the planner minimizes $\frac12\pi^2+\frac\lambda2k^2$, choosing $\pi_C=0$. The potential gain from credible commitment is removal of the inflation bias, not a free permanent output gain.

## Worked example 1: equilibrium inflation bias

Let $\alpha=1$, $\lambda=2$ and $k=1$ (arbitrary normalized units). Discretion yields $\pi_D=2$. Because households anticipate it, $\pi^e=2$, hence $x=0$. Loss is $L_D=\tfrac12(2^2)+\tfrac22(0-1)^2=3$. Under credible commitment, $\pi_C=\pi^e=0$, $x=0$ and loss $L_C=1$. A two-unit welfare-loss reduction follows from the **constructed quadratic objective**, not an estimated cost of inflation in any country.

## Worked example 2: temptation after a zero-inflation promise

Suppose expectations were already fixed at $\pi^e=0$ with the same parameters. The policymaker's best response would be $\pi=(2\times1\times1)/(1+2)=2/3$. Output surprise is $x=2/3$, which moves toward the preferred target $k=1$. Private agents, however, will not systematically keep expecting zero if the government can repeatedly take this action. A genuine rule must change incentives or feasible choices; merely announcing a zero target does not substitute for commitment technology.

## Counterexamples and equilibrium qualifications

There is no inflation bias in this stripped-down model when $k=0$, since the policymaker has no motive to engineer positive unexpected output. The result also changes when cost-push shocks, unemployment insurance, fiscal pressures or imperfect information enter. A central bank that is extremely averse to inflation may reduce temptation but also respond differently to genuine recessions. Reputation in repeated games may sustain low inflation when the future value of credibility exceeds the one-period temptation, yet it can fail after a major shock or if political turnover shortens policymakers' horizons.

Ex post rescues create a similar structure: the government wants to promise not to bail out a bank to deter risk, but when failure threatens depositors it may prefer intervention. Credible resolution regimes, ex ante capital requirements and loss-bearing creditors try to alter that dynamic; commitments that are legally unenforceable may be ignored. Likewise, patents can encourage research ex ante but restrict follow-on use ex post. There is no single policy rule that automatically resolves every dynamic-inconsistency problem without a model of enforcement and information.

## Testing relevance and distribution

Empirically identifying inflation bias requires separating expectations from supply and demand shocks and changes in policy objectives. Inflation falls after central-bank reform may coincide with fiscal consolidation, global disinflation or imported price changes. Research designs compare institutional reform timing, inflation forecasts, bond yields and realized outcomes, while acknowledging selection into reform. Evidence of persistent inflation alone does not prove the Kydland–Prescott channel dominates seigniorage, fiscal shocks or external prices.

Commitment also redistributes risks: strict promises can benefit nominal creditors and savers but constrain stabilization in unemployment crises; flexible emergency clauses can protect households while weakening credibility. Welfare comparisons require an explicit loss function and realistic political institutions rather than the textbook quadratic alone. A policy rule may be valuable because it is observable and enforceable, or damaging if it prevents necessary state-contingent responses.

## Sources mapped to the claims

- [Kydland and Prescott (1977), *Rules Rather than Discretion*](https://doi.org/10.1086/260580): foundational dynamic-inconsistency result; original theoretical setting differs from the compact inflation game used here.
- [Barro and Gordon (1983), *Rules, Discretion and Reputation*](https://doi.org/10.1016/0304-3932(83)90051-X): monetary incentives and reputation in repeated interaction.
- [Barro and Gordon (1983), *A Positive Theory of Monetary Policy in a Natural Rate Model*](https://doi.org/10.1086/261167): related monetary inflation-bias application.

## Assessment — three solved tasks

**Exercise 1.** In the toy model set $\alpha=2$, $\lambda=1$ and $k=1/2$. **Solution:** $\pi_D=\lambda\alpha k=1$ and $x_D=0$ in a no-shock rational-expectations equilibrium.

**Exercise 2.** If $k=0$, what is the discretionary equilibrium? **Solution:** $\pi_D=0$ and $x_D=0$; there is no incentive to generate a surprise for an above-natural output target.

**Exercise 3.** Why is the ex post best response at $\pi^e=0$ not a sustainable constant-inflation equilibrium? **Solution:** private forecasters know the temptation and revise $\pi^e$ upward until actual equals expected inflation.

## Time-consistent policy can still be socially undesirable

A key conceptual distinction is between equilibrium and optimum. Discretion with rational expectations is **time consistent**: once $\pi^e$ is given, the policymaker's $\pi_D$ is a best response, and expectations correctly forecast the actual choice. Nonetheless, the resulting loss may exceed a credible commitment outcome. The inflation-bias result is therefore not simply that the government makes forecast errors. Rather, all participants coordinate on an equilibrium in which no participant has an incentive to deviate at the particular decision stage, even though an enforceable ex ante rule could benefit the public.

The model also assumes the authority seeks output above its natural level. That preference may represent political unemployment pressures, tax distortions or an unrealistic social target. If society instead wants to stabilize $x=0$, the inflation bias disappears. The result can reverse for alternative shock processes and loss asymmetries; researchers should not infer actual central-bank welfare motives merely from a positive average inflation rate. Real-world credibility analysis requires a carefully measured objective and a counterfactual feasible commitment mechanism.

## Editorial status

This is a **synthetic, unreviewed teaching derivation**. Parameter choices and welfare units are invented; the article does not claim a cross-country empirical test. Specialist review should assess historical attribution, state-contingent commitment, equilibrium selection and institutional feasibility.
