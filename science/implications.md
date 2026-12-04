# Operational consequences and scope

## What changes with the rate constraint

For fixed $`B=2\beta|J|\gt 0`$, set $`\kappa=\mathrm{arsinh}(\pi/B)`$ and let $`L=\log(1/\varepsilon)`$. Inverting the [minimax bounds](minimax.md) gives the least jump diameter for uniform stationary covariance error at most $`\varepsilon`$:
```math
R_{\min}(\varepsilon,0)=\frac{L}{\kappa}+O_B(1),\qquad
R_{\min}(\varepsilon,\eta)=(1+o(1))\frac{L}{2\log L}
\quad(0\lt \eta\lt 1\text{ fixed}).
```
The gain/loss construction in both cases uses the same number of jump families, and the total peak rate is at most one. The covariance convergence rate in either case is at least $`1-\eta`$. For example, bounded $`\eta`$ and stationary error at most $`\varepsilon/2`$ guarantee covariance error at most $`\varepsilon`$ by time $`\log(2/\varepsilon)/(1-\eta)`$ from any physical input.

For a finite ring, the target and stationary density matrices are products in the same occupation basis. Write $`m_B=1/(1+e^B)`$. If the stationary mode error is at most $`\varepsilon`$, then
```math
\tfrac12\left\|\rho_*-\rho_\beta\right\|_1
\le \sqrt{\frac{N}{2m_B(1-m_B)}}\,\varepsilon.
```
Indeed the relative entropy from a Bernoulli law of parameter $`r`$ to one of parameter $`f`$ is bounded above by its chi-squared divergence $`(r-f)^2/[f(1-f)]`$. Sum over independent momenta and apply Pinsker's inequality. The [finite-ring theorem](finite_ring_optimum.md) gives a converse in terms of the root sum of squared occupation errors and determines the optimal jump diameter for whole-state trace distance.

The many-body state approaches its finite-ring stationary state from any initial state with the sufficient bound

```math
\tfrac12\left\|\rho_t-\rho_*\right\|_1\le 2N e^{-(1-\eta)t/2}.
```

