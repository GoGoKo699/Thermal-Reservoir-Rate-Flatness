# Thirty milestones for thermal reservoir rate flatness

The map allocates **12 milestones to background and preliminaries** and **18 to the scientific results**. The first phase connects an occupied or empty mode to the finite-range optimization problem. The second develops the flat-rate benchmark, the variable-rate construction and converse, and the crossover between them. It ends by connecting the proofs to the preparation task and its assumptions.

The selected source is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems. An Introduction*, arXiv:1104.5242v2. The [anchor bridge](ANCHOR_BRIDGE.md) identifies the relevant sections, translates their notation and works through one mode. The [science overview](../science/README.md) links the complete results and proofs.

| Milestones | Subject |
| --- | --- |
| [M01–M04](#m01-a-single-fermionic-occupation) | Occupation, thermal weights and the Lindblad generator |
| [M05–M08](#m05-translated-linear-fermionic-jumps) | Translation invariance, finite support and positive rate realization |
| [M09–M12](#m09-an-error-criterion-across-momenta) | Covariance error and the reservoir optimization |
| [M13–M16](#m13-the-flat-rate-reduction) | Flat-rate upper and lower bounds |
| [M17–M24](#m17-padé-polynomials-for-thermal-odds) | Physical Padé construction, converse and finite-range witness |
| [M25–M30](#m25-rate-variation-below-the-flat-error-scale) | Shrinking tolerance, exact stationarity and whole-state accuracy |

## Phase I · Background and preliminaries

### M01 A single fermionic occupation

**Central question.** What is the physical quantity that the reservoir sets?

**Understanding target.** Interpret the number operator as the projector onto the occupied state of a fermionic mode. Its expectation is a probability between zero and one.

**Dependencies and story role.** None. The occupation supplies the scalar quantity whose target, time evolution and stationary error the project compares.

**Conceptual connection.** Obtaining an occupation from a quantum state requires only one observable. The later covariance metric collects the corresponding information across all momenta.

**Sources.** [Model](../science/model.md).

### M02 Thermal odds on the cosine band

**Central question.** How does a Gibbs weight determine a one-mode occupation?

**Understanding target.** Normalize the empty and occupied weights one and $`e^{-x}`$ to obtain $`1/(1+e^x)`$. For this chain $`x=B\cos k`$ with $`B=2\beta|J|`$.

**Dependencies and story role.** M01. This supplies the positive-temperature target.

**Conceptual connection.** At half filling the occupations at opposite energies add to one. Evenness in momentum and this energy symmetry simplify distinct parts of the proof.

**Sources.** [Model](../science/model.md), [Rivas–Huelga §6.2.8](https://arxiv.org/pdf/1104.5242v2#page=73).

### M03 Gain and loss as two-state dynamics

**Central question.** What moves the probability of an occupied mode?

**Understanding target.** Explain why gain contributes $`p(1-n)`$ and loss contributes $`-qn`$. Solve the resulting scalar equation to identify its fixed point and decay exponent.

**Dependencies and story role.** M01. This supplies the one-mode dynamical balance.

**Conceptual connection.** The stationary probability $`p/(p+q)`$ and the relaxation rate $`p+q`$ encode different features of the same generator.

**Sources.** [Rivas–Huelga §5.1](https://arxiv.org/pdf/1104.5242v2#page=35), [Rivas–Huelga §5.4](https://arxiv.org/pdf/1104.5242v2#page=45), [Anchor bridge](ANCHOR_BRIDGE.md).

### M04 A physical Markov generator

**Central question.** Where do the rates come from in the quantum master equation?

**Understanding target.** Identify the Hamiltonian and jump terms in the Lindblad generator. A gain jump proportional to $`c^{\dagger}`$ and a loss jump proportional to $`c`$ generate the respective transitions with rates given by their squared amplitudes.

**Dependencies and story role.** M01 and M03. This embeds the probability dynamics in the quantum setting.

**Conceptual connection.** Using genuine jump operators implements a completely positive evolution. A candidate approximant must therefore correspond to physical, nonnegative rates.

**Sources.** [Rivas–Huelga §5.2](https://arxiv.org/pdf/1104.5242v2#page=37), [Anchor bridge](ANCHOR_BRIDGE.md).

### M05 Translated linear fermionic jumps

**Central question.** What do translation invariance and a support diameter constrain?

**Understanding target.** Track a fixed gain or loss coefficient vector as it is translated along the chain. Diameter $`R`$ means each template can be placed inside $`R+1`$ consecutive sites.

**Dependencies and story role.** M04. This connects the primitive reservoir terms to the charged spatial resource.

**Conceptual connection.** Locality refers to fermionic creation and annihilation operators on those sites. A spin representation has its own locality accounting.

**Sources.** [Model](../science/model.md#supported-jumps-and-their-symbols).

### M06 Independent momentum occupations

**Central question.** How does one translated jump family act on all momenta?

**Understanding target.** Use the discrete Fourier transform on a ring to express the sum over translated dissipators as a sum over momentum modes. Recognize that a translation-invariant, number-conserving quadratic Hamiltonian commutes with the mode occupations.

**Dependencies and story role.** M03–M05. This connects the chain generator to the one-mode equations.

**Conceptual connection.** The same coefficient vector prescribes every momentum rate. Choosing rates independently at individual momenta amounts to a different resource model.

**Sources.** [Model](../science/model.md#supported-jumps-and-their-symbols), [Rivas–Huelga §5.2](https://arxiv.org/pdf/1104.5242v2#page=37).

### M07 Range becomes trigonometric degree

**Central question.** Why is the degree of a squared Fourier amplitude at most the support diameter?

**Understanding target.** Write the amplitude with powers $`0,\ldots,R`$ after translating the template. In a squared modulus only differences of powers appear, so the largest possible absolute harmonic is $`R`$.

**Dependencies and story role.** M05 and M06. This converts locality into an algebraic restriction.

**Conceptual connection.** A phase from shifting the support cancels in the rate. Degree is governed by coefficient separation, independent of where the support begins.

**Sources.** [Model](../science/model.md#supported-jumps-and-their-symbols).

### M08 From positive rates to physical jumps

**Central question.** When do prescribed trigonometric rates admit finite-support jump operators?

**Understanding target.** Use Fejér–Riesz factorization to understand why a nonnegative trigonometric polynomial of degree at most $`R`$ is a squared modulus of an amplitude on $`R+1`$ sites.

**Dependencies and story role.** M04 and M07. This supplies the reverse implication from approximation to an attainable generator.

**Conceptual connection.** Apply the factorization separately to gain and loss. Parseval's identity relates the rate averaged over momentum to the squared norm of the jump coefficients.

**Sources.** [Model](../science/model.md#supported-jumps-and-their-symbols), [Anchor bridge](ANCHOR_BRIDGE.md).

### M09 An error criterion across momenta

**Central question.** What does uniform stationary covariance error measure?

**Understanding target.** Identify the operator norm error for a translation-invariant single-particle covariance as the supremum of the absolute occupation error over momenta.

**Dependencies and story role.** M02 and M06. This identifies the quantity optimized in the theorem.

**Conceptual connection.** A uniform covariance guarantee controls every normalized one-particle direction. A finite-ring many-body state comparison additionally depends on the number of modes.

**Sources.** [Model](../science/model.md#covariance-evolution-and-stationary-state), [Implications](../science/implications.md).

### M10 Fourier tails and complex singularities

**Central question.** Why does accessing complex momenta help bound real-momentum error?

**Understanding target.** Connect the distance to the closest complex pole with the decay of high Fourier coefficients. Recognize that a degree-$`R`$ trigonometric polynomial cannot contribute to harmonics above $`R`$.

**Dependencies and story role.** M07 and M09. This supplies the approximation tools used for the flat benchmark.

**Conceptual connection.** Fourier truncation gives an upper bound through the tail sum. One omitted Fourier coefficient gives a lower bound in uniform norm.

**Sources.** [Minimax bounds](../science/minimax.md).

### M11 A ratio and a relaxation spectrum

**Central question.** Which changes to gain and loss leave the occupation unchanged?

**Understanding target.** Understand that multiplying both rates by the same positive factor preserves $`p/(p+q)`$ and changes $`p+q`$. A degree constraint on the rates constrains which factors are realizable.

**Dependencies and story role.** M03 and M07–M08. This identifies the extra freedom in variable-rate reservoirs.

**Conceptual connection.** The denominator in the occupation ratio is the physical relaxation spectrum. An approximation is usable only if the sum of rates meets the same normalized budget.

**Sources.** [Model](../science/model.md), [Anchor bridge](ANCHOR_BRIDGE.md).

### M12 The complete optimization problem

**Central question.** What are the feasible set, resource and error in the comparison?

**Understanding target.** Formulate $`E_R(\eta)`$ as the optimal uniform occupation error at support diameter $`R`$ over nonnegative gain and loss rates satisfying $`1-\eta\leq p+q\leq 1`$. Explain what is fixed as $`R`$ grows.

**Dependencies and story role.** M02–M11. This integrates the physical model and the approximation problem.

**Conceptual connection.** The peak cap stays at one for both flat and variable rates. Varying $`\eta`$ changes the permitted spread while holding the spatial budget and target fixed.

**Sources.** [Model](../science/model.md), [Scientific overview](../science/README.md).

## Phase II · Scientific results

### M13 The flat-rate reduction

**Central question.** What approximation problem is left when every momentum relaxes at rate one?

**Understanding target.** Reduce the stationary occupation to the numerator $`p`$, with $`q=1-p`$ and both rates nonnegative. The feasible occupations are degree-$`R`$ trigonometric polynomials taking values in $`[0,1]`$.

**Dependencies and story role.** M07–M08, M10 and M12. This starts the flat-rate proof.

**Conceptual connection.** The rate interval restricts more than the waiting time. Exact flatness removes the occupation's variable denominator.

**Sources.** [Minimax bounds](../science/minimax.md#exactly-flat-total-rate).

### M14 The closest thermal poles

**Central question.** Which singularities set the flat-rate exponent?

**Understanding target.** Trace a Fermi–Dirac pole at $`x=\pm i\pi`$ through $`x=B\cos k`$. The closest poles have distance $`\kappa=\mathrm{arsinh}(\pi/B)`$ from the real momentum line.

**Dependencies and story role.** M02 and M10. This identifies the decay scale in the Fourier tail.

**Conceptual connection.** Temperature and bandwidth enter together through $`B`$. The first pair of simple poles matters because all further pairs lie farther from the real axis.

**Sources.** [Minimax bounds](../science/minimax.md#exactly-flat-total-rate).

### M15 The unavoidable omitted harmonic

**Central question.** How does the first relevant omitted mode force an error?

**Understanding target.** Track the cancellation of nonzero even harmonics and use the first odd index above $`R`$. Its Fourier coefficient has nonzero leading exponential magnitude and remains in the error for any admissible flat-rate numerator.

**Dependencies and story role.** M10 and M13–M14. This supplies the flat-rate lower bound.

**Conceptual connection.** Estimating a Fourier coefficient of the residual by its uniform norm gives a guarantee over all candidate reservoirs.

**Sources.** [Minimax bounds](../science/minimax.md#exactly-flat-total-rate).

### M16 A physical flat-rate benchmark

**Central question.** Can a Fourier approximation meet both positivity and the rate cap?

**Understanding target.** Truncate the Fourier series at degree $`R`$. For fixed $`B`$, the target is uniformly separated from zero and one, so sufficiently small truncation error keeps the numerator between them.

**Dependencies and story role.** M08 and M13–M15. This matches the flat lower bound with a physical construction.

**Conceptual connection.** The resulting gain and loss sum to one exactly. Their independent spectral factors realize the optimum error order $`e^{-\kappa R}`$.

**Sources.** [Minimax bounds](../science/minimax.md#exactly-flat-total-rate).

### M17 Padé polynomials for thermal odds

**Central question.** How can polynomial gain and loss encode an exponential ratio?

**Understanding target.** Use the diagonal Padé pair $`P_m(-x)`$ and $`P_m(x)`$ for the rates. Their ratio approximates the prescribed odds, and each converges uniformly on the energy interval to a strictly positive function.

**Dependencies and story role.** M02, M08 and M11–M12. This introduces the variable-rate construction.

**Conceptual connection.** The occupation divides a polynomial by the sum of a pair. It approximates a Fermi–Dirac function by first approximating the underlying exponential odds.

**Sources.** [Minimax bounds](../science/minimax.md#padé-construction-with-bounded-total-rate).

### M18 Factorial accuracy of the ratio

**Central question.** Where does the faster convergence appear in the construction?

**Understanding target.** Connect the Padé residual's integral formula with the factorial prefactor. Positivity allows the residual to be divided by bounded denominators to control the occupation error.

**Dependencies and story role.** M17. This fixes the leading order of the construction's error.

**Conceptual connection.** The residual bounds the logarithm of the error above by $`-2m\log m+O(m)`$ for the degree-$`m`$ pair at fixed $`B`$. The physical range also includes the rate correction.

**Sources.** [Minimax bounds](../science/minimax.md#padé-construction-with-bounded-total-rate).

### M19 Flattening the total rate

**Central question.** How can the reservoir keep every mode's rate near one without changing the Padé occupation?

**Understanding target.** Approximate the reciprocal of the sum of the Padé polynomials by a positive polynomial. Multiply both by the same factor and choose a common normalization to meet the peak cap.

**Dependencies and story role.** M11 and M17–M18. This enforces the physical constraint on the upper construction.

**Conceptual connection.** For each fixed positive $`\eta`$, the correction needs only a bounded number of degrees as $`R`$ grows. Keeping that cost in the budget preserves the leading error exponent.

**Sources.** [Minimax bounds](../science/minimax.md#padé-construction-with-bounded-total-rate), [Crossover](../science/crossover.md).

### M20 Realizing the positive Padé rates

**Central question.** How do the corrected polynomials become a reservoir with bounded couplings?

**Understanding target.** Compose the corrected energy polynomials with $`B\cos k`$ and factor both nonnegative rates into supported amplitudes. The lower cap on their sum controls occupation relaxation.

**Dependencies and story role.** M06–M08 and M17–M19. This turns the rational upper bound into a physical construction.

**Conceptual connection.** Only one gain and one loss template are needed. The squared coefficient norms are bounded by the rate cap through the average of their sum.

**Sources.** [Model](../science/model.md), [Minimax bounds](../science/minimax.md#padé-construction-with-bounded-total-rate).

### M21 Symmetrizing a possible competitor

**Central question.** Why can the converse work with polynomials in $`x`$?

**Understanding target.** Average each of the two rates under $`k\mapsto -k`$. Their new ratio is a rate-weighted average of the original occupations at the two points, where the target is identical.

**Dependencies and story role.** M02, M07, M11 and M12. This reduces every competitor to even trigonometric rates without increasing its error.

**Conceptual connection.** Even trigonometric polynomials are ordinary polynomials in $`\cos k`$. The rate bounds and physical realizability survive the averaging.

**Sources.** [Minimax bounds](../science/minimax.md#a-finite-difference-lower-bound-with-rate-tolerance).

### M22 Eliminating the polynomial loss rate

**Central question.** How can finite differences expose the cost of approximating the thermal ratio?

**Understanding target.** Recognize that good occupation accuracy makes $`e^x p(x)-q(x)`$ uniformly small. Apply $`R+1`$ forward differences on a grid to remove the degree-$`R`$ polynomial $`q`$.

**Dependencies and story role.** M07 and M21. This isolates the exponential multiplied by the positive gain polynomial.

**Conceptual connection.** The difference of an exponential times a polynomial is an exponential times a transformed polynomial. The next step controls how much that transform can suppress the positive gain.

**Sources.** [Minimax bounds](../science/minimax.md#a-finite-difference-lower-bound-with-rate-tolerance).

### M23 Recovering gain from the differences

**Central question.** Which stability estimate closes the variable-rate converse?

**Understanding target.** Invert the transformed difference operator on degree-$`R`$ polynomials using the finite series allowed by nilpotence. A positive gain at a fixed endpoint then gives a lower bound on the residual.

**Dependencies and story role.** M12 and M22. This matches the leading error exponent for fixed positive tolerance.

**Conceptual connection.** The inverse can amplify a small residual by $`\exp[2R\log R+O(R)]`$. The gain endpoint and the factorization together make the resulting optimum a statement about all admissible physical reservoirs.

**Sources.** [Minimax bounds](../science/minimax.md#a-finite-difference-lower-bound-with-rate-tolerance).

### M24 A finite-range witness

**Central question.** What can be checked before reaching the asymptotic regime?

**Understanding target.** Read the analytic bounds for the $`B=1`$ examples. Compare the Padé construction's uniform error upper bound and the flat benchmark's Fourier lower bound at the same range and peak rate.

**Dependencies and story role.** M15–M16 and M18–M20. This makes the proved comparison concrete at finite $`R`$.

**Conceptual connection.** The numerical grid confirms the size of the error on sampled modes. The analytic estimates certify the continuum inequalities.

**Sources.** [Verification](../verification/README.md).

### M25 Rate variation below the flat error scale

**Central question.** Why can very small rate variations leave the flat limit in force?

**Understanding target.** Use $`p=\Gamma n_*`$ and the bound on $`\Gamma`$ to estimate the error of the gain polynomial as a flat approximant. This gives the flat scale whenever the rate tolerance is asymptotically smaller.

**Dependencies and story role.** M12, M15 and M23. This establishes the closely flat side of the crossover.

**Conceptual connection.** Even a permitted denominator must influence the numerator by enough to affect its missing Fourier content.

**Sources.** [Crossover](../science/crossover.md#the-critical-scale).

### M26 Superexponential accuracy with shrinking tolerance

**Central question.** How much degree must be spent on rate flattening when the tolerance itself decays exponentially?

**Understanding target.** Use polynomial approximation on a Bernstein ellipse to connect the required correction degree to the desired rate variation. At decay exponents below $`\kappa`$, the correction leaves a positive fraction of the range for the Padé pair.

**Dependencies and story role.** M14 and M18–M19. This establishes the superexponential side of the crossover.

**Conceptual connection.** The same pole scale controls when the rate can be flattened fast enough while retaining the useful rational degrees.

**Sources.** [Crossover](../science/crossover.md#exponentially-small-variation-above-that-scale).

### M27 The boundary at comparable tolerance

**Central question.** Why does the flat error scale persist when rate variation and flat approximation error have comparable size?

**Understanding target.** Track the Fourier coefficients just beyond degree $`R`$. An improving sequence would force a bounded analytic coefficient limit to take a specified nonzero value at the nearest pole parameter and vanish at the remaining pole parameters. Conversely, suppressing the leading tail contributions from any fixed number of closest pole pairs requires only a fixed multiple of the flat error scale in rate variation.

**Dependencies and story role.** M14–M15 and M25–M26. This resolves the crossover exponent at equality.

**Conceptual connection.** The later pole parameters accumulate inside the disk. Analyticity rules out that limit, so a ripple bounded by a fixed multiple of $`e^{-\kappa R}`$ cannot give error of smaller order. As the ratio of the tolerance to this scale tends to infinity, controlling successively more pole contributions makes the error strictly smaller in order. In the near-critical window, explain how projecting the nearest-pole indicator with a weighted polynomial makes its first moments vanish; connect the coefficient budget, the two interpolation errors, and the positive moment converse to the sharp normalized log error $`-(2/\kappa+o(1))\log M_R\log\log M_R`$.

**Sources.** [Critical-scale lower bound](../science/crossover.md#the-critical-scale), [Improvement above the critical scale](../science/crossover.md#improvement-for-a-diverging-prefactor), [Sharp quantitative prefactor](../science/critical_prefactor.md).

### M28 Exact stationarity and finite rings

**Central question.** When can the approximate occupation be equal to the Gibbs occupation?

**Understanding target.** Connect exact stationarity with the exponential identity $`q(x)=e^x p(x)`$ over the relevant energies. In a continuum the identity is impossible for finite-degree, nonzero polynomial rates. On sufficiently large rings a zero-count argument constrains the sampled identity.

**Dependencies and story role.** M02, M06 and M21–M22. This links the approximation question to the exact target.

**Conceptual connection.** The continuum minimax theorem implies a uniform error guarantee on any sampled ring. With sampled rates, Fourier orthogonality also links the uniform and discrete approximation problems when the supported degrees are small enough.

**Sources.** [Implications](../science/implications.md#exact-stationarity-and-thermal-rate-ratios), [Sampled relaxation band](../science/finite_ring_optimum.md#extend-the-sampled-rate-band), [Rivas–Huelga §6.2.8](https://arxiv.org/pdf/1104.5242v2#page=73).

### M29 The scope of the preparation claim

**Central question.** How can small errors in individual occupations accumulate into a distinguishable thermal state?

**Understanding target.** Express finite-ring trace distance as the variation distance between Bernoulli products. Relate it to the Euclidean norm of the occupation errors and recover the target mode error scale $`\varepsilon/\sqrt N`$ when all $`N`$ modes have errors of the same order.

**Dependencies and story role.** M05, M08–M09, M20 and M28. This interprets the theorem with its resources and limitations.

**Conceptual connection.** The diagonal stationary and target states share a momentum occupation basis. A receiver distinguishing the whole states can use the joint occupation record. The tensorization bound quantifies the resulting accumulation across momenta with different probabilities.

**Sources.** [Product-state error](../science/finite_ring_optimum.md#whole-state-error-is-set-by-the-root-sum-of-squared-mode-errors), [Related work](../references/RELATED_WORK.md).

### M30 The complete range and rate comparison

**Central question.** What changes when the same peak-rate budget permits different relaxation spectra?

**Understanding target.** Reconstruct the chain from jump diameter to positive gain/loss polynomials, occupation ratio and rate cap. State the uniform covariance laws, the crossover scale $`e^{-\kappa R}`$, and the quantitative near-critical window with its assumptions on the growing prefactor. For a finite ring, use the sampled quadratic bounds to derive both jump-diameter laws at fixed whole-state trace error.

**Dependencies and story role.** M12–M29. This integrates the method, converses, witness and crossover.

**Conceptual connection.** The rate band controls the approximation class. Discrete orthogonality prevents a ring-dependent generator from avoiding the resulting support cost by tuning coefficients between momenta.

**Sources.** [Scientific overview](../science/README.md), [Minimax bounds](../science/minimax.md), [Crossover](../science/crossover.md), [Quantitative prefactor](../science/critical_prefactor.md), [Optimal diameter on a ring](../science/finite_ring_optimum.md).
