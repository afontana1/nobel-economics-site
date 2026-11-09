---
slug: moral-hazard
title: "Moral hazard and hidden action"
status: scholarly-editorial-revision-unreviewed
related_prize_years: [1996, 2001, 2014, 2016]
revision: v5.4
---

# Moral hazard: hidden action, insurance and incentive contracts

## Definition and the informational distinction

**Moral hazard** arises when an action affecting the distribution of outcomes is not fully observable, verifiable, or contractible, so risk sharing or other contractual protections change the agent's incentives. It is an economic term for an incentive problem, not a moral verdict. The timing is analytically important: an insurer may be unsure of a customer's health *before* enrollment ([adverse selection](adverse-selection.md)) and unsure of precaution or utilization *after* enrollment (moral hazard). A single claims correlation cannot separately identify these channels.

In [contract theory](contract-theory.md) and the [principal–agent problem](principal-agent.md), a principal selects a reward rule while an agent chooses an action. The principal may observe a noisy output, not the underlying effort. Both want some productive outcome, but they disagree about who bears effort costs and financial risk. Contract design consequently trades off incentives, risk-sharing, participation, information collection, and manipulation of measured performance. See also [incentive compatibility](incentive-compatibility.md) and the [2016 Nobel chapter](../chapters/2016.md).

## Hidden-action model and incentive compatibility

Let effort $e\in\{L,H\}$ be costly, with $c(H)>c(L)$. Output $y$ has probability distribution $f(y\mid e)$, and the principal pays an enforceable amount $w(y)$. If the agent has von Neumann–Morgenstern utility $u(w)-c(e)$, then the agent's expected utility when choosing action $e$ is

$$
U(e;w)=\sum_{y}f(y\mid e)u(w(y))-c(e).
$$

To **implement high effort**, the contract needs an incentive constraint $U(H;w)\ge U(L;w)$ *and* a participation constraint $U(H;w)\ge\bar U$, where $\bar U$ is the outside option. Weak inequality admits indifference; actual implementation may require a tie-breaking convention or strict slack. A principal maximizing expected profit additionally considers gross output less expected wages. If wages can be negative, the optimal contract might use penalties that are legally impossible under limited liability; if the worker is risk averse, placing all output risk on the worker usually has a welfare cost.

For continuous effort, the agent chooses $e$ to maximize $E[u(w(Y))\mid e]-c(e)$, and an **interior first-order condition** may be written

$$
\sum_y\frac{\partial f(y\mid e)}{\partial e}u(w(y))=c'(e).
$$

This is only a necessary condition unless the agent's global problem is concave or another sufficiency argument applies. First-order approaches to moral hazard cannot be used without checking the choice set, boundary optima and second-order conditions. When the principal sees an extra indicator informative about effort conditional on output, it may be possible to improve the incentive–insurance trade-off, as studied by Holmström (1979).

## Worked example 1: success bonus with participation

A project pays the principal 25 if successful and zero otherwise. High effort yields success probability .8 and costs the worker 3; low effort yields .4 and costs zero. Both parties are risk-neutral; the employee receives bonus $b$ upon success and no payment on failure. The worker compares high effort's expected utility $.8b-3$ with low effort's $.4b$. Therefore

$$
.8b-3\ge .4b\quad\Longleftrightarrow\quad b\ge 7.5.
$$

At $b=7.5$ the worker is **indifferent**, with expected utility 3 under either action. If the outside option is 2, participation is satisfied; if it is 4, this contract does **not** satisfy participation despite satisfying weak incentive compatibility. The principal's expected payoff conditional on high effort is $.8(25-7.5)=14$. Conditional on low effort it is $.4(25-7.5)=7$. Inducing high effort raises gross expected output by $(.8-.4)25=10$ and expected bonus expense by $(.8-.4)7.5=3$, an incremental principal payoff of 7 at this fixed contract. Adding worker effort cost 3, the social-output comparison is $20-3=17$ for high effort versus 10 for low effort, a total gain of 7.

Suppose the worker's outside option is instead 4, and no fixed wage is available. A bonus $b\ge 8.75$ makes high-effort participation hold: $.8(8.75)-3=4$. The incentive constraint holds strictly because $.8(8.75)-3=4$ exceeds $.4(8.75)=3.5$. At this bonus, expected principal profit under high effort is $20-7=13$. This calculation distinguishes solving a *particular contract-design feasibility problem* from solving an unconstrained optimum over all possible contracts.

## Worked example 2: deductible and prevention

