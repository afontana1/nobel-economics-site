---
slug: creative-destruction
title: "Creative destruction: quality ladders, obsolescence and growth"
status: substantial-first-pass-unreviewed
revision: v4.1
related_prize_years: [2025, 2018]
---

# Creative destruction: quality ladders, obsolescence and growth

**Definition.** Creative destruction occurs when improved technologies or products replace older ones, creating value for consumers and successful innovators while reducing the commercial value of previous methods. Schumpeterian growth models make the arrival of quality improvements an endogenous outcome of costly research. The phrase does not imply that every closure or job loss raises welfare, or that competition policy should ignore adjustment costs. See [endogenous growth](endogenous-growth.md), [knowledge spillovers](knowledge-spillovers.md), [competition and innovation](competition-and-innovation.md), and the [2025 Nobel chapter](../chapters/2025.md).

## 1. A quality ladder and innovation arrival

Suppose a sector's leading quality level is $q$ and a successful entrant improves it by factor $\gamma>1$, replacing the old leader. If research generates innovations following a Poisson arrival process of intensity $\lambda$, the number of breakthroughs by time $t$ is a Poisson random variable with mean $\lambda t$. With $q_t=q_0\gamma^{N_t}$, expected *log* quality evolves as

$$
\mathbb E[\log q_t-\log q_0]=\lambda t\log\gamma.
$$

Thus the average log growth rate is $g=\lambda\log\gamma$. This equality follows from the deliberately simple quality-step process. A complete endogenous-growth equilibrium explains how firms choose research effort to determine $\lambda$, how monopolists charge prices, how households value quality, and how resources move between production and research. It also distinguishes *expected log quality* from the log of expected quality; those are not equal in general.

## 2. A fully specified synthetic growth calculation

Let $\gamma=1.10$ and innovation intensity $\lambda=.2$ per year. Then

$$
g=.2\log(1.1)\approx0.019062,
$$

or 1.906% expected log growth per year. Over five years the expected number of quality jumps is one, but an economy could experience zero, one or several jumps. The expected *level* quality multiplier is $\mathbb E[\gamma^{N_5}]=\exp(\lambda 5(\gamma-1))=e^{.1}\approx1.1052$, while the multiplier implied by expected log quality is $\exp(5g)=1.1$. This small Jensen difference is a useful check on careless descriptions of “average growth.” The calculation is illustrative, not a prediction about total factor productivity.

## 3. Incumbent profits, creative value and replacement risk

Assume a newly successful innovator earns constant monopoly flow profit $\pi$ until displaced by another innovation arriving at Poisson rate $\lambda$, with discount rate $r$. The incumbent value is

$$
V=\int_0^\infty e^{-(r+\lambda)t}\pi\,dt=\frac{\pi}{r+\lambda}.
$$

With $\pi=100$, $r=.05$, and $\lambda=.2$, the value is $400$. If competing research increases replacement risk to $.4$ but expected profit flow is unchanged, value falls to $100/.45\approx222.22$. The *threat* of future innovation reduces the expected return to current innovation. This is why a higher innovation arrival rate can generate more growth while also weakening the reward to any individual research project. The parameter $\lambda$ is not fixed independently of incentives in the complete Aghion–Howitt model.

## 4. Research incentives and welfare wedges

Let research input $L_R$ produce arrival rate $\lambda=\eta L_R$. A successful innovator obtains a prize related to incumbent value $V$ and pays research cost; a stylized private marginal condition compares $\eta V$ with the marginal wage or resource cost. Social value also includes consumer benefits of better products, the effect of new ideas on future discoveries, and the cost imposed on displaced incumbents. Because part of the incumbent's lost rent is a transfer rather than a destroyed resource, its private loss may exceed the corresponding social loss. Meanwhile innovators may not capture all consumer surplus. The net wedge between private and optimal research can therefore have either sign depending on the structure.

The original quality-ladder research distinguishes business stealing, intertemporal knowledge spillovers and monopoly distortions. An easy mistake is to assume a single positive “innovation externality” establishes that subsidizing all incumbent firms' research is always desirable. Strong incumbents may use patents to block entrants; entrants may duplicate research at real cost; and monopolies may ration access. Competition can encourage innovation by threatening laggards or discourage it by shrinking rents, so the sign of policy effects is not universal.

## 5. Economic transition and distribution

Creative destruction changes more than aggregate production. It can eliminate an occupational skill's market value, shift regions' tax bases and make collateral obsolete. A model with instantaneous reallocation of labor understates unemployment, retraining, credit friction and household risk. The welfare effect of innovation should include buyer gains, new product quality, employment transitions, displaced-capital losses and environmental externalities. Social insurance can alter private attitudes toward innovation without changing the technological frontier.

An important distinction is between product innovation, process innovation, and organizational changes. A new quality rung in one product can generate different employment effects from automation that lowers the labor required per unit of output. Patents and firm entry data may show a sequence of winners without measuring the social value of improvement. Research into [directed technical change](directed-technical-change.md) connects innovation incentives to which labor groups and resource uses improve.

## 6. Solved exercises

**A.** With $\gamma=1.2$ and $\lambda=.1$, find expected log quality growth. **Solution:** $g=.1\log(1.2)\approx.01823$ per year; it is not 20% growth per year because a 20% quality step occurs only stochastically.

**B.** A monopolist earns $\pi=60$, faces replacement intensity $.15$ and discount rate $.05$. **Solution:** the continuation value is $60/(.05+.15)=300$ in the constant-profit Poisson benchmark.

**C.** A research subsidy doubles $L_R$ when $\lambda=\eta L_R$. Does welfare certainly double? **Solution:** no. Innovation rates and expected growth respond linearly under this narrow technology, while research costs, duplication, replacement of existing profits and consumer surplus are not linear.

**D.** An industry loses half its firms after a product innovation. Is that itself proof of productive efficiency? **Solution:** no. Exit could reflect improved quality, demand recession, merger policy or credit distress. One needs technology, output, price and welfare measures to identify the channel.

## 7. Original research and boundaries

[Aghion and Howitt (1992)](https://doi.org/10.2307/2951599) develop the foundational Schumpeterian growth model, including research incentives and obsolescence. [Romer (1990)](https://doi.org/10.1086/261725) provides a different expanding-variety model, and the [2025 chapter](../chapters/2025.md) surveys creative-destruction contributions. All Poisson calculations above are synthetic, while the qualitative business-stealing mechanism is grounded in published research. Equilibrium proofs, employment transitions and original empirical claims still require expert re-review.


## 8. A further stochastic-calculus distinction and evaluation protocol

For a Poisson arrival process with intensity $\lambda$, the chance of at least one innovation in a horizon $t$ is $1-e^{-\lambda t}$. With $\lambda=.2$ and $t=5$, that is $1-e^{-1}\approx0.6321$, although the *expected number* of innovations is exactly one. These are different statistics. The expected number of entrants cannot be interpreted as the probability that a particular incumbent is displaced unless the process and displacement mapping are explicitly stated. In multi-product industries an innovation might affect only one product line and leave the company intact.

To evaluate a creative-destruction policy empirically, track new-product quality, adoption, prices, firm survival, wage trajectories, and changes in local public finances. The welfare effect depends on what those firms and workers would have done without the new technology. Counting only surviving innovators overstates gains if the displaced workers experience sustained losses, while counting only closures understates benefits from consumer price declines. A credible analysis must specify the counterfactual, the horizon, and whether measured output is quality adjusted. Innovation policy can be simultaneously growth-promoting and distributionally disruptive.
