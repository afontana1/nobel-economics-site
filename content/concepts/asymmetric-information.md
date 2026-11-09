---
slug: asymmetric-information
title: "Asymmetric information: selection, signals, monitoring and financial contracts"
status: substantive-first-pass-unreviewed
revision: v4.7
related_prize_years: [2001]
---

# Asymmetric information: selection, signals, monitoring and financial contracts

## 1. Definition and economic lineage

Asymmetric information means economic parties do not share the same relevant knowledge when they contract, trade or respond to incentives. It is not synonymous with false statements, irrationality, or a lack of public statistics. Akerlof's lemons model isolates hidden quality before trade; Spence's education signaling examines costly actions that can reveal type; Rothschild–Stiglitz and Stiglitz–Weiss develop insurance and credit allocation under hidden information; Holmström and related principal–agent theories study hidden effort after agreement. These models do not share identical timing, and replacing one mechanism with another changes their implications.

A sound analysis begins with a time line: nature draws a type, a principal offers terms, an agent privately chooses actions, observable outcomes arrive, and payments are enforced. Distinguish **adverse selection** (private type before contract), **moral hazard** (hidden action after contract), **signaling** (an informed party pays to convey information), and **screening** (an uninformed party designs an incentive-compatible menu). Different policy tools—disclosure, verification, warranties, collateral, experience ratings, monitoring and contingent bonuses—target different failures.

## 2. A simple adverse-selection equilibrium and its limits

Suppose used goods have quality $q\in[0,1]$, known by the seller but not the buyer. If seller cost of giving up the good is $q$ and buyer value is $vq$ for constant $v>1$, buyers willing to purchase from all owners whose seller reservation cost is at most price $P$ face average quality $E[q\mid q\leq P]$. Under a uniform quality distribution and $P\leq1$, that average is $P/2$. A risk-neutral buyer's maximum price is then $vP/2$. For $v<2$, the right side is below $P$ for every positive $P$, so the simple competitive candidate unravels rather than sustaining the full-quality market.

$$
P\leq v\,E[q\mid q\leq P]=\frac{vP}{2}.
$$

This conditional calculation illustrates **endogenous selection into trade**. It is not a universal theorem that every market with hidden quality collapses. Warranties, certification, repeat trading, relationships and institutions can change the selection set and information available to buyers. The model's economic argument concerns the feedback between price, sellers' participation and buyers' expected quality—not merely the observation that some products are bad.

## 3. Screening, incentives and the promised payment

In lending, a bank may observe an applicant's credit score but not the riskiness of the project or effort chosen after funding. The lender's expected repayment is the expectation of actual **recoverable** payment, not the contractual coupon. With limited liability and success payoff $Y$, a one-period loan promising $R$ to the bank returns $\min(Y,R)$ rather than $R$ in all states. The bank's expected return can be nonmonotone in $R$ if loan terms change borrower composition or subsequent risk-taking.

For screening, write utility for type $\theta$ choosing contract $k$ as $U(\theta,k)$. A menu designed for types $\theta_L$ and $\theta_H$ is incentive compatible only if

$$
U(\theta_L,L)\geq U(\theta_L,H),\qquad U(\theta_H,H)\geq U(\theta_H,L).
$$

These inequalities are restrictions on *choices*, not automatically evidence that everyone has been treated fairly. Individual rationality additionally requires each participating type to prefer its assigned contract to the outside option. In dynamic relationships, firms can use repeated interactions or collateral to reduce information costs, but such screening can also exclude borrowers with few assets even when their investment projects have high social return.

## 4. Solved numerical cases and interpretation

**Case A — lemons with trading unraveling.** Let $v=1.5$ and quality be uniform from zero to one. At tentative price $P=0.8$, only sellers with quality at most 0.8 accept in the toy model; average quality is 0.4. Buyers then value the offered pool at $1.5(0.4)=0.6$, below the asked price 0.8. Sellers withdrawing changes buyer beliefs and can prompt additional price reductions. This is an endogenous equilibrium argument rather than a complaint about bad quality.