Consider an insured loss of 100. Without precautions, its probability is .20; with precautions, it is .10, at a personal effort cost of 4. Suppose the insurer reimburses loss above a deductible $d$, the person is risk-neutral, and neither premium nor coverage changes with the action. The reduction in expected personal loss from taking precautions is $(.20-.10)d=.10d$. Taking care is attractive only when

$$
.10d\ge4\quad\Longleftrightarrow\quad d\ge40.
$$

At deductible 40 and careful behavior, the insurer's expected reimbursement is $.10(100-40)=6$. The insured person's expected retained loss is $.10(40)=4$, plus effort cost 4; total expected real resource cost is $6+4+4=14$. With no care, physical expected loss alone is $.20(100)=20$. Thus precaution lowers total expected resource cost by 6 in this **risk-neutral constructed example**. Premiums and insurance transfers must not be added to social cost again: they redistribute financing of the same physical loss.

This does not prove that a deductible of 40 is optimal for a risk-averse family or that it should be mandatory. The example omits income shocks, liquidity constraints, prevention heterogeneity, administrative expenses, and the fact that many types of treatment need not be avoidable or wasteful. A deductible can deter beneficial medical care as well as prevent unnecessary use.

## Multitask incentives and measurement

When a worker performs multiple tasks, incentives tied to one observed measure can reduce effort on an unmeasured task. For example, rewarding number of loan approvals may increase approvals while weakening screening quality. Even if approvals are accurately counted, the measure is incomplete. Holmström and Milgrom's multitask analysis explains why a relatively low-powered payment rule can be sensible where one dimension of effort is measurable and another is not. This is not a universal case for fixed salaries; the prediction depends on substitution among tasks, monitoring and the marginal value of each task.

Monitoring itself is not free. A signal about the agent's behavior is valuable only if it provides information relevant to improving the objective after accounting for its cost and how it changes equilibrium behavior. Some penalties are legally unenforceable; some targets provoke gaming. The supervisor's own incentives matter too: monitoring quality can deteriorate if auditors are rewarded only for identifying apparent violations.

## Identification and policy interpretation

Observed losses may reflect risk selection, hidden action, external shocks, measurement errors, or differences in access to services. An empirical test should ideally exploit a change in contractual incentives that does not simultaneously change the underlying applicant population, or explicitly model both changes. A deductible experiment measures effects of a *specific plan design* on utilization, out-of-pocket spending, health outcomes and selection; it is not a direct measure of an unobserved universal taste for caution.

Possible responses include bonuses, deductibles, co-insurance, reputation, staged payments, monitoring, audits, managerial discretion and owner residual claims. Each may be best in different information environments, and each has distributional costs. For constrained households, an incentive-compatible contract may be infeasible because the household cannot bear the required risk. Policy comparisons should account for efficiency, risk protection, fairness and enforcement together.

## Source-to-claim map

- [Holmström (1979), *Moral Hazard and Observability*](https://www.jstor.org/stable/3003320): formal principal–agent hidden-action problem and informational content of performance signals. The bonus and deductible numbers above are independent classroom constructions.
- [Holmström and Milgrom (1991), *Multitask Principal–Agent Analyses*](https://doi.org/10.1093/jleo/7.special_issue.24): task allocation and measurement problems with high-powered incentives.
- [2016 Nobel chapter](../chapters/2016.md): history and implications of contract theory; the chapter is not cited as a proof of the synthetic examples.

## Solved exercises

**Exercise 1.** If the bonus example's high-effort probability falls to $.5$, low effort remains $.4$ and high effort costs 3, what is the incentive threshold? **Solution:** $(.5-.4)b\ge3$, so $b\ge30$. A smaller productivity difference makes incentives more costly.

**Exercise 2.** With loss probability reduced from .30 to .20 through effort cost 5, what deductible induces effort for a risk-neutral insured? **Solution:** $(.30-.20)d\ge5$ gives $d\ge50$, ignoring contract constraints and premium responses.

**Exercise 3.** Why might more precise sales data worsen customer experience under a sales-only bonus? **Solution:** The contract can shift effort toward the newly measurable dimension even if service quality is valuable but unrewarded. Precision about one task is not equivalent to comprehensive measurement of output quality.

## Editorial status

**Version 5.4 — substantive editorial revision, not peer review.** The source lineage was checked against publisher records and examples were independently recalculated. General equilibrium effects, econometric identification, and the sufficiency of principal–agent first-order conditions remain outside the checks performed in this pass.
