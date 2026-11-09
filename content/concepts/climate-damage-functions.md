---
slug: climate-damage-functions
title: "Climate damage functions: economic losses, nonlinearity and extrapolation"
status: substantial-first-pass-unreviewed
revision: v4.2
related_prize_years: [2018, 2009]
---

# Climate damage functions: economic losses, nonlinearity and extrapolation

**Definition.** A climate damage function maps climatic states—temperature, precipitation, extremes, sea-level rise, or related physical variables—into an economic loss or welfare change under a specified scenario. Some integrated assessment models use a global function of average temperature; empirical work often estimates much more disaggregated effects. Neither approach automatically identifies all market and nonmarket impacts, adaptation, migration or tipping points. See [integrated assessment models](integrated-assessment-models.md), [social cost of carbon](social-cost-of-carbon.md), and the [2018 chapter](../chapters/2018.md).

## 1. Two alternative functional forms

Let $T$ be warming relative to an explicitly defined baseline. A popular **teaching** form for damages as a fraction of undamaged output is $d(T)=aT^2$ (locally restricted to remain between zero and one). Net output becomes $Y^{net}=[1-d(T)]Y$. Its derivatives are $d'(T)=2aT$ and $d''(T)=2a>0$: damages rise with temperature and are convex in this restricted range. A bounded alternative with different shape is

$$
\Omega(T)=\frac{1}{1+aT^2},\qquad Y^{net}=\Omega(T)Y,
$$

for $a>0$. Then loss fraction is $d(T)=1-1/(1+aT^2)$. Boundedness avoids negative output at large $T$, but it does not resolve whether actual damages accelerate, whether welfare collapses near thresholds, or what risks lie outside the calibrated temperature range. A well-behaved algebraic formula is not evidence for its empirical truth.

Take a purely **synthetic** economy with $Y=1000$ and $a=.002$ in the quadratic-loss specification. At $T=2$, loss fraction is $.002(4)=.008$, so economic loss is 8. At $T=3$, loss fraction is .018 and loss is 18. The additional one-degree loss between 2 and 3 is 10, greater than the loss increase between 1 and 2 of 6; that is the convexity. These are illustrative currency units, not empirical percentage losses predicted for any country or the world.

## 2. Weather variation is not persistent climate change

An empirical researcher might regress annual output growth on local temperature anomalies with region and year effects. Such variation can reveal short-run responses to weather shocks under identifying assumptions, but persistent global warming differs in anticipated adaptation, capital turnover, migration, sea-level change, aggregate price responses and correlated climate extremes. A coefficient identified from short-term within-country anomalies is not necessarily a valid derivative of damages under century-long warming. Extrapolation beyond the data range is particularly dangerous; observed temperatures may offer little information about extreme warming pathways.

Climate damages can be expressed as *levels* or *growth-rate* effects. If climate reduces GDP levels by a fixed percentage, long-run growth after adjustment may recover; if it continually reduces productivity growth, small yearly differences compound. Treating a coefficient on growth as a one-time output loss, or vice versa, can dramatically change a model's long-horizon results. Price changes can also make nominal output and real welfare move differently. Some sectors may gain from limited warming in specific regions even when global net damages rise.

## 3. Risk and uncertainty

If $d(T)=aT^2$ and temperature is uncertain, then $E[d(T)]=a[(ET)^2+Var(T)]$: expected damage exceeds damage evaluated at expected temperature whenever variance is positive. For instance, let $T=1$ or $3$ with equal probability, so $ET=2$, $Var(T)=1$, and $a=.002$. Expected loss fraction is $.002(5)=.01$, whereas plugging in mean temperature gives $.002(4)=.008$. This difference arises from curvature, not from assigning a probability to a catastrophic tipping point. A fat-tailed distribution and nonlinear damages could make expected values even more sensitive to modeling assumptions.

An economic risk analysis should distinguish scientific uncertainty about climate response, statistical uncertainty in impact coefficients, socioeconomic scenario uncertainty, and structural uncertainty about the damage function itself. A symmetric confidence interval around $a$ does not represent uncertainty about missing climate channels. A method that perfectly estimates damages from historical small storms may still miss catastrophic compound flooding or new disease dynamics.

## 4. Welfare, adaptation and nonmarket outcomes