To see this, decompose the generator into its commuting momentum-mode terms, as in the [matrix-unit sectors](model.md#covariance-evolution-and-stationary-state). For any one mode, write its annihilator as $`\sigma_-\otimes S`$ with a diagonal parity string $`S`$ on the other modes. Conjugating by $`|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes S`$ removes the string and leaves the occupation and its coherent phase term invariant. The resulting one-mode channel relaxes population differences by $`e^{-\Gamma(k)t}`$ and damps coherences by $`e^{-\Gamma(k)t/2}`$ up to a phase. For an arbitrary input matrix with an external reference, take its four mode blocks. Each block's trace norm is at most that of the whole matrix. The difference between the channel and its one-mode limiting map has two diagonal blocks, each bounded by $`e^{-\Gamma(k)t}`$ times the input trace norm, and two off-diagonal blocks bounded by $`e^{-\Gamma(k)t/2}`$ times that norm. Its diamond norm is thus at most $`4e^{-\Gamma(k)t/2}`$. The full channel and its limit are the products of the individual channels and their limits. Telescoping over the $`N`$ modes gives the claimed trace-distance bound.

For a target whole-state error $`\varepsilon`$ on a finite ring, it suffices to choose stationary mode error at most $`\varepsilon\sqrt{m_B(1-m_B)/(2N)}`$ and evolve for $`2\log(4N/\varepsilon)/(1-\eta)`$. This counts evolution under the effective reservoir generator.

## Exact stationarity and thermal rate ratios

A nonzero rate at every momentum is incompatible with exact stationarity of the dispersive Gibbs target at any fixed diameter in the continuum. To see the finite-ring statement as well, suppose exactness holds on all sampled momenta. Average $`p`$ and $`q`$ under $`k\mapsto-k`$. The target and the sampled momentum set are even, so the new rates still satisfy the exact identity, with positive sampled total rate. The resulting even trigonometric polynomials are real degree-$`R`$ polynomials $`P_0(x),Q_0(x)`$ in $`x=B\cos k`$, and exactness would give
```math
e^x P_0(x)-Q_0(x)=0
```
at every distinct sampled $`x`$. The $`(R+1)`$-st derivative is $`e^x(1+\partial_x)^{R+1} P_0(x)`$. This is a nonzero exponential times a degree-at-most-$`R`$ polynomial. The polynomial is nonzero because $`P_0`$ is positive at the samples and $`1+\partial_x`$ is invertible on degree-at-most-$`R`$ polynomials. Repeated Rolle's theorem permits at most $`2R+1`$ distinct zeros of the original function. Thus a ring with $`N\ge 4R+2`$ already excludes exact stationarity, since $`\lfloor N/2\rfloor+1\gt 2R+1`$. The continuum follows as well. This obstruction concerns the stated gain/loss model and its exact target, with the finite-ring rate cap needed only on the sample.

When $`\varepsilon\lt m_B/2`$, both rates are strictly positive. The ratio quantifies the error in the thermal weights.
```math
\left|\log\frac{q(k)}{p(k)}-B\cos k\right|
\le \frac{4\varepsilon}{m_B}.
```
To prove this, apply the mean value theorem to $`g(y)=\log((1-y)/y)`$ on $`[m_B/2,1-m_B/2]`$, where $`|g'(y)|\le 4/m_B`$. The stationary product state is itself a Gibbs state at inverse temperature $`\beta`$ with one-particle energies $`\beta^{-1}\log(q/p)`$. The constructed momentum transition rates obey the pairwise population balance for that nearby state. Its effective Hamiltonian can have tails in real space. Exact detailed balance with respect to the original Gibbs state would imply exact stationarity, which is excluded above.

## Cooling at fixed accuracy

The high-precision range reduction is at fixed positive temperature. For a separate cold limit, fix $`0\le\eta\lt 1`$ and $`0\lt \varepsilon\le \tfrac14\tanh(1/2)`$ while $`B\to\infty`$. The least diameter is $`\Theta_{\eta,\varepsilon}(B)`$. For the lower bound, put $`r=p/\Gamma`$. The trigonometric Bernstein inequality and the rate cap give
```math
\left\|r'\right\|_\infty\le \frac{2R}{1-\eta}.
```
The sup norms of $`p`$ and $`\Gamma`$ are at most one, and $`0\le r\le1`$. The target changes by $`\tanh(1/2)`$ between momenta with $`B\cos k=1`$ and $`B\cos k=-1`$. For $`B\ge2`$ those points are separated by at most $`4/B`$. An approximant at the specified accuracy must therefore have derivative of order $`B`$ somewhere. For the upper bound, convolve $`f_B`$ with the normalized nonnegative trigonometric kernel proportional to $`(\sin(mt/2)/\sin(t/2))^4`$. Its degree is $`2(m-1)`$, and its first absolute moment is $`O(1/m)`$. For this bound, the unnormalized integral is $`\Omega(m^3)`$ from $`|t|\le 1/m`$, and the moment numerator is $`O(m^2)`$ by the fourth-power bound $`O(\min(m,1/|t|)^4)`$ on $`[-\pi,\pi]`$. Since $`\left\|f_B'\right\|_\infty\le B/4`$, the convolution has uniform error $`O(B/m)`$ and lies in $`[0,1]`$. Use it as $`p`$ with $`q=1-p`$ for a flat-rate construction.

## Translation averaging on a ring

There is also a covariance comparison if the generator has inhomogeneous gain/loss jumps. On a single-band ring with $`N\gt 2R`$, let $`P,Q`$ be the positive rate matrices for jumps supported in intervals of diameter at most $`R`$. Impose the operator cap $`(1-\eta)I\le D=P+Q\le I`$ and suppose its stationary covariance satisfies $`\left\|C-F\right\|\le \varepsilon`$, where $`F`$ is the Gibbs covariance of the translation-invariant hopping target. Let $`\mathcal T`$ denote translation averaging, use bars for averaged matrices, and write $`E=C-F`$. Averaging the stationary covariance equation gives
```math
\overline{P}-\overline{D}F=\mathcal T\left(i[h,E]+\tfrac12\{D,E\}\right).
```
The averaged matrices are circulant, so $`\overline{D}`$ commutes with $`F`$ and the averaged coherent commutator with $`F`$ vanishes. Positivity, the support constraint and the operator cap are preserved by translation averaging. The resulting translation-invariant generator has stationary covariance $`\overline{D}^{-1}\overline{P}`$, with error at most
```math
\frac{1+2\left\|h\right\|}{1-\eta}\,\varepsilon.
```
The commutator term drops out if $`h`$ is translation invariant, since $`[h,\overline E]=0`$ in the one-band model. In the exactly flat case with translation-invariant $`h`$, the averaging does not increase the error. This comparison applies to the sampled ring and to a fixed-$`R`$ limit over growing rings with uniform constants. In that limit one may extract a convergent subsequence of the bounded degree-$`R`$ averaged rate coefficients, since the sample frequencies become dense and the coefficients are bounded by the sampled rate cap. The comparison is for linear gain/loss with no pairing and charges the one-particle Hamiltonian norm when it is inhomogeneous.
