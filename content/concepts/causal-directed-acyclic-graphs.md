---
slug: causal-directed-acyclic-graphs
title: "Causal directed acyclic graphs and identification"
status: substantial-revision-unreviewed
revision: v3.5
related_prize_years: [2021, 2019, 2024]
---

# Causal DAGs: encoding assumptions before regression

**Definition.** A directed acyclic graph (DAG) represents assumptions about which variables causally affect others. Nodes are variables; arrows indicate direct causal dependence in a specified model; acyclicity means a variable cannot be its own ancestor. DAGs are valuable because the question "Which controls should I include?" has no general answer based only on correlations. A control may block confounding, remove part of the effect of interest, or create bias by conditioning on a collider. A graph is not proof of causality: arrows depend on substantive evidence and domain knowledge.

## 1. Confounders, mediators and colliders

Consider a treatment $D$, outcome $Y$, baseline ability $U$, and a mediator $M$. A causal structure might be described by arrows $U\to D$, $U\to Y$, $D\to M\to Y$ and $D\to Y$. The **back-door path** $D\leftarrow U\to Y$ generates confounding. Adjusting for pre-treatment $U$ blocks it if $U$ is observed and sufficient. Adjusting for $M$ generally removes the mediated component and may not estimate the total effect. A collider $C$ in $D\to C\leftarrow U$ is different: without conditioning on $C$, that path is blocked; conditioning on $C$ can induce association between $D$ and $U$, contaminating the effect estimate.

The back-door adjustment formula under appropriate graph assumptions is:

$$
P(Y=y\mid do(D=d))=\sum_xP(Y=y\mid D=d,X=x)P(X=x).
$$

Here $do(D=d)$ means an intervention setting $D$, not merely observing $D=d$. $X$ must block all back-door paths, contain no descendants of $D$, and satisfy statistical positivity. The formula is a mathematical consequence of the assumed causal graph and distributional structure; it is not established by fitting a predictive model for $P(Y\mid D,X)$.

## 2. A numerical demonstration of collider bias

Let independent binary causes $D,U\sim Bernoulli(.5)$ and let $C=1$ if **either** $D=1$ or $U=1$. Suppose $Y=U$ and in truth the causal effect of $D$ on $Y$ is zero. Before conditioning, $D$ and $U$ are independent. Among observations with $C=1$, however, if $D=0$ then $U=1$ necessarily, so $E[Y\mid D=0,C=1]=1$. If $D=1$, $U$ remains equally likely to be zero or one, so $E[Y\mid D=1,C=1]=.5$. The conditioned contrast is $-.5$ despite a true causal effect of zero:

$$
E[Y\mid D=1,C=1]-E[Y\mid D=0,C=1]=.5-1=-.5.
$$

This simple **constructed** example shows why a post-treatment survey participation variable, hospital admission or employment status can generate spurious relationships when affected by multiple causes. Choosing controls solely because they predict $Y$ can make a causal analysis worse.

## 3. D-separation and the limits of graphical tests

A path is blocked depending on whether its noncolliders or colliders (and their descendants) are conditioned on. D-separation formalizes when a DAG implies conditional independence in the probability distribution under the Markov assumptions. But two different causal DAGs can entail the same collection of observed conditional independences; directionality is not generally determined by data alone. Unmeasured variables require richer graphs or explicit latent-confounding assumptions. Cyclic simultaneous systems, dynamic feedback and equilibrium relations may need time-indexed graphs or different modeling tools.

**Back-door example.** If $X$ is a pre-treatment variable causing both $D$ and $Y$, one can identify $E[Y(d)]$ by summing $E[Y\mid D=d,X=x]P(X=x)$ over levels of $X$ when conditional exchangeability holds. Suppose half the population has $X=0$, half $X=1$, with arm-specific expected outcomes $m_1(0)=4,m_0(0)=2,m_1(1)=10,m_0(1)=8$. Both conditional effects are 2, and standardized ATE is $.5(4-2)+.5(10-8)=2$. If treatment selection greatly favors $X=1$, the crude treated-control difference can be much larger than 2. This is not proof that $X$ suffices: other common causes could remain unobserved.

## 4. Front-door identification is more demanding

