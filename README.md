# Thermal Reservoir Rate Flatness

**How much spatial support does a fermionic reservoir need to prepare thermal correlations at a prescribed relaxation rate?** For a one-dimensional hopping chain at fixed positive temperature, allowing a small variation in the rates changes the optimal accuracy law.

Let $`R`$ be the jump support diameter in lattice spacings and normalize the maximum occupation relaxation rate to one. The rate lies in $`[1-\eta,1]`$ at every momentum. For fixed $`B=2\beta |J|\gt 0`$, let $`\kappa=\operatorname{arsinh}(\pi/B)`$. The error is the largest absolute stationary occupation error over the Brillouin zone, equivalently the one-particle covariance operator norm error.

| Allowed rate variation | Optimal stationary covariance error |
| --- | --- |
| Exactly flat rate | $`\Theta_B(e^{-\kappa R})`$ |
| Any fixed $`0\lt\eta\lt1`$ | $`\exp[-2R\log R+O_{B,\eta}(R)]`$ |
| $`\eta_R=O(e^{-\kappa R})`$ | $`\Theta(e^{-\kappa R})`$, with constants depending on $`B`$ and the allowed prefactor |

For a changing tolerance $`\eta_R`$, the optimal error is $`o(e^{-\kappa R})`$ exactly when $`\eta_R e^{\kappa R}\to\infty`$. In particular, with $`\eta_R=e^{-\alpha R}`$ and $`0\lt\alpha\lt\kappa`$, the construction still gives superexponential accuracy.

The construction uses a positive Padé gain-to-loss ratio and a common polynomial factor to set the rate. Spectral factorization turns the two rates into one gain and one loss jump per site, each supported on at most $`R+1`$ consecutive fermionic sites. Both accuracy laws use the same peak-rate budget. For example, at $`B=1`$ and $`R=6`$, a reservoir with rates in $`[0.88,1]`$ gives error at most $`8.70\times10^{-14}`$. Every exactly flat reservoir at that range has error at least $`1.32\times10^{-6}`$.

## Read the science

| Question | Scientific account |
| --- | --- |
| Which physical jumps and relaxation rates are available? | [Model and realizability](science/model.md) |
| Why do the approximation classes differ? | [Minimax bounds and construction](science/minimax.md) |
| How small can the permitted rate variation be? | [Crossover and coupling precision](science/crossover.md) |
| What transfers to finite rings, lower temperatures or inhomogeneous reservoirs? | [Operational consequences](science/implications.md) |
| Which techniques and results come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [scientific overview](science/README.md) connects the model, construction, converse and scope. The [learning bridge](learning/ANCHOR_BRIDGE.md) connects Rivas and Huelga's *Open Quantum Systems. An Introduction* to the reservoir calculation. The [30 milestones](learning/MILESTONES.md) give a route through the proofs. The [LLM reading guide](llms.txt) maps specific questions to their authoritative sections.

## Reproduce the finite checks

```bash
python3 verification/run_checks.py
```

The [verification guide](verification/README.md) describes the exact rational bounds and high-precision corroboration. The [proofs](science/minimax.md) establish the continuum minimax statements. The result concerns native fermionic gain and loss, stationary covariance accuracy and mode relaxation. Exact Gibbs stationarity, global finite-size state error and microscopic implementation cost have separate conditions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
