---
slug: competitive-insurance-equilibria
title: "Competitive insurance under adverse selection"
status: substantial-revision-unreviewed
revision: v3.1
related_prize_years: [2001]
---

# Competitive insurance under adverse selection

## 1. Why incentive compatibility is not equilibrium

An insurance company may offer a menu that induces customers of different risks to select the intended policies. **Competitive insurance equilibrium** requires more: no other insurer can introduce a contract or menu yielding positive expected profit given the contracts that customers would choose and the market's rules. Rothschild and Stiglitz (1976) showed that asymmetric information can produce separating contracts, but that the plausible separating allocation need not always withstand entry; indeed the classical model can lack any pure-strategy competitive equilibrium under some parameter values.

This is a market-organization result, not a claim that adverse selection inevitably eliminates all insurance. Equilibrium existence depends on risk distributions, outside options, feasible contracts and timing (including whether firms may withdraw policies after deviations). It is wrong to treat “both types like their assigned policies” as a complete equilibrium proof.

## 2. Two-type setup

A consumer has wealth $W$, faces a loss $L$, and has privately known risk $q\in\{q_L,q_H\}$, where $0<q_L<q_H<1$. A contract charges premium $P$ and pays indemnity $I$ after loss. With strictly increasing, concave utility $u$, expected utility is

$$
U_q(P,I)=(1-q)u(W-P)+q\,u(W-L+I-P).
$$

The insurer's expected profit is $\pi_q=P-qI$ when it covers a known type. An actuarially fair zero-profit contract satisfies $P=qI$. Full insurance means $I=L$, leaving identical wealth $W-P$ in both states. With strictly risk-averse consumers and known types, full insurance at a fair premium is attractive; adverse selection changes feasible cross-type offers.

A proposed separating menu $(P_L,I_L)$, $(P_H,I_H)$ must satisfy **incentive compatibility**:

$$
U_{q_L}(P_L,I_L)\geq U_{q_L}(P_H,I_H),
\quad U_{q_H}(P_H,I_H)\geq U_{q_H}(P_L,I_L),
$$

as well as participation relative to no insurance. The classical separating candidate often gives the high-risk type full insurance at its actuarially fair cost while restricting low-risk coverage to discourage high-risk imitation. The low-risk restriction is an information distortion, not evidence of a preference for inadequate protection.

## 3. First worked example: a separating menu

Take $W=200$, $L=100$, $q_L=.10$, $q_H=.40$ and $u(w)=\log w$. The high-risk fair full-insurance policy is $(P_H,I_H)=(40,100)$; consumption is 160 in both states and its utility is $\log160\approx5.07517$.

Consider a partial low-risk policy $(P_L,I_L)=(1.5,15)$. Its expected profit on the low type is $1.5-.1(15)=0$. The high-risk type's utility from pretending to be low risk is

$$
.6\log(198.5)+.4\log(113.5)\approx5.067,
$$

less than $\log160$. High-risk customers therefore prefer their own policy. Low-risk consumers obtain

$$
.9\log(198.5)+.1\log(113.5)\approx5.2348,
$$

which exceeds $\log160$; they do not mimic high-risk customers. Each type also prefers its policy to remaining uninsured: for low risk the uninsured utility is $.9\log200+.1\log100\approx5.2290$; for high risk it is $.6\log200+.4\log100\approx5.0211$.

Thus the illustrative menu is **incentive compatible, individually rational and zero profit by type**. It is *not* thereby proven to be a Rothschild–Stiglitz equilibrium. The low-risk indemnity 15 is chosen for pedagogy rather than derived as the competition-optimal separating boundary; the equilibrium would require testing every feasible profitable entrant deviation.

## 4. Second worked example: a pooling policy vulnerable to entry

Suppose half of customers are low risk and half high risk, so the average loss probability is $.25$. A pooled full-insurance contract at premium 25 offers wealth 175 in either state, utility $\log175\approx5.16479$, and zero **average** profit if the original 50–50 population is retained.

Now an entrant offers partial insurance $(P,I)=(2.5,15)$. Low-risk utility becomes

$$
.9\log197.5+.1\log112.5\approx5.22946
>\log175.
$$

