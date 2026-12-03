---
slug: cost-benefit-analysis
title: "Cost–benefit analysis: welfare accounting, discounting and distribution"
related_prize_years: [1998, 2015, 2019]
status: v4.4-new-substantive-first-pass-unreviewed
revision: v4.4
---

# Cost–benefit analysis: welfare accounting, discounting and distribution

**Definition.** Cost–benefit analysis (CBA) compares the consequences of a project or policy in a common monetary accounting framework, commonly using present values of incremental social benefits and costs. Its central objective is to inform choices, not to convert every ethical or legal concern into money. A positive estimated net present value under one set of assumptions does **not** automatically imply that a policy is equitable, rights-respecting, financially affordable, or superior to every available alternative.

## Defining the counterfactual

Benefits and costs are **differences relative to a specified feasible alternative**, not just the gross receipts and expenses of a project. If a bridge is built, the relevant comparison may be maintenance of an existing road, a smaller repair, different public transit or no action. All outcomes need the same price base and horizon. Discounted net present value is

$$
 NPV=\sum_{t=0}^T\frac{B_t-C_t}{(1+r)^t},
$$

where $B_t$ and $C_t$ are incremental social values at date $t$, and $r$ is the selected discount rate in consistent *real* or *nominal* units. If cash flows include price inflation, using a real discount rate without adjustment is incorrect. A project's negative fiscal cash flow can coexist with positive social value because some benefits accrue outside the government's accounts.

## Worked intertemporal project

Suppose an intervention costs $1,000$ at date 0 and generates social benefits of $600$ at the end of each of the next two years, with no residual value or additional costs. At a real discount rate of 10%,

$$
 NPV=-1000+\frac{600}{1.10}+\frac{600}{1.10^2}\approx\$41.32.
$$

The benefit–cost ratio is $[600/1.10+600/(1.10)^2]/1000\approx1.0413$. At 15% the same NPV is about $-\$24.57$; policy ranking changes with the discount assumption. A transparent report should display this sensitivity rather than bury a single number. This is a synthetic calculation with simple monetary streams, not an estimate of the returns to a particular infrastructure or antipoverty project.

## Shadow prices, transfers and double counting

Market prices may be poor measures of social opportunity cost when taxes, market power, unemployment or environmental externalities matter. A shadow price estimates the marginal social cost or benefit of a resource under a specified model. Transfers between residents (taxes paid, subsidies received) redistribute resources; treating both sides as net new aggregate benefits double counts them. Administration, compliance and behavioral distortions can still be real costs. The source and destination of transfers matter for distributional appraisal even if their aggregate resource net is zero.

For a public project that saves travelers time and reduces pollution, count time and environmental benefits once each using internally consistent valuations. If a congestion-toll payment is already reflected in a traveler's monetary expenditure, adding toll revenue to a societal surplus calculation may be appropriate as an offset to traveler cost, not as a second independent efficiency gain. Accounting must specify the standing of users, firms, government and people outside the jurisdiction. [Consumer welfare](consumer-welfare.md) provides compensating/equivalent variation tools; [deadweight loss](deadweight-loss.md) addresses distortions; [marginal tax rates](marginal-tax-rate.md) matter when financing changes behavior.

## Uncertainty and option values

A conventional expected NPV uses predicted probabilities and costs, but some projects face extreme tails or irreversible investments. Report scenario ranges, probabilities, model uncertainty and distribution of losses. With mutually exclusive alternatives, compare incremental NPV rather than treating any one positive value as sufficient. A large sunk investment and valuable waiting option can make immediate implementation undesirable even when an undiscounted average return appears positive. Correlated risks must be modeled jointly; combining optimistic independent assumptions can generate spurious precision.

