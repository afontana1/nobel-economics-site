---
slug: multitask-incentives
title: "Multitask incentives and performance-measure distortion"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2016]
---

# Multitask incentives and performance-measure distortion

## 1. The central problem

An employer may want an employee to perform several productive activities, even though only some are easy to measure and reward. **Multitask incentives** describe the way a contract changes the *allocation* of the employee's effort, not merely its total. Paying teachers only for standardized-test scores, technicians only for throughput or doctors only for billed visits can shift work away from quality, maintenance, mentoring or difficult patients. Holmström and Milgrom (1991) developed a formal treatment of how task interactions shape incentive pay, job design, ownership and monitoring.

The key insight differs from the generic statement that incentives “work”: if unmeasured effort creates important value, sharper rewards on measured output can make performance **worse** by distorting relative effort. The direction and size of this result depend on task technology, measurement precision, risk preferences and whether efforts are substitutes or complements.

## 2. Formal structure and a solvable effort model

Let $e_1$ denote effort on a measured task and $e_2$ effort on an unmeasured task. The worker earns wage $w=a+bY$, where $Y=e_1+\varepsilon$ is the measured index, $\mathbb E[\varepsilon]=0$, and $b\geq0$ is incentive strength. Suppose the worker also values task 2 intrinsically with intensity $\kappa>0$. The worker's expected utility, before risk costs, is

$$
\mathbb E[U]=a+be_1+\kappa e_2
-\tfrac12(e_1^2+e_2^2)-\rho e_1e_2,
$$

where $0<\rho<1$ represents substitution in the effort-cost function: doing one task raises the marginal cost of the other. Positive definiteness requires $|\rho|<1$. The interior first-order conditions are

$$
e_1+\rho e_2=b,\qquad
\rho e_1+e_2=\kappa.
$$

Solving the linear system yields

$$
e_1=\frac{b-\rho\kappa}{1-\rho^2},
\qquad e_2=\frac{\kappa-\rho b}{1-\rho^2}.
$$

Therefore $\partial e_2/\partial b=-\rho/(1-\rho^2)<0$ wherever both efforts remain positive. This is the **attention-substitution result**. At a boundary with $e_2=0$, the interior formulas no longer apply; a constrained optimum must replace them. The model is a transparent teaching reconstruction, not a verbatim formula from the 1991 paper.

## 3. Worked example: a stronger measured bonus reduces real value

Set $\rho=.5$ and $\kappa=2$. When the measurable-task bonus is $b=2$, the FOCs give $e_1=e_2=4/3$. Raising the bonus to $b=3$ gives $e_1=8/3$ and $e_2=2/3$. Measured production doubles, but the unmeasured effort is halved.

Suppose the employer's **true** gross value is $2e_1+5e_2$ and the real effort cost is $c(e_1,e_2)=.5(e_1^2+e_2^2)+.5e_1e_2$. At $b=2$, gross value is $28/3\approx9.333$, effort cost is $8/3\approx2.667$, and true net value is $20/3\approx6.667$. At $b=3$, gross value is $26/3\approx8.667$, effort cost is $14/3\approx4.667$, and true net value is **4**.

Thus raising the measured bonus improves the performance indicator $e_1$ but lowers total net productive value from about 6.667 to 4 in this constructed example. The effect is not a forecasting claim about teachers or doctors; it follows from the assumed relative task values and cost substitution.

## 4. Second example: measurement noise and risk

Suppose $Y=e_1+\varepsilon$ with $\operatorname{Var}(\varepsilon)=\sigma^2$. With constant absolute risk aversion and normally distributed noise, a certainty-equivalent approximation includes risk penalty $\frac12rb^2\sigma^2$ (using CARA–normal exactness under the usual assumptions). Holding effort fixed, the cost of exposing the worker to risk rises quadratically in $b$ and linearly in signal variance. If $r=.5$, $\sigma^2=4$, and $b=2$, the penalty is $\frac12(.5)(4)(4)=4$ utility units. At $b=3$, it becomes $\frac12(.5)(9)(4)=9$.

Risk can therefore favor a weaker bonus even if stronger monetary rewards raise measured-task effort. With correlated performance signals, an employer may reduce risk through better measurement or compare against common shocks; the **informativeness principle** helps identify which extra signals are worth incorporating. Risk aversion and task substitution are two different reasons why optimal contracts can use low-powered incentives.

## 5. A limitation: intrinsic rewards may move too

