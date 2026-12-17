# Thermal Reservoir Rate Flatness

**How much spatial support does a fermionic reservoir need to prepare thermal correlations at a prescribed relaxation rate?** For a one-dimensional hopping chain at fixed positive temperature, allowing a small variation in the rates changes the optimal accuracy law.

Let $`R`$ be the jump support diameter in lattice spacings and normalize the maximum occupation relaxation rate to one. The rate lies in $`[1-\eta,1]`$ at every momentum. For fixed $`B=2\beta |J|\gt 0`$, let $`\kappa=\mathrm{arsinh}(\pi/B)`$. The error is the largest absolute stationary occupation error over the Brillouin zone, equivalently the one-particle covariance operator norm error.

| Allowed rate variation | Optimal stationary covariance error |
| --- | --- |
| Exactly flat rate | $`\Theta_B(e^{-\kappa R})`$ |
| Any fixed $`0\lt\eta\lt1`$ | $`\exp[-2R\log R+O_{B,\eta}(R)]`$ |
| $`\eta_R=O(e^{-\kappa R})`$ | $`\Theta(e^{-\kappa R})`$, with constants depending on $`B`$ and the allowed prefactor |

For a changing tolerance $`\eta_R`$, the optimal error is $`o(e^{-\kappa R})`$ exactly when $`\eta_R e^{\kappa R}\to\infty`$. In the [near-critical window](science/critical_prefactor.md), set $`M_R=\eta_R e^{\kappa R}\to\infty`$ and suppose $`\log M_R\log\log M_R=o(R)`$. The optimal leading coefficient is now known:

```math
\log\frac{E_R(\eta_R)}{e^{-\kappa R}}
=-\left(\frac{2}{\kappa}+o(1)\right)\log M_R\log\log M_R.
```

For example, with $`\eta_R=R^a e^{-\kappa R}`$ and fixed $`a\gt0`$, the relative covariance error improves superpolynomially at the same support and peak rate. A weighted projection of the thermal pole moments attains the law. Separately, with $`\eta_R=e^{-\alpha R}`$ and $`0\lt\alpha\lt\kappa`$, the Padé construction still gives superexponential accuracy; its optimal leading coefficient is open.

The construction uses a positive Padé gain-to-loss ratio and a common polynomial factor to set the rate. Spectral factorization turns the two rates into one gain and one loss jump per site, each supported on at most $`R+1`$ consecutive fermionic sites. Both accuracy laws use the same peak-rate budget. For example, at $`B=1`$ and $`R=6`$, a reservoir with rates in $`[0.88,1]`$ gives error at most $`8.70\times10^{-14}`$. Every exactly flat reservoir at that range has error at least $`1.32\times10^{-6}`$.

On an $`N`$-site ring, controlling the entire stationary state in trace distance requires a growing diameter even at fixed error. The [optimal diameter](science/finite_ring_optimum.md) is $`(\log N)/(2\kappa)+O(1)`$ at exactly flat relaxation and $`(1+o(1))(\log N)/(4\log\log N)`$ at fixed positive rate variation. Both laws allow the rate band to be imposed only at the ring momenta.

## Read the science

| Question | Scientific account |
| --- | --- |
| Which physical jumps and relaxation rates are available? | [Model and realizability](science/model.md) |
| Why do the approximation classes differ? | [Minimax bounds and construction](science/minimax.md) |
| How small can the permitted rate variation be? | [Crossover and coupling precision](science/crossover.md) |
| What accuracy follows from a growing prefactor just above critical ripple? | [Sharp intermediate asymptotic](science/critical_prefactor.md) |
| What diameter controls trace distance on a finite ring? | [Global thermal accuracy](science/finite_ring_optimum.md) |
| What changes at lower temperatures or with inhomogeneous reservoirs? | [Operational consequences](science/implications.md) |
| Which techniques and results come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [scientific overview](science/README.md) connects the model, construction, converse and scope. The [learning bridge](learning/ANCHOR_BRIDGE.md) connects Rivas and Huelga's *Open Quantum Systems. An Introduction* to the reservoir calculation. The [30 milestones](learning/MILESTONES.md) give a route through the proofs. The [LLM reading guide](llms.txt) maps specific questions to their authoritative sections.

## Reproduce the finite checks

```bash
python3 verification/run_checks.py
python3 verification/check_finite_ring.py
python3 -m pip install -r verification/requirements.txt
python3 verification/check_critical_prefactor.py
```

The [verification guide](verification/README.md) describes the rational certificates and high-precision checks. On a 64-site ring with $`B=1`$ and $`R=6`$, the verifier certifies global trace distance above $`10^{-11}`$ for every exactly flat reservoir and below $`10^{-11}`$ for the Padé reservoir with 12% rate variation. The model charges jump support and evolution under the effective gain/loss generator.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
