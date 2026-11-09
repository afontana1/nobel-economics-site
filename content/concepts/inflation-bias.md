---
slug: inflation-bias
title: "Inflation bias, discretion and credible commitment"
status: substantial-revision-unreviewed
revision: v3.2
related_prize_years: [2004, 1995, 2006]
---

# Inflation bias, discretion and credible commitment

## 1. The dynamic inconsistency problem

**Inflation bias** is the excess equilibrium inflation that can arise in a monetary-policy game when a discretionary policymaker has an incentive to exploit expected nominal rigidity, while private agents rationally anticipate that incentive. Kydland and Prescott (1977) established the general time-inconsistency problem; later monetary-policy formulations make the inflationary temptation especially transparent. The result is conditional on the policymaker's objective and the assumed expectations-augmented supply mechanism. It is not a theorem that all discretion produces high inflation or that rules are always socially superior.

The relevant timing is: a policy regime and private wage/price expectations are formed; after private contracts become hard to revise, a policymaker selects actual inflation; output responds to the inflation surprise; rational agents anticipate the policy selection when forming contracts. The inability to bind future decisions can make a socially optimal prior announcement unconvincing.

## 2. An explicit discretionary-policy game

Normalize socially desired inflation to zero. Let output relative to the natural benchmark be $x=\alpha(\pi-\pi^e)$, where $\alpha>0$ is the short-run surprise response. Suppose the policymaker minimizes

$$
L=\frac12\pi^2+\frac\lambda2(x-k)^2,
\qquad \lambda>0,\quad k>0.
$$

The output target $k$ is *above* the natural benchmark. This positive target distortion creates the temptation to surprise wage setters. Taking $\pi^e$ as given, differentiate:

$$
\frac{\partial L}{\partial\pi}=\pi+\lambda\alpha[\alpha(\pi-\pi^e)-k]=0.
$$

Solving the central bank's best response gives

$$
\pi^{BR}(\pi^e)=\frac{\lambda\alpha^2\pi^e+\lambda\alpha k}{1+\lambda\alpha^2}.
$$

Under rational expectations in a deterministic equilibrium, $\pi=\pi^e$ and therefore

$$
\pi^{D}=\lambda\alpha k,\qquad x^{D}=0.
$$

The bias is positive without permanent extra output. With $\lambda=.5$, $\alpha=2$ and $k=1.5$, discretionary equilibrium inflation is 1.5 in the model's inflation units and output is zero relative to natural output. The discretionary loss is $\tfrac12(1.5)^2+\tfrac{.5}{2}(0-1.5)^2=1.125+.5625=1.6875$. Every numerical quantity here is invented.

## 3. Commitment benchmark and welfare comparison

Suppose the policymaker can credibly commit before expectations form to a deterministic inflation number and the public anticipates it exactly. Then $\pi=\pi^e$, $x=0$, and the commitment authority minimizes $L=\pi^2/2+\lambda k^2/2$, choosing $\pi^C=0$. Its loss is $.5625$ for the numerical example, compared with 1.6875 under discretion. The difference of 1.125 is the model's equilibrium welfare cost of inflation bias.

The comparison relies on full credibility, no supply shocks and the specific output-target distortion. If $k=0$, the discretionary inflation bias disappears. If inflation itself offers insurance against a lower-bound constraint, or if stabilization responses to shocks are valuable, an inflexible zero-inflation rule may not be optimal. Kydland and Prescott's broader argument concerns dynamic inconsistency, not a universal prohibition on judgment or state-contingent policy.

## 4. Introducing a cost-push shock

Now suppose the economy follows $x=\alpha(\pi-\pi^e)+u$, where $u$ is a supply or productivity disturbance realized after expectation formation. The policymaker's first-order condition becomes

$$
\pi+\lambda\alpha[\alpha(\pi-\pi^e)+u-k]=0.
$$

Assuming a zero-mean shock independent of dated expectations, the equilibrium expected inflation remains $E\pi=\lambda\alpha k$. Solving for the response to a realized shock yields

$$
\pi=\lambda\alpha k-\frac{\lambda\alpha}{1+\lambda\alpha^2}u,
\qquad x=\frac{u}{1+\lambda\alpha^2}.
$$

A positive favorable supply shock $u$ permits higher output and lower inflation relative to the mean; an adverse shock raises inflation and depresses output. Note that this formula's shock coefficient is not a direct estimate of how a real central bank responds to oil prices; it follows from the assumed quadratic loss and linear supply curve.

## 5. Delegation, reputation and institutional credibility

