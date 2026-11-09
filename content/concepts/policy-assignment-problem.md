---
slug: policy-assignment-problem
title: "Policy assignment: targeting internal and external balance"
status: substantive-first-pass-unreviewed
revision: v4.9
related_prize_years: [1999, 2004]
---

# Policy assignment: targeting internal and external balance

## Definition and intellectual origin

The **policy assignment problem** asks how policymakers should assign distinct policy instruments to distinct objectives when each instrument affects several targets. A classic open-economy case is simultaneously pursuing internal balance—employment and price stability—and external balance—sustainable trade and financing—using combinations of fiscal demand management and expenditure-switching instruments such as the exchange rate. The question is not merely how many tools a government formally possesses, but whether their effects are sufficiently independent, predictable and politically feasible to correct multiple imbalances.

James Meade developed international balance and policy coordination questions in the early 1950s. Trevor Swan's diagrammatic approach made the internal/external balance tradeoffs visually tractable. Tinbergen's broader instrument–target framework stresses the number and independent effectiveness of instruments. These historical strands should not be collapsed into a claim that a single model describes every economy. The [1999 chapter](../chapters/1999.md) and [Mundell–Fleming concept](mundell-fleming.md) explain related transmission channels.

## A two-target linear assignment system

Let $f$ denote a fiscal-demand instrument, and $e$ a real depreciation instrument, both measured as changes around a baseline. Let $x$ be an internal output-gap improvement and $z$ an external trade-balance improvement. For teaching purposes suppose

$$
\begin{pmatrix}x\\z\end{pmatrix}=
\begin{pmatrix}a&b\\-c&d\end{pmatrix}
\begin{pmatrix}f\\e\end{pmatrix},
\quad a,b,c,d>0.
$$

Fiscal expansion stimulates internal demand ($a>0$) but worsens external balance ($-c<0$). Real depreciation raises external demand ($d>0$) and, under expenditure switching without adverse balance-sheet effects, output ($b>0$). The coefficient signs are maintained assumptions, not universal effects. Let targets be $x^*$ and $z^*$. The determinant of the policy matrix is $ad+bc>0$, so there is a unique linear assignment:

$$
f=\frac{dx^*-bz^*}{ad+bc},\qquad
 e=\frac{cx^*+az^*}{ad+bc}.
$$

This is a *feasibility* result. It does not assert that $e$ or $f$ is available under a currency union, that policymakers know the coefficients or that the solution minimizes distributional harm. If the two instrument-effect vectors are proportional, the determinant is zero and independent target adjustment is impossible in this static system.

## Worked example 1: two instruments, two targets

Choose a constructed policy matrix $A=\begin{pmatrix}2&1\\-1&2\end{pmatrix}$; thus $x=2f+e$ and $z=-f+2e$. Suppose policymakers require $x^*=5$ and $z^*=0$. The determinant is $5$, and the solution is $f=(2\times5-1\times0)/5=2$, $e=(1\times5+2\times0)/5=1$. Check: output improves by $2(2)+1=5$ and external balance changes by $-2+2(1)=0$. A fiscal-only expansion $f=2.5$, $e=0$ meets the output target but worsens external balance by 2.5 units.

## Worked example 2: policy restrictions

Suppose policymakers can only choose the fiscal instrument, so $e=0$, but still want $x=5$, $z=0$. The first equation implies $f=2.5$, which forces $z=-2.5$, contradicting the second target. If the government instead insists on external balance $z=0$, then $f=0$ and output does not improve. No rhetoric about coordinating agencies changes the rank of the available policy matrix. A peg may remove nominal depreciation as an independent tool, while capital restrictions or fiscal transfers may create other instruments subject to institutional limits.

## Why the assignment can fail in practice

Real depreciation may contract domestic output when imported inputs, foreign-currency debt and low trade elasticities dominate competitiveness benefits. The coefficient $b$ may become negative, invalidating the illustrative sign restrictions and changing the determinant. Fiscal multipliers vary across the cycle and with central-bank response. External sustainability also depends on capital flows, the stock of foreign liabilities and the intertemporal budget constraint, not only this period's trade balance. A stable linear solution may therefore be infeasible or socially undesirable.

