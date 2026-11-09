---
slug: institutional-reform-commitment
title: "Institutional reform and commitment: enforcement, political incentives and financial stability"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2024]
---

# Institutional reform and commitment: enforcement, political incentives and financial stability

## 1. The institutional problem behind a reform announcement

Institutional reform can change formal rules governing contracts, ownership, bank resolution, regulation, fiscal capacity or public administration. The economic effect depends on **implementation credibility**, not simply whether a statute is enacted. A new supervisory authority may lack staff or access to information. A government may promise to protect minority investors but later have political incentives to favor connected claimants. A reform can change nominal legal rights without shifting effective bargaining power or reducing the cost of enforcement.

Besley and Persson analyze investments in fiscal and legal state capacity, emphasizing how policy incentives depend on political institutions and expected future control. Acemoglu, Johnson and Robinson study the relationship between economic and political institutions and persistence, while Kydland and Prescott illuminate time inconsistency. These are related but separate research lines. This article develops a simple capacity-investment model and applies it to bank resolution and creditor rights as teaching exercises, without claiming that institutional quality has one universal scalar measurement.

## 2. A political-investment model with a commitment wedge

Let a state choose legal enforcement investment $x\geq0$, which raises the expected value of lawful contracting by $a\sqrt{x}$. The resource cost is $x$. Suppose political fragmentation means only fraction $\theta$ of future public benefits is internalized by today's decision maker. A stylized objective is

$$
V(x)=\theta a\sqrt{x}-x,\qquad 0<\theta\leq1.
$$

The first-order condition $\theta a/(2\sqrt{x})=1$ gives $x^{P}=(\theta a/2)^2$. A planner internalizing all benefits chooses $x^{S}=(a/2)^2$. Hence the political equilibrium underinvests when $\theta<1$. The result requires the assumed concave benefit, linear cost, continuous choice and no other distortions; it is not an empirical estimate of how much a particular government spends on courts or supervisory data systems.

A constitutional arrangement, professional staffing rule or long-horizon budget may increase $\theta$ by making future returns more likely to matter to the current policymaker. But institutional delegation can have its own accountability costs. If technical agencies have weak public oversight, they may favor regulated firms or impose disproportionate costs on smaller market participants.

## 3. Bank regulation as a test of institutional credibility

A resolution law that says uninsured creditors will bear losses is not credible solely because those words are published. The country needs courts, records of liabilities, a payment-continuity process, accessible valuation expertise and the ability to coordinate across domestic and foreign jurisdictions. If an actual failure creates a large short-run political cost, authorities may be tempted to rescue claimants they previously said would bear losses. Investors' expectations then alter debt pricing and risk before the next crisis.

A stronger institutional commitment can sometimes involve *contingent discretion*: a rule may allow emergency guarantees when estimated contagion costs exceed a specified threshold, but require independent authorization, transparent reporting and eventual loss allocation. The quality of the system turns on the verifiability and enforceability of those conditions. Reform that protects depositors while imposing losses on subordinated creditors may have a different welfare and distributional effect from reform that protects every claimant.

## 4. Solved numerical cases and interpretation

**Case A — political underinvestment.** Take $a=4$, $\theta=0.5$. The political choice is $x^P=(0.5\cdot4/2)^2=1$, whereas a planner selects $x^S=(4/2)^2=4$. With the planner's full benefit metric, total surplus at $x=1$ is $4(1)-1=3$, while at $x=4$ it is $4(2)-4=4$. The toy model therefore predicts a 1-unit gain from additional investment in enforcement capacity.

**Case B — longer policy horizon.** If the political weight rises from $\theta=0.5$ to $0.75$ with $a=4$, optimal $x$ increases to $(0.75\cdot4/2)^2=2.25$. The change illustrates how stronger incentives to reap long-run benefits can raise legal-capacity spending; it does **not** prove a specific constitutional reform will increase the weight in that way.

## 5. Failure cases and policy boundaries

A convincing evaluation compares implementation outcomes—not only enacted laws—including case duration, enforceable recovery, supervisory response times, deposits access, bank funding spreads and public confidence. Prefer exogenous institutional reforms or staggered exposure to a common change, while addressing trends in financial depth and political stability. If reform timing follows a major crisis, a pre/post change in bank failures is difficult to interpret causally.

Measure effects across groups: small firms, uninsured depositors, foreign creditors and politically connected banks may be affected differently. For an instrument based on historical institutions, state the exclusion restriction and plausible competing pathways. Institutional reforms often interact with state capacity, so a single average treatment effect may conceal large and policy-relevant heterogeneity. Validate budget and staffing data against observed enforcement behavior.

## 6. Evidence, identification and validation design

**Exercise 1.** In $V(x)=\theta a\sqrt{x}-x$, set $a=6$, $\theta=1/3$. Compute $x^P$. **Solution:** $(\theta a/2)^2=(2/2)^2=1$.

**Exercise 2.** With the same $a=6$, find the planner optimum. **Solution:** $(6/2)^2=9$.

**Exercise 3.** A law states that uninsured creditors bear losses, but the government repeatedly guarantees them in a crisis. Which inference is justified? **Solution:** the ex ante commitment is weaker than the statute suggests; the observed exception by itself does not establish whether the rescue raised welfare without a counterfactual analysis.

## 7. Assessment problems and worked solutions

Formal reform can fail through evasion, underfunding, capture, poor information systems or political retaliation. Improved creditor enforcement can raise lending while also making some productive restructurings harder. A swift bank-resolution rule might protect payment continuity but shift large losses to pension funds or concentrated local savers. Welfare analysis must specify claim ownership, fiscal incidence and any effects on investment or public confidence.

The choice variable $x$ is abstract and combines many public inputs: courts, supervisors, tax administration, deposit recordkeeping and resolution capacity are not perfect substitutes. Countries cannot necessarily reproduce another country's law and obtain the same outcome. Legal origin or a reform date may proxy for different histories rather than a clean institutional treatment. Some informal institutions can substitute for weak courts, but they may also exclude outsiders or reinforce inequality.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Besley and Persson (2009), The Origins of State Capacity](https://doi.org/10.1257/aer.99.4.1218). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** Besley–Persson supports the conceptual connection between politics and investments in state capacity. The particular square-root payoff is an independently constructed teaching specialization, not an empirical estimate from their article.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2024.md).
- **Related articles:** [institutions](institutions.md); [credible commitment](credible-commitment.md); [institutional state capacity](institutional-state-capacity.md); [bank resolution](bank-resolution.md); [residual control rights](residual-control-rights.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
