---
slug: behavioral-economics
title: "Behavioral economics: descriptive choice, identification and welfare"
related_years: [2002, 2017]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Behavioral economics: descriptive choice, identification and welfare

**Definition.** Behavioral economics studies economic decisions using models of attention, beliefs, preferences, social interaction, and self-control that are empirically richer than the most restrictive benchmark of stable, fully informed, time-consistent maximization. It does **not** mean that people are always irrational, that every departure from a textbook model is a bias, or that governments automatically know what people should choose. The field spans positive questions (what predicts choice), structural questions (what mechanism produces choice), and normative questions (what makes people better off). Confusing those questions is a major source of overstatement.

## Intellectual lineage and the research problem

Expected utility and revealed preference offer disciplined baselines for decisions under risk and budget constraints. [Kahneman and Tversky's 1979 prospect theory](https://doi.org/10.2307/1914185) challenged the descriptive fit of expected utility for certain framed risky choices; [Thaler's 1985 mental-accounting model](https://doi.org/10.1287/mksc.4.3.199) developed category-dependent consumption, and subsequent research studied defaults, commitment, attention and social preferences. These strands relate to [Kahneman's 2002 prize chapter](../chapters/2002.md) and [Thaler's 2017 chapter](../chapters/2017.md), but not every behavioral model was authored by either laureate.

The empirical puzzle can be stated precisely. A household facing identical prices and resources may choose differently depending on the presentation, timing, account label or default, even if the final feasible allocation appears unchanged. Yet such variation can also arise from information, transaction costs, inference about what an institution recommends, liquidity constraints or social obligations. A credible behavioral explanation must distinguish those alternatives rather than simply labeling a surprising choice an error.

## A benchmark against which to test a mechanism

Let an agent choose $x$ from an affordable set $B(p,m)$ to maximize $u(x)$; in the standard model, preferences are complete and transitive, and $u$ is invariant to irrelevant menu descriptions. If a framing variable $f$ changes the evaluation of a reference-dependent outcome, a descriptive representation could be

$$
 x^*(f)\in\arg\max_{x\in B(p,m)}\left\{\sum_s\pi_s w_f(s)v_f(x_s-r_f)-c_f(x)\right\}.
$$

Here $r_f$ is a reference point, $w_f$ denotes subjective decision weights (not necessarily probabilities), and $c_f$ captures attention or effort costs. This is a **schematic teaching representation**, not one unified theory or a formula claimed by the original prospect-theory paper. Different behavioral models restrict different pieces, and the terms may not all appear together. Its usefulness is to make testable predictions about which intervention should matter.

For example, a limited-attention consumer may ignore a non-salient fee. Let the perceived purchase cost be $p+\alpha t$, where $p$ is the sticker price, $t$ an added tax and $\alpha\in[0,1]$ the perceived share. Actual payment remains $p+t$. With willingness to pay $110$, sticker price $100$, tax $8$, and $\alpha=0.25$, the perceived surplus is $110-102=8$ while actual surplus is $110-108=2$. If tax grows to $12$, perceived surplus is $7$ while actual surplus becomes $-2$. The accounting does not by itself show why $\alpha$ differs from one or whether the consumer has learned about the tax.

## Identification: salience, habits and information

Consider two groups randomly offered the *same* product at the same total price. One sees the fee on the front page; the other sees it clearly at checkout. Estimate a difference in purchase rates, but audit attrition, actual price exposure, equilibrium seller responses and compliance. A purchase-rate difference establishes a causal presentation effect within that experiment, not necessarily a universal cognitive bias. A mechanism test could separately elicit beliefs about total price and measure attention under incentives. A reference-point mechanism predicts that changing an endowed status quo can change willingness to trade even if budget sets stay fixed; a search-cost mechanism predicts the effect will shrink when search costs vanish.

Suppose a random default raises enrollment from $55\%$ to $80\%$ among 200 people in each arm. The estimated intention-to-treat effect is $0.80-0.55=0.25$, or 25 percentage points; it is not a statement that exactly one quarter of all potential users benefit, or that $80\%$ would choose the default under fully informed deliberation. Approximate independent-binomial standard error is

$$
 SE(\hat\Delta)=\sqrt{\frac{0.8(0.2)}{200}+\frac{0.55(0.45)}{200}}\approx0.0451.
$$

A 95% normal approximation is roughly $0.25\pm0.0884$. This inference presumes individual randomization and no clustering or interference; workplace-level randomization needs a different variance calculation. Welfare can improve, worsen or be ambiguous if the default affects fees, risk exposure, future contributions and autonomy.

## From prediction to welfare

A preference reversal does not identify a unique *true* preference. Some choices reflect mistaken forecasts, others stable relational goals, and still others valid preferences for convenience. [Behavioral welfare economics](behavioral-welfare.md) studies how to make evaluations under such inconsistencies; [choice architecture](choice-architecture.md) considers how institutions frame feasible choices. [Present bias](present-bias.md) and [mental accounting](mental-accounting.md) can sometimes create useful self-control devices; removing them indiscriminately can reduce welfare.

A useful policy evaluation reports separately: (i) observed take-up and behavior, (ii) outcomes such as balances or health, (iii) resource and implementation costs, (iv) consent and reversibility, and (v) uncertainty about participants' own objectives. Treatment effects of defaults often vary by experience, income and eligibility, so external validity matters. Include distributional incidence: a small inconvenience can impose large costs on people facing inaccessible forms or limited literacy. Institutional simplicity may be desirable even when a particular behavioral mechanism has not been identified.

## Failure cases and rival interpretations

A study finding people choose a more expensive product when it is prominently displayed could reflect genuine quality signals rather than limited attention. A high opt-out rate might reflect hassle costs rather than endorsement of a default. A field experiment in one employer can fail in a setting with different account rules or trust. Publication bias, selective reporting, experimenter demand and nonrepresentative samples further weaken broad generalization. Pre-registering hypotheses, collecting intermediate mechanisms, and replicating across settings improve evidence, but do not produce an automatic moral ranking of interventions.

There is also a conceptual problem: if every inconvenient observation is attributed to an unmeasured psychological term, a model becomes unfalsifiable. Good behavioral models specify a restricted mapping from observable context to choices and make predictions that competing explanations would not make. Structural estimates require sufficient variation to separately identify reference points, curvature, beliefs, attention and constraints.

## Exercises with solutions

**1. Tax salience.** With value $120$, sticker price $105$, fee $18$ and perceived fee share $1/3$, compute perceived and realized surplus. **Solution:** perceived cost $111$ and perceived surplus $9$; actual cost $123$ and realized money surplus $-3$. This is a model of *perception*, not direct evidence of harm.

**2. Default experiment.** Two equally sized randomized arms of 100 have enrollment of 60 and 75. **Solution:** intention-to-treat effect $0.15$; independent-binomial standard error $\sqrt{0.60(0.40)/100+0.75(0.25)/100}\approx0.0654$. The design needs outcome and welfare measurement before claiming improvement.

**3. Interpretation.** An opt-out raises saving but also raises expensive borrowing. **Solution:** examine net wealth, interest costs, liquidity, heterogeneity and informed preferences; gross saving alone is not a sufficient welfare statistic.

## Source-by-claim map and connected reading

- **Descriptive decisions under risk:** Kahneman and Tversky, [*Prospect Theory* (1979)](https://doi.org/10.2307/1914185); see [prospect theory](prospect-theory.md).
- **Mental budgeting mechanisms:** Thaler, [*Mental Accounting and Consumer Choice* (1985)](https://doi.org/10.1287/mksc.4.3.199).
- **Welfare with inconsistent choice:** Bernheim and Rangel, [*Beyond Revealed Preference* (2009)](https://doi.org/10.1162/qjec.2009.124.1.51).
- **Applications and qualifications:** [2002](../chapters/2002.md), [2017](../chapters/2017.md), [consumer welfare](consumer-welfare.md), [cost–benefit analysis](cost-benefit-analysis.md).

**Editorial note:** Equations and study numbers are constructed teaching examples; no original experimental dataset was reanalyzed. Publication identities were checked against publisher records; theoretical and welfare claims still need academic review.
