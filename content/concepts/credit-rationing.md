---
slug: credit-rationing
title: "Credit rationing: adverse selection, incentive effects and non-clearing rates"
status: substantive-revision-unreviewed
revision: v4.6
related_prize_years: [2001]
---

# Credit rationing: adverse selection, incentive effects and non-clearing rates

## 1. Definition, origins and domain

**Loan-market equilibrium with hidden information, not every cause of loan rejection** is the central scope of this article. The concept should be read as a conditional claim about agents, information, technologies and institutions rather than as a universal description of real financial systems. It is useful only when its timing, feasible contracts, repayment rules and relevant uncertainty have been specified. Economic outcomes may reflect several mechanisms at once; distinguishing them is essential for designing an informative test.

Credit rationing means some apparently willing borrowers cannot borrow at the going terms even though they might accept a higher quoted rate. In the Stiglitz–Weiss theory, higher interest charges can worsen the pool of borrowers or encourage risk taking, so the bank's expected return need not rise with its loan rate. Do not confuse this with a bank refusing a loan because a borrower is obviously unable to repay, a legally binding lending ceiling, or a temporary lack of cash. Those also restrict lending but may have very different empirical predictions.

## 2. Why a loan price is not an ordinary price

A lender advances one unit at date zero and requires promised repayment $1+r$ at date one. Let borrower project's payoff be random $Y$. With limited liability, lender receipts are $\min(Y,1+r)$ and borrower residual is $\max(Y-1-r,0)$. The bank's expected gross receipts conditional on an applicant pool $a(r)$ are

$$
B(r)=\mathbb{E}[\min(Y,1+r)\mid a(r)].
$$

Even holding the applicant pool fixed, receipts stop increasing once the repayment claim exceeds feasible successful cash flows. When $a(r)$ changes with the rate, safer borrowers can leave and riskier types can remain. Differentiating the conditional expectation formally involves both the direct payment derivative and changes in type weights. Thus $B'(r)$ can be negative; there is no unconditional theorem that a loan rate always clears credit demand.

Construct two project types. Safe borrowers pay $1.1$ for sure; risky borrowers pay $2.2$ with probability $1/2$ and zero otherwise. At promised repayment 1.1, the bank receives 1.1 from the safe type but only $0.5(1.1)=0.55$ in expectation from the risky type. Thus even identical *expected project returns* need not create identical lender receipts. In fact safe project expected return is 1.1 and risky is 1.1; with limited liability the lender receives 0.55 from the risky type at rate 10%. If the promised repayment becomes 1.4, safe borrowers cannot repay 1.4, while risky borrowers pay $0.5(1.4)=0.7$ in expectation. A lender might therefore refuse to expand lending at the higher rate. Specific participation and collateral constraints determine which type actually applies; the simple distribution alone does not pin down equilibrium selection.

## 3. Moral hazard versus selection

There are two distinct channels. With **selection**, a higher rate changes which privately informed borrower types apply. With **moral hazard**, an accepted borrower alters project risk after receiving funds. In a binary success model, the borrower's expected payoff from a risky action is $p_H(Y_H-1-r)$ when the success payoff exceeds debt, whereas a safe action yields $p_L(Y_L-1-r)$. The borrower chooses the riskier action if the first expression exceeds the second. As the interest rate increases, the comparison changes because the high-upside project retains a larger equity option. The sign depends on the payoff structure; it must be calculated rather than assumed.

Credit rationing can also arise from collateral constraints, lender equity scarcity, price controls or relationship-specific information. Observed rationing alone cannot identify which mechanism is active. Discriminatory lending and unequal access to information additionally raise distributional and legal questions beyond the benchmark model.

## 4. Solved examples

**Example A — equal project expectations, unequal debt recovery.** Both a sure 1.1 project and a 50%-chance 2.2 project have expected gross output 1.1. At repayment demand 1.1 the bank receives 1.1 from the safe project versus 0.55 from the risky project. Expected total productivity is not the same as expected lender receipts.

**Example B — a risky debt rate.** For a project paying 2 with probability 0.7 and zero otherwise, expected receipts at promised repayment 1.2 equal $0.7(1.2)=0.84$. A lender funding one unit at a required gross return 1.05 rejects it absent collateral or subsidy, even if borrowers say they would accept a yet higher coupon.


