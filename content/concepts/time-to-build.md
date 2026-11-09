---
slug: time-to-build
title: "Time to build: investment pipelines and delayed productive capital"
status: substantial-revision-unreviewed
revision: v3.3
related_prize_years: [2004]
---

# Time to build: investment pipelines and delayed productive capital

## 1. Economic meaning and research lineage

**Time to build** means investment projects require multiple periods between initial commitment of resources and completion of usable productive capital. A factory, ship or electricity network is not instantly operational once spending begins. Kydland and Prescott's 1982 research introduced a prominent multi-period construction technology into a stochastic general-equilibrium model of business cycles; its full specification also involved labor-leisure preferences and quantitative calibration. A generic pipeline model below is a **teaching abstraction**, not a reproduction of their calibrated economy.

The timing distinction matters because measured investment can rise immediately even though productive capital and output capacity respond later. With irreversible or partially sunk commitments, expectations about future demand can change current construction activity while leaving the near-term capital stock largely fixed. Long projects propagate shocks across periods, affect financing needs and can create work-in-process inventories.

## 2. A transparent construction pipeline

Suppose projects take exactly two periods of spending, with equal resource expenditures $s_t$ at date $t$ and $s_{t+1}$, and a project started at $t$ becoming productive at $t+2$. Define $q_t$ as the number of projects begun at $t$. If each project requires one resource unit each period, total current construction spending is

$$
I_t=q_t+q_{t-1},
$$

while completed productive capital obeys

$$
K_{t+1}=(1-\delta)K_t+\gamma q_{t-1}.
$$

Here $\gamma$ converts finished projects into productive capital services; the index definition is chosen so a project started at $t-1$ finishes at the end of $t$ and is available at $t+1$. Without explicit indexing, many verbal descriptions of “two-period construction” accidentally deliver capital one period too early. When $q_t$ represents a project rather than spending, the units of $I_t$ and $K_t$ must be made consistent; choose $\gamma=1$ productive unit per project and each project's full spending cost of two resource units in the synthetic examples.

A more general $J$-period construction pipeline has $J-1$ unfinished-stage stocks $s_{j,t}$, completion after its final unfinished stage, and transition laws

$$
s_{1,t+1}=q_t,\qquad s_{j+1,t+1}=s_{j,t}\ (1\le j<J-1),\qquad K_{t+1}=(1-\delta)K_t+\gamma s_{J-1,t}.
$$

The state includes both existing productive capital and work in progress; the optimal decision must account for commitments already in the pipeline. This is unlike a one-equation accumulation law where all expenditure produces capital immediately.

## 3. Worked impulse and steady-state examples

Set $K_0=100$, $\delta=.05$, $\gamma=1$, and baseline constant project starts $q_t=5$ sufficiently far into the past. Then with completed projects each period, the steady-state capital stock is $K^*=q/\delta=100$ and construction spending is $I^*=2q=10$. Suppose an **unanticipated** extra project is started at $t=0$ so $q_0=6$, while other starts remain 5. It raises $I_0$ by one unit and $I_1$ by one unit, but does not raise productive capital available at $t=1$. The extra unit is completed in period 1 and first appears in $K_2$ under the indexing above. Thereafter, absent more surprises, its capital contribution depreciates: at $t=3$ it is $0.95$, at $t=4$ it is $0.95^2=0.9025$.

Now imagine starts are instead $q_0=6$ and $q_1=7$. Current construction spending at $t=1$ becomes $I_1=q_1+q_0=13$, compared with the baseline 10, while capital at $t=2$ has only the extra unit from the first project start; the second extra two units reach productive capital later. A data analyst treating $I_1=13$ as the same date's capital formation would incorrectly assign an instantaneous productivity effect to spending.

## 4. Optimization and commitments

In a planner's problem, construction spending reduces current available resources but raises future productive capacity. Let $\lambda_t$ be the marginal utility value of resources at $t$ and $V_{K,t+2}$ the marginal continuation value of productive capital when a project begun now is completed. In a **simplified linear-cost, interior solution** with two equal resource costs and no adjustment frictions, the marginal condition takes the schematic form

$$
\lambda_t+\beta E_t\lambda_{t+1}=\beta^2\gamma E_t V_{K,t+2}.
$$