High-risk utility from the entrant becomes $.6\log197.5+.4\log112.5\approx5.06062<\log175$. Thus only low risks switch, and the entrant makes profit $2.5-.1(15)=1$ on each. The former pooled insurer is left with high-risk customers at a premium calibrated to the *original* pool and cannot break even. This is **cream-skimming**, a concrete reason why zero expected profit in a proposed pool is not sufficient for equilibrium.

The numerical logic depends on log utility, feasible partial policies and an entrant able to target types through self-selection. It does not prove that all pooling policies or all competitive-insurance models fail: withdrawal rules and equilibrium concepts matter.

## 5. Why nonexistence is possible

In the standard one-period competitive-offer game, an insurer cannot sustain a contract making losses; and an entrant can attract any group whose expected premiums exceed claims. A pooling contract can be undermined by policies disproportionately attractive to low-risk clients. Conversely, in some parameter configurations a menu of separating contracts leaves enough gain from a strategically chosen pooling offer that an entrant can attract both types profitably. If every candidate faces some profitable deviation, no pure-strategy equilibrium exists. The conclusion is parameter- and game-dependent: it is not a general failure of rational choice or of all insurance markets.

Different refinements—allowing incumbent policy withdrawal, renegotiation, search frictions, insurer capital requirements, mandated coverage or explicit risk adjustment—change predicted prices and coverage. A government subsidy can increase coverage but does not automatically remove incentives to sort customers. Risk-rating regulations and guaranteed issue rules affect both equity and selection, and analysis needs a full incidence model.

## 6. Data and empirical identification

To investigate adverse selection, researchers want variation in plan generosity, claims risk, prices and choice opportunities, ideally with exogenous premiums or menu changes. Merely observing that buyers of comprehensive insurance have high claims does not establish adverse selection; risk aversion, moral hazard, patient needs or favorable selection can confound the comparison. An identification strategy might use regulatory changes, randomized menu experiments or credible instrumental variables, with explicit exclusion restrictions.

A full welfare analysis requires information on health risk, risk aversion, liquidity constraints, insurer costs, distributional transfers and the non-insurance outside option. The theoretical equations describe types under maintained assumptions, not empirical estimates for real households.

## 7. Worked exercises

**Exercise A.** With $q_L=.1$, $I_L=15$, and $P_L=1.5$, find insurer profit per low-risk customer. **Solution:** $1.5-(.1)(15)=0$.

**Exercise B.** Under a 50–50 type mixture, what is the break-even full-insurance premium? **Solution:** average loss probability $.5(.1)+.5(.4)=.25$; premium $.25(100)=25$.

**Exercise C.** Compute an entrant's low-risk profit when $P=2.5$ and $I=15$. **Solution:** $2.5-1.5=1$. The higher-risk type would cost $2.5-.4(15)=-3.5$ if it bought the policy, hence self-selection matters.

**Exercise D.** Does the separating menu in Section 3 establish competitive equilibrium? **Solution:** no. It verifies individual rationality, cross-type selection and zero profit, but does not show that every potential entrant contract is unprofitable.

## 8. Sources, connections and limits

- **Primary:** [Rothschild and Stiglitz (1976), *Equilibrium in Competitive Insurance Markets*](https://doi.org/10.2307/1885326), *Quarterly Journal of Economics* 90(4): 629–649. Publisher record and accessible article opening checked.
- **Related selection models:** [Akerlof (1970), *The Market for “Lemons”*](https://doi.org/10.2307/1879431); a model of adverse selection that is different from the insurer competition game.
- **Related mechanism concept:** [Screening](screening.md) uses menus and incentive constraints; competitive entry adds another set of constraints.

Cross-links: [adverse selection](adverse-selection.md), [screening](screening.md), [incentive compatibility](incentive-compatibility.md), [moral hazard](moral-hazard.md), [principal–agent](principal-agent.md), and the [2001 Nobel chapter](../chapters/2001.md). All numerical cases are synthetic. The full nonexistence theorem, exact original game form and empirical studies need expert cross-check and replication. **Editorial status: substantial teaching revision, unreviewed.**