Uncertainty makes assignment a decision problem rather than a system of exact equations. Suppose coefficients $a,b,c,d$ are estimated imprecisely: a small determinant means large instrument swings in response to small target errors. With inequality constraints (e.g., fiscal borrowing caps), policymakers may have to minimize a weighted target loss instead of hitting both goals exactly. Targets themselves may conflict: a policy that improves aggregate output can create region-specific inflation or unfair distribution of taxes. The model makes these tradeoffs visible but does not resolve democratic preference aggregation.

## Evidence, institutions and policy credibility

To use the model empirically, identify instrument shocks independently of the state of the economy. A fiscal expansion during a recession is endogenous to weakness; an exchange depreciation during a sudden stop is endogenous to financing pressure. Instrument-variable designs, narrative shocks, local projections and structural models can help, but must justify exogeneity and distinguish announcements from implementation. The effect of a policy also depends on what firms and households expect future governments to do.

Assignment is institutionally constrained by central-bank independence, legislative budget authority, exchange-rate arrangements, domestic political vetoes and international treaties. Coordination failures can mean that two agencies react to the same target and leave another unattended. Conversely, formally appointing an agency to a target cannot create a missing instrument. Link to [impossible trinity](impossible-trinity.md), [Marshall–Lerner](marshall-lerner-condition.md), [policy commitment](policy-commitment.md), and [time consistency](time-consistency.md) for binding institutional and dynamic concerns.

## Sources and claim scope

- [Meade (1951), *The Balance of Payments*](https://books.google.com/books/about/The_Balance_of_Payments.html?id=ekMrAAAAMAAJ): original policy-coordination research; bibliographic record only, complete text and proofs not independently checked.
- [Historical discussion of Meade and Swan (2023)](https://academic.oup.com/oxrep/article/39/2/164/7113958): secondary account of the internal/external balance diagram and research lineage.
- [Fleming (1962), *Domestic Financial Policies Under Fixed and Under Floating Exchange Rates*](https://doi.org/10.5089/9781451968873.024.A004): how monetary and fiscal instruments transmit under different exchange-rate systems.
- [Mundell (1963), *Capital Mobility and Stabilization Policy*](https://doi.org/10.2307/139336): capital mobility restricts instrument independence. The $2\times2$ numerical matrix is original to this manuscript.

## Assessment with complete answers

**Exercise 1.** With $x=2f+e$ and $z=-f+2e$, hit $x=0$, $z=5$. **Solution:** $f=(0-5)/5=-1$, $e=(0+2\times5)/5=2$; verify $-2+2=0$, $1+4=5$.

**Exercise 2.** What is the determinant for $A=\begin{pmatrix}1&2\\2&4\end{pmatrix}$? **Solution:** $1(4)-2(2)=0$, so its columns are proportional and two independent targets generally cannot both be controlled.

**Exercise 3.** Why is a computed instrument pair not automatically welfare maximizing? **Solution:** it ignores adjustment costs, volatility, distribution, uncertain coefficients and whether target values embody social preferences.

## Sensitivity and the rank of the instrument matrix

The determinant matters not only for existence but also for stability. A nearly singular assignment matrix makes small measurement errors in target values generate large, potentially infeasible instrument changes. For the illustrative matrix $A=\begin{pmatrix}2&1\\-1&2\end{pmatrix}$, the determinant is 5 and the inverse is

$$
A^{-1}=\frac15\begin{pmatrix}2&-1\\1&2\end{pmatrix}.
$$

Suppose the desired external improvement $z^*$ is revised upward by one unit while $x^*$ stays fixed. The required fiscal response falls by $1/5$ and the depreciation instrument rises by $2/5$; the two targets remain satisfied within the linear assumptions. If the relevant coefficients change during a crisis, the same adjustment can undershoot or overshoot. Institutions therefore need measurement, policy feedback and a review process, not a one-time allocation of tools. A fiscal authority that controls one instrument but faces a politically independent monetary authority cannot treat the assignment matrix as a unified choice without a coordination agreement.

## Scholarly status

The model is a constructed, **unreviewed** teaching approximation. Before publication, a researcher should check original Meade/Tinbergen/Swan works, the exact sign convention for the target variables, and the empirical robustness of any proposed application.