Possible institutional responses include binding state-contingent rules, a more inflation-averse delegate, enforceable contracts, transparent targets, operational independence, and reputational relationships in repeated games. They work through different mechanisms. A central bank with a stronger inflation weight may reduce discretionary bias, but excessive inflation aversion can weaken stabilization of real shocks. Reputation can sustain low inflation if the benefit from future credibility exceeds the one-time temptation to deviate, but private information and political turnover can undermine this mechanism.

Policy rules must also specify contingencies: economic shocks, financial crises, measurement revisions and changes in fiscal support. A commitment mechanism can be credible yet flawed if it ignores unknown future states. At the opposite extreme, formal independence without accountable objectives may constrain public oversight. Institutional evaluation requires both inflation outcomes and costs borne by workers, debtors, savers and the fiscal authority.

## 6. Empirical interpretation

An economy with historically high inflation does not by itself validate this model. Inflation may stem from fiscal financing pressures, supply shortages, exchange-rate collapse, war or unstable monetary institutions. In the simple game, $k>0$ embodies an overambitious output target; researchers must explain why policymakers have that target and whether private actors perceive it. Direct identification is difficult because $\lambda$, $\alpha$, target distortions, expectations and policy instruments are not observed without error.

Time-series shifts after a central-bank reform may suggest institutional effects, but reforms often coincide with fiscal or exchange-rate changes. Cross-country comparisons face differences in legal enforcement, monetary sovereignty and shock exposure. Use policy announcements, credible institutional discontinuities, expectation surveys and structural models to test specific mechanisms instead of labeling any disinflation the triumph of commitment.

## 7. Solved assessment

**A. Bias.** With $\lambda=.8$, $\alpha=1.5$ and $k=2$, find discretionary inflation. **Solution:** $\pi^D=.8(1.5)(2)=2.4$, output surprise zero.

**B. No distortion.** If $k=0$, what is equilibrium inflation under certainty? **Solution:** Zero, regardless of positive $\lambda$ and $\alpha$; the extra output target creates bias.

**C. Policy response.** In the benchmark $\lambda=.5$, $\alpha=2$, shock $u=-1$, compute inflation and output. **Solution:** $\lambda\alpha/(1+\lambda\alpha^2)=1/3$, so $\pi=1.5+1/3\approx1.833$ and $x=-1/3$.

**D. Economic interpretation.** Is an independent central bank guaranteed to solve time inconsistency? **Solution:** No. Independence is an institutional arrangement whose effects depend on objectives, enforcement, fiscal dominance, public expectations and crisis contingencies.

## 8. A nonzero inflation target and changing output goals

If the central bank's preferred inflation rate is $\bar\pi$, replace the inflation-loss term by $(\pi-\bar\pi)^2/2$. The discretionary first-order condition becomes $(\pi-\bar\pi)+\lambda\alpha[\alpha(\pi-\pi^e)-k]=0$. In deterministic rational-expectations equilibrium, surprise output is zero, so

$$
\pi^D=\bar\pi+\lambda\alpha k.
$$

The bias **relative to the chosen inflation target** remains $\lambda\alpha k$. For $\bar\pi=2$, $\lambda=.5$, $\alpha=2$ and $k=1.5$, discretionary inflation is 3.5; the committed target remains 2. This isolates the inflationary temptation from the normative question of whether a 2% target is desirable. The optimal inflation target itself depends on menu costs, taxes, debt contracts, lower-bound risks and distributional welfare assumptions outside this game.

A second important distinction is between a true positive output target distortion and a policymaker's response to external shocks. Under $k=0$, the model has no systematic inflation bias, yet discretionary stabilization may still face a credible policy trade-off when $u\ne0$. Rules that eliminate surprise incentives need not forbid responding to observable states; well-designed history-dependent contingent policies may outperform a fixed inflation number.

## 9. Sources and further reading

- [Kydland and Prescott (1977), *Rules Rather than Discretion*](https://doi.org/10.1086/260580): foundational time-inconsistency argument; source record and abstract checked.
- [Barro and Gordon (1983), *Rules, Discretion and Reputation in a Model of Monetary Policy*](https://doi.org/10.1016/0304-3932(83)90051-X): canonical monetary reputation framework, not identical to the teaching loss function above.
- [Sargent (1982), *The Ends of Four Big Inflations*](https://www.nber.org/books-and-chapters/inflation-causes-and-effects/ends-four-big-inflations): historical policy-regime cases and fiscal considerations.

Read [time consistency](time-consistency.md), [policy commitment](policy-commitment.md), [expectations-augmented Phillips](expectations-augmented-phillips.md), [rational expectations](rational-expectations.md), and the [2004 Nobel chapter](../chapters/2004.md). All loss weights, shocks and targets are illustrative. No original historical inflation episode or empirical welfare cost has been replicated. **Status: substantial teaching revision, unreviewed.**