**Case B — a checking signal.** Two borrower types have project repayment probabilities 0.9 and 0.5. At promised repayment 100 with no collateral, lender expected receipts are respectively 90 and 50. A bank that prices both types as though they were average under a pooled loan is exposed to selection if safer types refuse the resulting rate. Reporting the two expectations alone does not establish the equilibrium mix; borrower participation and funding costs must also be modeled.

## 5. Failure cases and policy boundaries

Empirical designs can use mandatory-disclosure reforms, collateral-policy changes, random audits, variation in public credit histories and information platforms. A credible study must show that the design changes information **without** simultaneously altering credit demand or borrower quality in unobserved ways. Compare application pools before and after treatment, not only outcomes for accepted borrowers, because conditioning on acceptance can create selection bias.

Distinguish measures of hidden type from measures of subsequent hidden action. Late payments can reflect an adverse shock, poor borrower selection or deliberately weak effort. Combine contract characteristics with later outcomes, where possible, and report the identifying restrictions behind interpretation. For policy, account for distributional consequences: information requirements can exclude less documented households and small firms even as they reduce default risk for lenders.

## 6. Evidence, identification and validation design

**Exercise 1.** In the uniform-quality lemons model take $v=1.8$ and $P=0.6$. Determine buyers' valuation of the offered pool. **Solution:** average quality is 0.3; valuation is $1.8(0.3)=0.54$, below 0.6.

**Exercise 2.** Two types have probabilities 0.8 and 0.4 of paying a debt claim of 150. Find expected receipts absent collateral. **Solution:** 120 and 60 respectively.

**Exercise 3.** Which additional constraint is needed beyond IC to establish voluntary contract participation? **Solution:** individual rationality (participation): assigned expected utility must be at least the outside option for each participating type.

## 7. Assessment problems and worked solutions

Information can be asymmetric without being socially wasteful. An entrepreneur's knowledge of her local market can create productive advantages; a full disclosure mandate might be costly or discourage information acquisition. Conversely a disclosed statistic may still be strategically framed, hard to verify or irrelevant to counterfactual repayment. A signal that separates types in a textbook model may fail in a real market when the signaling cost is correlated with wealth rather than underlying productivity.

A contract that solves incentive constraints for the parties may shift risks onto guarantors, insured depositors, workers or taxpayers. Dynamic effort and privately observed risk type can be present simultaneously, so inference from a single rejection or premium cannot determine which problem matters. Market concentration or legal restrictions also affect observed outcomes; not every unsuccessful transaction is evidence of adverse selection.

## 8. Sources, reproducibility and connected learning

- **Primary research or institutional reference:** [Akerlof (1970), The Market for Lemons](https://doi.org/10.2307/1879431). Research lineage or institutional standard checked against an accessible publication record; the worked numerical cases above are newly constructed teaching illustrations, not estimates reported in the original work.
- **Source-scope note:** Akerlof establishes the canonical hidden-quality selection mechanism, not the specific loan-screening derivation. Spence, Rothschild–Stiglitz and Stiglitz–Weiss are separate companion research lines treated in linked articles.
- **Nobel manuscript:** [Related Nobel research chapter](../chapters/2001.md).
- **Related articles:** [adverse selection](adverse-selection.md); [moral hazard](moral-hazard.md); [signaling](signaling.md); [screening](screening.md); [deposit insurance pricing](deposit-insurance-pricing.md); [credit rationing](credit-rationing.md). These pages use complementary assumptions and should not be mistaken for interchangeable theories.

**Editorial status (v4.7):** This article is a substantive first-pass teaching manuscript and is **not peer-reviewed**. The cited publication record and selected constructed arithmetic have been checked; full original-paper proof replication, causal-effect verification, external validity, legal implementation details, and independently audited data remain open. No hypothetical balance sheet, probability or parameter reported above is intended as an observation of a specific bank.