## 5. Counterexamples and equilibrium caution

If borrower quality is publicly observed and project effort contractible, competitive pricing can vary by risk type and this adverse-selection rationale disappears. If collateral fully secures a loan, increasing promised interest can have a more standard effect—although collateral itself changes opportunity costs and wealth distribution. A bank can still deny loans for balance-sheet or regulatory reasons. Nor does a declining bank return curve ensure *all* denied applicants are socially valuable: social surplus requires evaluating project outputs, funding costs and the borrower's outside option, not their willingness to sign a debt contract.

## 6. Empirical identification, interpretation and application

Research needs rejected applications as well as originated loans. Studies of only granted credit condition on lender selection and can confuse default probabilities with approval policy. Useful variation includes credit-score cutoffs, lender funding shocks, collateral changes and exogenous policy eligibility; each design has specific exclusion and anticipation problems. The key discriminating evidence is whether raising loan terms worsens selected risk conditional on other borrower characteristics, and whether loan supply remains constrained when lender funding changes independently of local demand.

**Welfare and distribution.** Equilibrium rationing is an outcome under specified private information and contract terms, not proof that lending to every rejected applicant raises welfare. A loan made to a badly designed project can waste resources even when its entrepreneur is willing to pay a high contractual interest rate. A model's private equilibrium and its social optimum can disagree because the model reallocates risks, creates spillovers or depends on incomplete contracts. Claims about real-world regulation require evidence on who bears losses, whose incentives change and whether unmodeled institutions respond.

**Practical research checklist.** State the precise estimand before looking at a time series or policy intervention: a depositor withdrawal response, a lender supply shift, a collateral-value sensitivity, a bank-manager effort response or a counterfactual welfare difference are not interchangeable. Report observation units, sample construction, contract maturity and measurement currency; explain how data distinguish borrower demand from lender supply and a correlation from a policy effect. Check preexisting trends, heterogeneous exposure, spillovers and changes in institutional rules. Where the available data do not identify a mechanism, present competing accounts rather than ranking them as if the problem were settled.

## 7. Assessment problems with worked solutions

**Exercise 1.** A borrower succeeds with probability 0.8 and repays at most 1.3 if successful. At contractual repayment 1.1, what does the lender expect? **Solution:** $0.8(1.1)=0.88$.

**Exercise 2.** In the equal-output example raise the promised repayment to 1.4. What are lender receipts from the risky project? **Solution:** $0.5(1.4)=0.7$; the safe project cannot fully pay 1.4. Whether it borrows depends on its contract and enforcement terms.

**Exercise 3.** Does a randomized credit-line offer identify the rate that clears the whole market? **Solution:** not automatically; it identifies an effect for the offer design and eligible applicants, potentially at one price and selection margin.

## 8. Research provenance and conceptual links

- **Main source and scope:** [Stiglitz and Weiss (1981), Credit Rationing in Markets with Imperfect Information](https://ideas.repec.org/a/aea/aecrev/v71y1981i3p393-410.html). The bibliographic/publication record was checked. The source motivates the economic mechanism; the arithmetic in this article is invented for instruction unless explicitly stated otherwise.
- **Companion reading:** [Stiglitz and Weiss (1981), AER bibliographic listing](https://ideas.repec.org/a/aea/aecrev/v71y1981i3p393-410.html).
- **Nobel research connection:** [Prize-year 2001 teaching manuscript](../chapters/2001.md), which provides broader context and additional references; compare source attributions rather than assuming that every displayed equation originated in the Nobel paper.
- **Related concepts:** [adverse selection](adverse-selection.md); [moral hazard](moral-hazard.md); [credit crunch](credit-crunch.md); [delegated monitoring](delegated-monitoring.md). These pages develop complementary assumptions or failure modes, not identical models.

**Editorial and verification status (v4.6):** Substantial first-pass teaching manuscript, not peer-reviewed. The source record, domain and selected numerical examples were checked; full derivations, translated historical claims, calibrations, empirical identification and generalizability have not been independently certified. The examples deliberately use hypothetical institutions, payoffs and parameter values and must not be interpreted as measured banking statistics. Publication references are offered for legitimate reading; copyrighted texts are not reproduced.
r