This is **not** the full Kydland–Prescott equilibrium first-order condition. The left side values the current and next-period construction bills; the right side values future completion. A model with irreversible projects, cancelation options, variable construction intensity or construction-stage depreciation changes the condition. If the second expenditure is already technologically committed, its timing and marginal choice status also matters. An installation-adjustment cost adds convexity and can dampen investment starts.

The productive return in a competitive equilibrium involves marginal product of capital, resale value, taxes, and depreciation. A credit constraint may prevent a profitable project from starting despite high discounted completion value. A financing shock can thus lower current investment well before future output falls, and in a model with perfect capital markets it may work differently.

## 5. Business-cycle implications and empirical caution

Time-to-build dynamics can propagate technology or demand news, but a pipeline alone does not explain every observed hump-shaped investment response. Other mechanisms—capital adjustment costs, utilization choice, labor frictions, inventory cycles, uncertainty and financing costs—may produce similar patterns. The empirical mapping is difficult: national-account investment measures construction outlays, work in progress, installation costs and capitalized expenditures in different ways. Project completion dates may be uncertain, and firms can accelerate construction in response to prices. A fixed two-period delay may badly fit sectors where projects take months or many years.

Kydland–Prescott calibrated their framework to cyclical correlations and variances, rather than deriving the adequacy of the assumption from micro evidence alone. To test a pipeline mechanism, a researcher could use project-level starts, construction expenditures, completion milestones, utilization dates and financing terms, together with macroeconomic aggregates. A high aggregate model fit does not uniquely identify construction lags when other frictions are also calibrated.

### Pipeline accounting as a falsifiable restriction

The two-period toy model implies a measurable relationship among project starts, construction expenditures and completed capital. If the accounting convention is stable and no cancellations occur, a one-unit impulse to starts yields the spending sequence $(+1,+1,0,\ldots)$ and productive-capital additions $(0,+1,0,\ldots)$ when indexed by $K_{t+1}$ relative to the start date. If instead the measured expenditure jumps only when an asset is formally capitalized, an empirical analyst may see an apparent contemporaneous investment–capital link even though construction occurred earlier. The mapping from firm records to national accounts is thus part of the model, not a footnote.

Construction-stage shocks complicate the simple pipeline. Suppose a project begun in $t$ has a 10% chance of delay at its second stage. The expected number of on-time completions is then $0.9q_t$ and expected delayed completions $0.1q_t$, under independence and ignoring cancellation. Without tracking the delayed cohort, a researcher will falsely attribute lower current capital formation to weaker productivity or demand. The delay distribution can be estimated using micro project records and compared with the fixed-lag assumption.

The result is a useful identification warning: delayed output response is consistent with time-to-build, but not unique evidence for it. Capacity utilization and inventory adjustment can move output at different times even without physical construction delays. Empirical discrimination requires data on starts, milestone spending, completion and utilization, ideally over more than one policy or technology shock.

## 6. Exercises and solutions

**A.** For $q_t=4$ steady, $\delta=.04$, $\gamma=1$, calculate steady productive capital and spending. **Solution:** $K=4/.04=100$ units of productive stock and $I=2\cdot4=8$ expenditure units per period.

**B.** If one extra project starts at $t=0$, by how much do spending and productive capital change at $t=0$ and $t=1$, relative to a previously steady pipeline? **Solution:** spending rises one each period at $t=0$ and $t=1$; productive capital does not rise in $K_1$ but rises one in $K_2$, assuming $\gamma=1$.

**C.** Why can investment and output show different response peaks in a time-to-build economy? **Solution:** construction uses resources at initiation and during the pipeline, but productive capacity increases only after completion; timing and depreciation separate the peaks.

## 7. Original research and cross-links

[Kydland and Prescott (1982), *Time to Build and Aggregate Fluctuations*](https://www.minneapolisfed.org/~/media/files/research/prescott/papers/timetobuild.pdf) is the original source; [Prescott’s 2004 Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/2004/prescott/lecture/) provides later retrospective context, not a replacement for the 1982 paper; [2004 Nobel research chapter](../chapters/2004.md) discusses the larger model. Related: [calibrated DSGE](calibrated-dsge.md), [real business cycles](real-business-cycles.md), [business-cycle moments](business-cycle-moments.md), [Euler equation](euler-equation.md) and [policy invariance](policy-invariance.md).

**Provenance:** indexing and numbers are deliberately synthetic, with a stated completion convention. This is not a replication of the original paper; formal specialist review is pending.