The model keeps $\kappa$ fixed as pay changes. In reality bonuses can change professional identity, morale, mission or the way staff value unmeasured duties. A change in $\kappa$ can strengthen or reverse the calculation. Task effort may also be **complementary** in production rather than substitute in disutility: mentoring could improve test scores, or routine maintenance could make more output possible. The sign of the welfare effect is not universal. A full account must model the principal's knowledge of productivity weights, both tasks' output mapping, participation constraints and the endogenous fixed wage $a$.

The principal might respond by measuring both tasks, making high-powered incentives conditional on verifiable quality floors, separating duties into different jobs or using a mix of group and individual incentives. But imperfect quality metrics can themselves be gamed; multiple indicators do not automatically solve the problem. A high-quality performance contract must specify what is observable, enforceable and causally linked to desirable output.

## 6. Institutional applications and empirical identification

In education, output metrics might include scores, class attendance, literacy and later progression, with unavoidable trade-offs among timing and measurement. In health care, patient case mix and severity make a raw treatment count a poor quality measure. In software, counting tickets may discourage refactoring; in procurement, rewarding low expenditure alone may reward poor specifications. None of these examples is sufficient evidence that incentive pay causes harm: they are hypotheses about displaced effort and metric manipulation.

Empirical research should examine both compensated and uncompensated tasks, not just the targeted metric. Randomized incentive changes or staggered policy rollouts can test effects, but treatment spillovers and selection of staff must be considered. Worker incentives, managerial monitoring and later downstream outcomes all matter for welfare evaluation.

## 6a. Job design and the noncontractible-task margin

A firm may respond to measurement limitations by changing *who* performs which tasks rather than just changing bonus rates. If separate workers can specialize in measurable output and unmeasured quality without creating large coordination costs, task separation can limit substitution within one worker's effort budget. But specialization can also remove valuable feedback: a nurse who monitors long-run patient well-being may notice treatment mistakes that a throughput specialist would overlook. The optimal boundaries of a job depend on information sharing and production complementarities as well as incentive pay.

A practical experimental design should record substitution **within** a day and across time. A one-quarter rise in sales can be purchased at the expense of customer retention the next year. Therefore analysts should prespecify both the performance indicator being rewarded and downstream measures that could deteriorate. A short-run bonus experiment with no reliable quality metric cannot establish a welfare improvement merely because measured output rose. The distinctive empirical prediction of multitask theory is the *joint movement of rewarded and neglected activities*, not a universally negative effect of every incentive bonus.

## 7. Questions with worked answers

**Problem A.** With $\rho=.5$, $\kappa=2$ and $b=2$, find efforts. **Solution:** $e_1=(2-1)/(.75)=4/3$; $e_2=(2-1)/(.75)=4/3$.

**Problem B.** Change $b$ to 3. **Solution:** $e_1=(3-1)/(.75)=8/3$ and $e_2=(2-1.5)/(.75)=2/3$.

**Problem C.** When does interior task-2 effort hit zero? **Solution:** $\kappa-\rho b=0$, so $b=\kappa/\rho=4$. For $b>4$ the nonnegative-effort constraint binds and the interior formulas are invalid.

**Problem D.** With CARA coefficient $r=.5$ and noise variance $\sigma^2=4$, find risk cost for $b=1$. **Solution:** $.5r b^2\sigma^2=1$ unit; it is 4 units at $b=2$.

## 8. Sources, attribution and linked chapters

- [Holmström and Milgrom (1991), *Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design*](https://doi.org/10.1093/jleo/7.special_issue.24), *Journal of Law, Economics, & Organization* 7: 24–52. Original journal and accessible author-hosted paper opening checked.
- [Holmström (1979), *Moral Hazard and Observability*](https://www.jstor.org/stable/3003320): agent incentives and informative signals.
- [Holmström and Milgrom (1987), *Aggregation and Linearity in the Provision of Intertemporal Incentives*](https://ideas.repec.org/a/ecm/emetrp/v55y1987i2p303-28.html): related dynamic linear-contract framework, not the 1991 multitask paper.

Cross-links: [principal–agent](principal-agent.md), [informativeness principle](informativeness-principle.md), [incentive compatibility](incentive-compatibility.md), [moral hazard](moral-hazard.md), [contract theory](contract-theory.md), and the [2016 Nobel chapter](../chapters/2016.md). Examples and value weights are invented; numerical arithmetic is independently checked by the release script. Full comparison with the paper's theorem assumptions and real-world empirical replication remain outstanding. **Status: substantial unreviewed teaching revision.**
