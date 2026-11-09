---
slug: prospect-theory
title: "Prospect theory: reference-dependent risky choice and probability weighting"
related_years: [2002, 2017]
status: v4.4-substantive-first-pass-unreviewed
revision: v4.4
---

# Prospect theory: reference-dependent risky choice and probability weighting

**Definition.** Prospect theory is a descriptive account of choices under risk in which outcomes are evaluated as changes relative to a reference point, gains and losses may have different slopes, and decision weights can differ from objective probabilities. It is not simply the observation that people dislike losses: outcome framing and nonlinear probability weighting are separate ingredients. The framework is distinct from normative expected-utility theory, which evaluates final consequences with probability-weighted utility.

## Research lineage and competing specifications

Kahneman and Tversky's [1979 article](https://doi.org/10.2307/1914185) introduced the original prospect-theory framework; Tversky and Kahneman's [1992 cumulative extension](https://doi.org/10.1007/BF00122574) changed the weighting construction to handle more general distributions and avoid some pathologies. The toy formulas below illustrate their central intuitions but are not a complete axiomatization. The [2002 Nobel chapter](../chapters/2002.md) discusses why descriptive choice evidence mattered; [behavioral economics](behavioral-economics.md) gives a broader methodological setting.

## Reference-dependent valuation

A standard stylization for a change $z=x-r$ relative to reference $r$ is

$$
 v(z)=\begin{cases}z^\alpha,&z\ge0,\\-\lambda(-z)^\beta,&z<0,\end{cases}\quad 0<\alpha,\beta\le1,\ \lambda>1.
$$

The curvature parameters capture diminishing sensitivity, while $\lambda$ indicates greater sensitivity to losses at comparable magnitudes when evaluated near the reference point. It does **not** assert that every person has the same $\lambda$ or that identical estimated values apply to large-stakes decisions. The reference point itself may depend on expectations, endowments, aspiration or contract terms; identifying it from choices requires more than observing the choice alone.

Take the particularly transparent case $\alpha=\beta=1$, $\lambda=2$ and reference wealth $r=0$. A $50\%$ chance of gaining $200$ and $50\%$ chance of losing $100$ has expected monetary change $0.5(200)+0.5(-100)=50$. With *linear* probability weighting its prospect score is $0.5(200)+0.5(-200)=0$: an agent indifferent at this calibration despite positive expected money. If the loss instead equals $120$, the prospect score becomes $100-120=-20$. These are **synthetic illustrative values**, not experimentally estimated preference parameters.

## Decision weights are not probabilities

For a simple two-outcome nonnegative gain lottery with best outcome $x_H$, worse outcome $x_L\ge0$ and probability $p$ of the best, a cumulative-prospect representation is

$$
 V=w^+(p)v(x_H)+[1-w^+(p)]v(x_L),
$$

where $w^+(0)=0$, $w^+(1)=1$ and $w^+$ may be nonlinear. For outcomes entirely in losses, use a potentially different loss weighting function $w^-$. For mixed gains and losses, the decision weights apply to ranked gain and loss branches separately; arbitrary application of $w(p)$ to each event can result in weights summing incorrectly. For multi-outcome gain lotteries, the decision weight on ordered outcome $x_j$ is the difference of two cumulative upper-tail weights, not simply $w(p_j)$.

For a gain lottery of $100$ with probability $0.10$ and zero otherwise, linear $v$ yields expected money $10$. If the decision weight of the gain is $w^+(0.10)=0.18$, the illustrative score is $18$. A decision weight is not a subjective forecast that the event objectively occurs with probability $18\%$; the same person can know its probability exactly while placing extra decision weight on its consequence. Preference parameters and belief miscalibration must be measured separately.

## Framing, certainty effects and stochastic choice

Changing a presentation from lives saved to lives lost can alter the reference point and how options are grouped. Such patterns cannot, by themselves, prove that an individual's stable preference ordering has been violated: people may interpret framings as supplying different information. A rigorous experiment holds the consequences and information constant, randomly varies framing, and documents comprehension and carryover effects. Certainty effects refer to disproportionate valuation of moving to or from certainty, not an arbitrary preference for all safe outcomes.

A stochastic estimate could posit $P(A)=\{1+\exp[-\kappa(V(A)-V(B))]\}^{-1}$, with inverse-temperature $\kappa>0$. This choice rule is an **additional statistical layer**, not a fundamental prospect-theory axiom. Parameters cannot be uniquely inferred if reference points, decision weights and error variance freely change for every choice. Cross-validated predictions and out-of-sample stability are important.

## Welfare, markets and boundary conditions

Prospect theory is principally a *positive* model: it predicts some choices and judgments. The model does not itself designate the reference point that welfare policy ought to use, nor does it prove that a given lottery is morally desirable. Agents may rationally insure because of consumption needs, not solely because of loss aversion. Insurance premiums, transaction costs, liquidity constraints and heterogeneous beliefs can mimic or offset prospect-style patterns. In financial markets, aggregate asset prices also reflect equilibrium and selection effects, so individual laboratory estimates cannot simply be inserted into an asset-pricing equation without further assumptions.

Under repeated small-stakes choices, learning or market discipline may attenuate some framing effects, while other patterns may persist. Evidence varies by elicitation method and domain. For applied welfare analysis consult [behavioral welfare](behavioral-welfare.md), [consumer welfare](consumer-welfare.md) and [cost–benefit analysis](cost-benefit-analysis.md); each needs an explicit normative criterion.

## Additional numerical example: reference shift

Suppose a person considers an outcome of wealth $120$ or $80$, equally likely. At reference $100$ and linear gain/loss segments with $\lambda=2$, the changes are $+20$ and $-20$, so the score is $10-20=-10$. At reference $80$, the changes are $+40$ and $0$, so the score becomes $20$. The two scores cannot be interpreted as a change in money paid: the final outcomes and probabilities were identical. The change concerns evaluation. With nonlinear curvature or separate decision weights, the numeric amounts differ, but the exercise illustrates how identification depends on a known reference.

## More technical caution: identification and scaling

The same risky-choice frequency can be fitted by different combinations of utility curvature, loss aversion, reference point and stochastic choice noise. If an agent rejects a small mixed gamble, one model attributes the rejection to a steep loss segment; another might attribute it to background consumption risk or misunderstanding. Estimation therefore benefits from multiple stakes, both pure-gain and mixed lotteries, explicit comprehension checks, and replication in choices outside the original experimental session. The decision-weighting function requires observations at several distinct probabilities: measuring only $p=0.5$ does not identify its shape near rare events.

For practical calibration, a prospect *score* should be compared to the score of a sure payment using the same reference point; a numerical score such as $18$ in a square-root utility specification is not $18 of cash. The certainty equivalent solves $v(CE-r)=V$ on the relevant gain/loss branch and depends on the normalization of $v$. Empirical surveys frequently ask for willingness to pay, but payment elicitation introduces incentive and wealth effects. Consequently a descriptive model predicting lottery choice cannot be carried directly into public cost–benefit analysis without a separately justified welfare interpretation. Readers should report the chosen weighting functional form, branch conventions, utility scale and prediction uncertainty.

## Exercises and solutions

**1. Loss-aversion break-even.** With equally likely gain $G=90$ and loss $L=45$ and linear segments, solve for indifference. **Solution:** $0.5G-0.5\lambda L=0$ implies $\lambda=G/L=2$. This assumes equal decision weights; otherwise the threshold changes.

**2. Two-outcome weighting.** Suppose a gain lottery pays $80$ with $p=0.2$, otherwise $0$, and $w^+(0.2)=0.3$. With $v(x)=\sqrt{x}$, compare prospect score with probability-weighted utility of changes. **Solution:** $0.3\sqrt{80}\approx2.683$ versus $0.2\sqrt{80}\approx1.789$. Neither number is a dollar valuation without a decision-equivalent transformation.

**3. Empirical design.** If switching from gain to loss framing changes purchase probability, what else must be checked? **Solution:** equivalence of feasible consequences, subject understanding, beliefs, order effects and whether the measured change persists after learning.

## Source-by-claim guide

- Kahneman and Tversky (1979), [original prospect theory](https://doi.org/10.2307/1914185): reference dependence, value function and weighting, not the toy calibrations here.
- Tversky and Kahneman (1992), [cumulative prospect theory](https://doi.org/10.1007/BF00122574): rank-dependent weights for uncertainty.
- [Mental accounting](mental-accounting.md), [present bias](present-bias.md), [choice architecture](choice-architecture.md), [2002](../chapters/2002.md), [2017](../chapters/2017.md).

**Provenance:** Worked numbers are synthetic and must not be cited as published estimates. Proof fidelity and parameter robustness remain to be independently reviewed.
