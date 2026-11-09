---
slug: institutional-persistence
title: "Institutional persistence: feedback, vested interests and dynamic transitions"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2024]
---

# Institutional persistence: feedback, vested interests and dynamic transitions

**Definition.** Institutional persistence is the tendency of legal, political and economic arrangements to endure because rules change the distribution of resources and power that shapes subsequent rule changes. Persistence can reflect valuable coordination and credible commitment as well as entrenched privilege and exclusion. It does not mean institutions are immutable, nor that an observed correlation between old and new rules identifies a self-reinforcing causal mechanism. See [inclusive and extractive institutions](inclusive-extractive-institutions.md), [de jure and de facto power](de-jure-de-facto-power.md), and the [2024 Nobel chapter](../chapters/2024.md).

## 1. A two-state transition framework

Let an institution be in a high-enforcement state H or a low-enforcement state L. Suppose a Markov transition system has $P(H\to H)=.9$ and $P(L\to H)=.2$, so the transition matrix in state order (H,L) is

$$
P=\begin{pmatrix}.9&.1\\.2&.8\end{pmatrix}.
$$

If $p_t$ is the probability of H at date $t$, then

$$
p_{t+1}=.9p_t+.2(1-p_t)=.2+.7p_t.
$$

The stationary probability is $p^*=.2/(.2+.1)=2/3$, and the solution is $p_t=2/3+(p_0-2/3)(.7)^t$. This is a completely *synthetic stochastic model*. It summarizes persistence but provides no explanation for the transition probabilities. A political-economy model would endogenize them through wealth distributions, contestation, enforcement costs and the incentives of groups that gain from existing rules.

## 2. Numerical case and path dependence

Start in the low-enforcement regime with $p_0=0$. Then $p_1=.2$, $p_2=.34$, and $p_3=.438$. After three periods, the chance of high enforcement is still less than one half despite a positive annual opportunity to improve. If the L-to-H transition probability instead falls to $.03$ while the H-to-L probability remains $.1$, the new stationary H share becomes

$$
p^*=\frac{.03}{.03+.1}\approx.23077.
$$

This produces much stronger persistence of L. The model illustrates that long-run distributions depend on transition incentives and constraints. Neither estimated transitional probability implies a causal explanation by itself; the difference might reflect wealth, outside threats, resource endowments or a changed measurement regime.

A path-dependent mechanism is stronger than mere persistence: past states change the *future transition law* or payoff landscape. If the Markov probabilities are fixed regardless of the length of time spent in H, the process is persistent but does not exhibit duration dependence in that stricter sense. A fuller model might make the probability of institutional reform fall as entrenched groups accumulate land, political connections, or control over coercion.

## 3. Formal power and informal control

A change in constitutions or elections may reallocate **de jure** power without eliminating elite **de facto** resources such as finance, control of information, coercive networks and local organizational capacity. An elite that loses formal veto rights can invest in lobbying or coercion to preserve favorable economic policies. The costs of these investments can dissipate resources even if the formal political structure is unchanged. This feedback is a mechanism for institutional persistence distinct from citizens' habituation to particular conventions.

An illustrative two-period game proceeds as follows: reform changes voting or legal rights; incumbents choose how much to invest in informal influence; new policymakers choose economic rules given influence and electoral incentives; resulting profits change incumbents' capacity to invest next time. A static payoff matrix is insufficient because the intertemporal feedback from profits to political capabilities is the main point. Formal liberalization can still be valuable even if capture remains; evaluating one policy rule must not collapse all institutional outcomes into a binary regime score.

## 4. Productive stability versus harmful lock-in

Some stable institutions lower transaction costs by making expectations credible: land titles, predictable contract enforcement and standardized accounting allow long-term investment. But a stable monopoly privilege, discriminatory land allocation or closed occupational licensing system may inhibit entry. Whether persistence is desirable depends on the counterfactual and distribution of benefits, not only on institutional survival. An old practice may persist because changing it is costly, because powerful groups block reform, or because it remains efficient for current circumstances. These explanations require different evidence.

Path dependence can generate increasing returns to adoption: each additional user of a legal or technical standard raises its value to other participants. Coordination can then select a convention that persists after a better alternative becomes available. Yet a claim of inefficient lock-in requires evidence of a feasible superior alternative, not just evidence that a rule is old. See [path dependence](path-dependence.md), [transaction costs](transaction-costs.md), and [residual control rights](residual-control-rights.md).

## 5. Empirical identification and measurement

Long historical panels are rare, and institutional indexes often change definitions. Wars, population shifts, trade shocks and technology can simultaneously affect political power and development. Present-day correlations with old institutions can reflect inherited economic structures without proving a unique mechanism. A credible design examines who had authority, whose payoffs changed, how enforcement evolved, and what comparable regions experienced. Event studies around institutional reform require a defensible untreated counterfactual and attention to gradual anticipation or spillovers.

One should also distinguish *reform announcement*, *formal passage*, *administrative rollout* and *effective enforcement*. The lag between them may be long, and measuring treatment at the announcement date can misclassify exposure. A genuinely useful institutional evaluation should track administrative capacity, legal access, violence and conflict risk, local investment and productivity, and impacts on excluded groups. A high national mean growth rate may hide persistent exclusion. See [difference-in-differences](difference-in-differences.md), [natural experiments](natural-experiment.md), and [historical instrument exclusion](historical-instrument-exclusion.md).

## 6. Exercises and reasoning checks

**A.** Starting from H with $p_0=1$, what is $p_2$ in the base transition process? **Solution:** $p_1=.9$, $p_2=.2+.7(.9)=.83$.

**B.** With $P(H\to L)=.05$ and $P(L\to H)=.1$, find stationary H probability. **Solution:** $.1/(.1+.05)=2/3$. Low exit probability from H helps persistence even if improvement from L is slow.

**C.** Does a persistence coefficient of .9 in an institutional score regression prove elite capture? **Solution:** no. Measurement smoothing, gradual enforcement, common shocks or productive coordination could generate persistence without the hypothesized capture channel.

**D.** A reform changes legal voting rights but not business-entry barriers. Does that refute political reform's value? **Solution:** no. It shows that one policy outcome did not change within the observed horizon; informal influence, enforcement constraints and other rights must be assessed separately.

## 7. Research record and caution

[Acemoglu and Robinson (2008)](https://doi.org/10.1257/aer.98.1.267) analyze how political reforms can be offset by investments in de facto power. [Acemoglu, Johnson and Robinson (2005)](https://doi.org/10.1016/S1574-0684%2805%2901006-3) set out a dynamic framework tying institutions, wealth and political power together. The [2024 chapter](../chapters/2024.md) discusses institutional persistence and challenges of historical causal inference. The two-state Markov process is an invented pedagogical example, not an empirical transition estimate. Independent verification of historical claims remains necessary.


## 8. Additional transition exercise and interpretive caution

A transition probability such as $P(L\to H)=.2$ can change after elections, war, a new court system or an international agreement. If the reform raises the transition probability to $.4$ while leaving $P(H\to L)=.1$, the stationary share of H becomes $.4/(.4+.1)=.8$, a large change from the baseline $2/3$. But comparing stationary shares assumes that the new probabilities persist indefinitely. A policy that improves enforcement for only one year has a different trajectory, and a credible evaluation should compute the finite-horizon transition path instead.

Historical evidence often treats legal changes as discrete dates even though enforcement evolves gradually. When inherited wealth controls informal power, the economic effects of a reform may lag many years behind formal adoption. This is a substantive mechanism to test, not a reason to declare every reform ineffective in advance. It also explains why political inclusion and economic participation can be measured separately, with different data and counterfactuals.