When no valid back-door set is observed, some graphs permit identification through a measured mediator $M$. A front-door strategy requires that the mediator intercepts every directed path from $D$ to $Y$, the treatment–mediator relation has no open back-door path, and all mediator–outcome back-door paths are blocked by treatment. Then one can express the interventional distribution using observed conditional distributions. In real economics settings these assumptions are demanding: policies may affect outcomes through many channels and mediator measurement can be imperfect. Do not infer a front-door design merely because an intermediate variable is observed.

**Policy example.** A training intervention $D$ raises certifications $M$, which affect employment $Y$. If training also increases employer contacts directly, the single-mediator front-door condition fails. Conditioning on certifications would estimate a modified or controlled contrast, not the full employment effect. This is a different target, and measurement errors in certification further complicate identification.

## 5. Practical DAG workflow and counterexamples

Start with a causal question defined by the intervention, target population, outcome and timing. Draw arrows using prior institutional knowledge. Identify common causes of treatment and outcomes, mediators and selection nodes, and specify which are unmeasured. Check adjustment admissibility with the graph; verify overlap in observed data; estimate and report uncertainty while doing sensitivity analyses for plausible omitted variables. Do not add an arrow or delete a node just to make the desired estimate identifiable. An excellent causal DAG makes uncertainty more visible, not less.

**Counterexample.** A data analyst adjusts for final grades when estimating the total effect of tutoring on college admission. Tutoring affects grades, which affect admission. Conditioning on grades blocks that pathway and may introduce selection if grades are also influenced by unmeasured motivation. The analyst has changed the causal estimand while claiming merely to “control for student quality.” A second pitfall occurs when looking at people hired into a selective company: hiring may depend on credentials and unobserved talent, so conditioning on hiring can induce spurious associations between credentials and talent.

**Solved exercises.** (1) For a structure $D\leftarrow X\to Y$, does conditioning on baseline $X$ help? Yes if $X$ blocks every back-door route and overlap holds. (2) For $D\to M\to Y$, should $M$ be included to estimate the total effect? Generally no. (3) For $D\to C\leftarrow U\to Y$, does conditioning on $C$ help? No; it can open the collider path. (4) Why do conditional-independence tests not establish arrow direction? Multiple causal graphs can produce observationally equivalent implications.

## Additional note: statistical adjustment versus interventions

Consider the graph $Z\to D\to Y$ with an unmeasured $U\to D$ and $U\to Y$. A candidate instrument $Z$ may create exogenous treatment variation if it has no route to $Y$ except through $D$, but conditioning on $D$ can induce dependencies between $Z$ and $U$. Merely including $Z$ and $D$ together in a regression does not deliver an instrumental-variable estimand. The graph helps formulate exclusion and independence assumptions, while the actual identification theorem depends on what intervention effect is targeted and whether its additional restrictions hold.

Policy systems also involve feedback: wages affect education choices, and education choices affect subsequent wages. A static DAG can represent this relationship after time indexing ($W_t\to E_{t+1}\to W_{t+2}$), but drawing both variables causing each other without time labels violates acyclicity. The appropriate time resolution affects what counts as pre-treatment information. Researchers should archive alternative plausible diagrams and show whether adjustment conclusions survive them rather than insisting that one favored graph is revealed by the data.


## Source-to-claim map and editorial limitations

Pearl (1995), [Causal Diagrams for Empirical Research](https://doi.org/10.1093/biomet/82.4.669), establishes graphical tools including the back-door criterion. Rosenbaum and Rubin (1983), [propensity-score article](https://doi.org/10.1093/biomet/70.1.41), supplies a complementary potential-outcomes adjustment framework. These support the high-level provenance, not an independent review of every graphical derivation here. The $C=1$ and standardization examples are **synthetic**. DAG specification remains a substantive assumption; this article is an unreviewed teaching manuscript and does not guarantee identification in a real application.

**Links:** [Causal inference](causal-inference.md) · [Counterfactual identification](counterfactual-identification.md) · [Survey attrition](survey-attrition.md) · [Inverse-probability weighting](inverse-probability-weighting.md) · [2021 Nobel chapter](../chapters/2021.md).
