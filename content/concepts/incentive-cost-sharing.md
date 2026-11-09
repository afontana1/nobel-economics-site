---
slug: incentive-cost-sharing
title: "Incentive cost sharing: lender monitoring, effort and risk allocation"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2014]
---

# Incentive cost sharing: lender monitoring, effort and risk allocation

## 1. Definition, origins and domain

**Contractual marginal incentives with risk and hidden effort, not a one-size-fits-all compensation rule** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

The incentive-cost-sharing problem concerns how a party bearing a fraction of realized costs or outcomes changes its hidden effort. In lending, the bank may choose how intensively to monitor a borrower, and a regulator or investor may choose how much monitoring cost to reimburse. The general trade-off between risk-bearing and incentives is familiar from principal–agent theory; it should not be equated with a specific banking paper or with a theorem that stronger bonuses always improve welfare.

## 2. A tractable linear monitoring contract

Consider a bank manager choosing unobservable monitoring effort $e\ge0$. Observable net receipts are $y=e+\epsilon$, with zero-mean shock $\epsilon$ of variance $\sigma^2$. Monitoring is personally costly, $c(e)=ke^2/2$. Investors pay the manager $w=a+by$, where $b$ is an incentive slope. Under risk-neutral utility, the manager maximizes $a+be-ke^2/2$, giving

$$
\frac{\partial U}{\partial e}=b-ke=0\quad\Rightarrow\quad e^*=b/k.
$$

The investor obtains expected output less compensation $e-(a+be)$, and chooses $a$ to satisfy manager participation $\bar U$. Substituting participation compensation $a+be-ke^2/2=\bar U$ gives total surplus $e-ke^2/2-\bar U$, maximized at efficient effort $e^{\mathrm{FB}}=1/k$. In a frictionless risk-neutral world the principal can set $b=1$. Real lending contracts contain risk, limited liability and multiple tasks, preventing this knife-edge conclusion from being universally useful.

Under CARA-normal utility, a common mean–variance certainty equivalent is

$$
CE=a+be-\frac{k e^2}{2}-\frac{\gamma b^2\sigma^2}{2}.
$$

Impose $CE\ge\bar U$, use $e=b/k$, and maximize the investor's expected surplus net of the manager's reservation certainty equivalent. The result is

$$
b^*=\frac{1}{1+\gamma k\sigma^2},\qquad e^*=\frac{b^*}{k}.
$$

This simplified Holmström–Milgrom-style model assumes a normally distributed observable signal, constant absolute risk aversion, and enforceable linear compensation. With $k=2$, $\gamma=0.5$, $\sigma^2=1$, $b^*=1/2$ and effort $e^*=1/4$, below first-best $1/2$. The wedge trades productive incentives against the risk premium borne by the manager.

## 3. Application to bank oversight

Suppose a bank reimbursed a share $s$ of its realized screening cost chooses screening intensity $e$. Its private marginal cost is $(1-s)ke$, so for a given marginal private screening benefit $v$, interior effort obeys $v=(1-s)ke$. Greater reimbursement, $s\uparrow$, raises effort in this precise formulation because the manager bears less marginal cost, **not** necessarily because it improves screening quality per public dollar. If the bank is instead paid a fraction of *cost savings* conditional on performance, the derivative is different. Contract language must specify which expense and which outcome is shared.

Cost-of-service compensation can encourage excessive expenditure, while high-powered profit incentives can encourage risk shifting or neglect of hard-to-measure borrower service. A bonus on short-run originations may lead to weak long-run underwriting if defaults arrive after the evaluation period. Multitask incentives are central: monitoring loan quality and producing loan volume may be substitutes in manager time.

## 4. Solved examples

**Example A — signal risk.** Setting $k=2,\gamma=0.5,\sigma^2=1$ gives $b^*=0.5$ and $e^*=0.25$. With a better signal $\sigma^2=0.25$, $b^*=1/(1+0.25)=0.8$ and $e^*=0.4$.

**Example B — reimbursement.** With $v=1$, $k=4$ and no reimbursement, $e=0.25$. At reimbursement $s=0.5$, private cost coefficient halves and $e=0.5$, assuming the same measurable benefit. This by itself does not calculate total social benefit or the tax cost of reimbursement.


## 5. Limitation and failure cases

A manager who can hide losses or alter risk exposure may increase reported returns without improving expected bank assets. Payment based on a noisy aggregate signal can induce undesirable risk-bearing or gaming. Some monitoring benefits appear only during rare crises, so performance incentives are especially vulnerable to short evaluation windows. Limited liability and bank guarantees can weaken downside incentives even if nominal equity stakes are substantial. A truthful actuarial signal and a fully contractible monitoring process would make many complicated schemes unnecessary, illustrating the model's domain of relevance.

## 6. Empirical identification, interpretation and application

Empirical evaluation should measure loan vintages, underwriting exceptions, default rates adjusted for borrower mix, compensation rules, clawbacks, manager turnover and the timing of losses. Random differences in pay formulas or supervisory reimbursement may identify behavior, but changes in borrower composition can contaminate simple loan-volume comparisons. Distributional issues include access to small businesses and communities where borrower screening is expensive. A high measured repayment rate is not itself evidence of efficient screening if it simply reflects lending only to safe incumbent borrowers.

**Welfare and distribution.** Incentive provision is a mechanism, not an ethical endorsement of any distribution of reward. A compensation rule can deliver efficient effort in a toy model while violating equity, legality or social priorities in the real institution, and those objectives must enter the appraisal explicitly. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** Set $\gamma=1,k=1,\sigma^2=3$. **Solution:** $b^*=1/(1+3)=0.25$, $e^*=0.25$.

**Exercise 2.** Improve signal variance from 3 to 1 in Exercise 1. **Solution:** $b^*=1/(1+1)=0.5$, doubling effort to 0.5 under the model.

**Exercise 3.** Why might high commission on loan originations reduce welfare? **Solution:** underwriting quality is an imperfectly observed task; incentives aimed solely at originations may shift effort away from verifying credit quality, even if loan volume increases.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Holmström and Milgrom (1991), Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design](https://doi.org/10.1093/jleo/7.special_issue.24). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Holmström and Milgrom (1991), general incentive framework](https://doi.org/10.1093/jleo/7.special_issue.24).
- **Nobel research connection:** [Prize-year 2014 teaching manuscript](../chapters/2014.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [principal agent](principal-agent.md); [moral hazard](moral-hazard.md); [delegated monitoring](delegated-monitoring.md); [incentive regulation](incentive-regulation.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r