For a one-period lottery in which a project produces $1,500$ of benefit with probability $0.6$ and $300$ otherwise, expected benefit is $0.6(1500)+0.4(300)=\$1{,}020$. If it costs $1,000$ immediately and the entire benefit arrives next year, its expected present value at $r=10\%$ is $1020/1.1-1000\approx-\$72.73$. Reporting an expected *undiscounted* surplus of $20$ would neglect timing. This is expected-money accounting; if outcomes are correlated with households' marginal utility or involve catastrophic exposure, a full welfare analysis needs risk adjustment and distributional detail.

## Distributional weights and nonmonetized outcomes

A dollar to a low-income household may be valued differently from a dollar to a wealthy household under a distribution-sensitive social objective. Weighted CBA might calculate $W=\sum_i\omega_i\Delta m_i-C_{real}$, but the weights $\omega_i$ require justification, are sensitive to assumptions and should not conceal the unweighted result. A policy can be positive in aggregate and harmful to a disadvantaged subgroup. Report subgroup outcomes, uncertainty and compensation feasibility; theoretical willingness to pay does not establish that compensation actually occurs.

Some values—rights, procedural fairness, agency, irreversible ecological change—may not be captured adequately by stated or revealed willingness to pay. The [capability approach](capability-approach.md) and [behavioral welfare](behavioral-welfare.md) clarify different bases for evaluation. A study valuing clean water through household willingness to pay may underweight people who cannot afford to pay even when they urgently need it. Ethical constraints can rule out an option despite positive monetized NPV.

## Evidence and causal attribution

CBA requires credible estimates of *causal* impacts, not just forecasts of demand or adoption. If a training program enrolls motivated applicants, subsequent high wages may be selection, not a treatment effect. [Randomized trials](randomized-controlled-trial.md) and quasi-experimental designs can identify outcomes in specified populations, while program costs and scaling effects need separate measurement. Heterogeneous impacts, general equilibrium price changes and administrative rollout can reduce transportability. Whenever key benefits come from survey willingness-to-pay responses, examine hypothetical bias and consistency of scope; the [critical review by Hausman (2012)](https://doi.org/10.1257/jep.26.4.43) is one prominent skeptical assessment, not a demonstration that all valuation exercises are invalid.

## Institutional and practical safeguards

Document the policy baseline, beneficiaries, geographic scope, all major cost categories, price year, tax assumptions, discount rates, uncertainty and valuation methods. Preserve negative estimates and explain why optimistic forecasts are credible. Separate financial affordability from social returns. Where law mandates protections or consent, they should be explicit constraints in the decision problem, not casually priced away. An independently replicable spreadsheet is more valuable than a confident headline ratio without a disclosed model.

## Exercises with solutions

**1. Discount sensitivity.** Evaluate the two-year $600$ project at 15%. **Solution:** $-1000+600/1.15+600/1.15^2\approx-\$24.57$.

**2. Transfer accounting.** A subsidy transfers $100$ from taxpayers to recipients, with $15$ of administration expenses and no other changes. **Solution:** aggregate direct resource effect is $-15$, before any behavioral or distributional benefits; counting both $100$ payments as new benefits is erroneous.

**3. Distribution.** Project creates $100$ of value to group A and costs group B $80$; the groups have different welfare weights. **Solution:** unweighted net is $20$, but weighted welfare is $100\omega_A-80\omega_B$, so a sign cannot be assigned without weights.

## Source-by-claim map and linked teaching chapters

- U.S. Office of Management and Budget, [official circulars and regulatory-analysis guidance](https://www.whitehouse.gov/omb/information-resources/guidance/circulars/): institutional guidance, not a universal theorem; identify governing version before applying it.
- Hausman, [*Contingent Valuation: From Dubious to Hopeless* (2012)](https://doi.org/10.1257/jep.26.4.43): critical appraisal of stated-preference methods.
- [1998](../chapters/1998.md), [2015](../chapters/2015.md), [2019](../chapters/2019.md), [consumer welfare](consumer-welfare.md), [behavioral welfare](behavioral-welfare.md), [gini coefficient](gini-coefficient.md).

**Editorial status:** Project examples are synthetic. This article is not legal advice or an official regulatory appraisal, and no original impact dataset has been independently replicated.