GDP reductions omit some mortality, mental health, biodiversity, displacement, and cultural losses. Monetizing mortality through value-of-statistical-life estimates requires ethically and empirically defensible assumptions; GDP accounting alone cannot resolve distributional priorities. Adaptation may reduce net damage but use resources—air conditioning, seawalls, relocation, resistant crops—and may protect some groups better than others. Avoid double counting: if a reduced-form empirical output effect already includes observed adaptation, adding the same adaptation benefit again in an IAM exaggerates its value.

A global average temperature is insufficient for local policy analysis because regional warming, rainfall, storm exposure and adaptive capacity differ. Cross-border commodity markets can transmit shocks; an agricultural loss in one region may raise producer prices elsewhere while reducing consumer welfare. A single global damage curve hides those transfers and distributional consequences. Moreover, losses to future generations can be valued differently under different welfare weights; the ethical choice must be disclosed rather than presented as a scientific parameter.

## 5. Estimation and stress-testing protocol

A credible study states the outcome variable, temperature baseline, time aggregation, functional form, identifying assumptions and adaptation horizon. Nonlinear temperature-bin specifications can reveal shape within the data, while structural damage estimates can enforce physical constraints. Both should be stress-tested against alternative weather measures, correlated trends, spatial spillovers and multiple simultaneous hazards. A researcher should distinguish an estimated local marginal effect of weather from a global marginal damage of carbon, which requires the separate carbon and temperature response modules.

Back-testing an IAM against historic temperature and output provides some information but cannot independently validate its severe-warming tail. For policy comparison, record which damages enter in market output, health, ecosystems, infrastructure and risk premiums. Sensitivity tables across discount rates and damage functions are not optional embellishments when conclusions depend heavily on these assumptions.

## 6. Exercises with solutions and counterexample

**A.** Under $a=.003$, compare damage fractions at $T=1$ and $T=2$. **Solution:** $.003$ versus $.012$, or 0.3% versus 1.2%; the second is four times the first, not twice as large.

**B.** With the bounded function and $a=.01$, calculate output fraction at $T=3$. **Solution:** $\Omega=1/1.09\approx.91743$; loss fraction about 8.257%, not 9% exactly.

**C.** A study finds zero GDP response to unusual annual heat in wealthy regions. Does it establish zero damages from permanent warming? **Solution:** no. Sample variation, adaptation time, indirect effects, coastal damage and tail risks differ. GDP also omits many welfare losses.

## 7. Source claims and pending research

[Burke, Hsiang and Miguel (2015)](https://doi.org/10.1038/nature15725) analyze nonlinear temperature–economic production associations; their estimates are not the toy quadratic coefficients above. [Nordhaus (2017)](https://doi.org/10.1073/pnas.1609244114) presents a particular DICE damage approach, while [Pindyck (2013)](https://doi.org/10.1257/jel.51.3.860) argues that aggregate damage-function uncertainty can undermine precise policy results. The synthetic examples are algebraically checked; empirical estimation, external-validity tests and all high-temperature extrapolation require independent review. Related: [intergenerational discounting](intergenerational-discounting.md) and [carbon pricing](carbon-pricing.md).

## 8. Damage data and policy risk management

A causal interpretation of temperature–output estimates requires investigating confounding factors and the spatial scale of treatment. Local temperature shocks may coincide with rainfall, crop cycles or heat-related infrastructure failures. A flexible regression can recover nonlinear conditional relationships without identifying all structural mechanisms. When used for long-run policy, analysts should vary the adaptation interpretation: a hot year's effect in a historically cool country might exceed the eventual effect of a permanently warmer climate if adaptation is feasible, but costly adaptation can still impose a substantial welfare burden.

In a risk-management setting, the economically relevant loss distribution may have important tails rather than one expected value. Catastrophic flood damages and compound heat–drought failures can exhibit dependence across sectors. Aggregating them as independent risks can understate aggregate exposure. A defensible analysis therefore reports which impacts are modeled, which are excluded, and which are too uncertain to assign a meaningful probability. This is not a license to claim any arbitrary catastrophic estimate is correct; it is an obligation to separate identified empirical relationships from structured scenarios and ethical constraints.

A policy decision may sensibly use stress tests, robust optimization or risk limits in addition to an expected net-present-value criterion. The institutional decision rule should be stated openly, not reverse-engineered as though it were the unique empirical damage function.
