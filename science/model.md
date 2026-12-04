# Reservoir model and physical rates

The target is the grand-canonical Gibbs state of a one-dimensional hopping chain at zero chemical potential. This gives half filling in the continuous momentum symbol and on even rings. Let $`N`$ be the number of fermionic sites on a periodic ring, and write
```math
c_k=N^{-1/2}\sum_{j=0}^{N-1} e^{-ikj}c_j,
\qquad k\in K_N=\left\{2\pi j/N:0\le j\lt N\right\}.
```
Choose the dispersion $`2|J|\cos k`$, with $`J\ne 0`$, and fix an inverse temperature $`\beta\gt 0`$. Put
```math
B=2\beta |J|,\qquad x=B\cos k,\qquad f_B(k)=\frac{1}{1+e^{x}}.
```
The stationary accuracy is measured against this occupation on the whole Brillouin zone. A single finite set of jump coefficients defines a continuous momentum symbol and can be used on any ring by periodization.

## Supported jumps and their symbols

Use a time-independent Lindblad generator with separate linear gain and loss jumps, a single fermionic mode per site, and a number-conserving translation-invariant quadratic Hamiltonian. One may use the target Hamiltonian or omit the coherent term. Each allowed jump family is translated by one site, and a representative supported jump has the form
```math
L^+_{a,j}=\sum_{r=0}^{R}u_{a,r}c_{j+r}^\dagger,\qquad
L^-_{b,j}=\sum_{r=0}^{R}v_{b,r}c_{j+r}.
```
Here $`R`$ is the support diameter before periodization, so a jump of diameter $`R`$ fits in $`R+1`$ consecutive fermionic sites. The model allows any finite number of families and uses fermionic locality. The physical sites carry only the target fermions, the coherent term preserves particle number, and the jump controls are fixed.

Unitary Fourier mixing of the index $`j`$ preserves the Lindblad sum. The resulting independent momentum gain and loss jump rates are
```math
p(k)=\sum_a\left|\sum_{r=0}^{R}u_{a,r}e^{-ikr}\right|^2,\qquad
q(k)=\sum_b\left|\sum_{r=0}^{R}v_{b,r}e^{ikr}\right|^2 .
```
They are nonnegative real trigonometric polynomials of degree at most $`R`$. Conversely, the scalar Fejér–Riesz theorem factors every nonnegative trigonometric polynomial of degree at most $`R`$ as $`|A(e^{ik})|^2`$ with $`A(z)=\sum_{r=0}^R a_r z^r`$. Apply the theorem to each rate. One gain family and one loss family realize the pair, using conjugated factor coefficients for the gain convention above. This realizes the polynomials as an actual completely positive Markovian evolution, including rates that vanish at isolated momenta.

Write $`\Gamma=p+q`$ for the occupation relaxation rate. Normalize the peak rate cap to one, and impose
```math
1-\eta\le \Gamma(k)\le 1\quad\text{for every } k,
\qquad 0\le\eta\lt 1.
```
Restoring a physical cap multiplies all rates by that cap and divides the relaxation time by it. Parseval identifies the sum of squared coefficient norms for all jump families at one center with the mean of $`\Gamma`$, so it is at most one. For rings with $`N\gt R`$, the operator norm of each linear jump is the Euclidean norm of its coefficient vector, by the canonical anticommutation relations. Each site can belong to up to $`R+1`$ translates of a given family. The normalized cap and coefficient budget are properties of the effective generator. Implementing it with digital gates or a microscopic bath introduces additional resources.

## Covariance evolution and stationary state

For one momentum, the occupation $`n(k,t)=\mathrm{Tr}(\rho_t c_k^\dagger c_k)`$ obeys
```math
\dot n(k,t)=p(k)-\Gamma(k)n(k,t),
\qquad n_*(k)=\frac{p(k)}{\Gamma(k)}.
```
More generally, take $`C_{ij}=\mathrm{Tr}(\rho c_j^\dagger c_i)`$ in a one-particle basis, $`h`$ the one-particle Hamiltonian, and $`P,Q`$ the positive rate matrices. A jump $`\sum_i u_i c_i^\dagger`$ contributes $`uu^\dagger`$ to $`P`$. A jump $`\sum_i\overline{v_i}c_i`$ contributes $`vv^\dagger`$ to $`Q`$. The covariance equation is
```math
\dot C=-i[h,C]-\tfrac12\{P+Q,C\}+P.
```
This follows from the adjoint dissipator identity $`\mathcal D[L]^\dagger(A)=\tfrac12(L^\dagger[A,L]+[L^\dagger,A]L)`$ applied to $`A=c_j^\dagger c_i`$, using $`[A,c_\ell]=-\delta_{j\ell}c_i`$ and $`[A,c_\ell^\dagger]=\delta_{i\ell}c_j^\dagger`$. In the translation-invariant model, $`h,P,Q`$ are diagonal in momentum. The covariance converges in operator norm from every input according to
```math
\left\|C(t)-C_*\right\|\le e^{-(1-\eta)t}\left\|C(0)-C_*\right\|.
```

On a finite ring, the complete stationary density matrix is diagonal in the momentum occupation basis with independent Bernoulli occupations of probabilities $`n_*(k)`$. On the diagonal, each momentum implements the independent two-state update with rates $`p(k),q(k)`$. Off-diagonal matrix units also decay. For an ordered Fock basis and an operator $`|u\rangle\langle v|`$, the componentwise difference $`u-v`$ is invariant under the generator. Whenever $`u_k\ne v_k`$, the anticommutator terms contribute decay $`\Gamma(k)/2`$ and the two jump terms vanish for that mode. Whenever $`u_k=v_k`$, the jump terms form the same two-state update up to a sign on the off-diagonal rates from the fermion ordering. That sign is $`\sigma_k=(-1)^{\sum_{j\lt k}(u_j+v_j)}`$, determined by the fixed earlier mismatches. Conjugating the two-state update by $`\mathrm{diag}(1,\sigma_k)`$ removes it. The coherent term adds only a constant imaginary shift in each difference sector. Thus the nonzero eigenvalues have real parts bounded above by $`-\min_k\Gamma(k)/2`$. On the parity-even operator sector the bound improves to $`-\min_k\Gamma(k)`$, since a nonempty mismatch set then has at least two elements. There is a unique stationary density matrix, and convergence holds from every physical input. Uniform-in-dimension many-body trace mixing would require an additional estimate.

The optimization studied here is
```math
E_R(\eta)=\inf_{p,q}\left\|\frac{p}{p+q}-f_B\right\|_\infty,
```
where the infimum uses the nonnegative degree-$`R`$ rate polynomials and the common rate cap above. The norm is uniform on $`k`$, or equivalently the operator norm of the translation-invariant one-particle covariance error. In particular, the objective requires a single pair of rates to approximate the target at all momenta.

See the [minimax proof](minimax.md), [shrinking-tolerance analysis](crossover.md), and [operational consequences](implications.md).
