# Quantitative crossover just above critical rate flatness

Use the scalar finite-support [gain/loss model](model.md) at fixed positive $`B`$, with optimal uniform stationary covariance error $`E_R(\eta_R)`$ and total relaxation rate in $`[1-\eta_R,1]`$. The [crossover theorem](crossover.md) establishes the critical scale $`e^{-\kappa R}`$, where $`\kappa=\operatorname{arsinh}(\pi/B)`$. Here we determine the optimal error immediately above that scale, including the leading coefficient.

Define

```math
M_R=\eta_R e^{\kappa R},\qquad Y_R=\log M_R\,\log\log M_R.
```

All logarithms are natural. For fixed $`B\gt0`$, suppose $`M_R\to\infty`$ and $`Y_R=o(R)`$. Then

```math
\boxed{\displaystyle
\log\frac{E_R(\eta_R)}{e^{-\kappa R}}
   =-\left(\frac{2}{\kappa}+o(1)\right)Y_R.}
```

In particular, when $`\eta_R=R^a e^{-\kappa R}`$ with fixed $`a\gt0`$,

```math
\log E_R(\eta_R)=-\kappa R-\left(\frac{2a}{\kappa}+o(1)\right)\log R\,\log\log R.
```

A polynomial increase in the tolerance above the critical, exponentially small rate variation buys a superpolynomial improvement **relative to the best flat-rate error**, without changing the support diameter or peak relaxation rate. This result does not treat the separate regime $`\eta_R=e^{-\alpha R}`$ with fixed $`0\lt\alpha\lt\kappa`$, where the existing Padé construction gives an upper bound but the optimal leading coefficient remains open.

## Thermal pole moments and the rate budget

Reflect the rates and average them under the shift by $`\pi`$ followed by gain/loss interchange, as in the [critical-scale proof](crossover.md#the-critical-scale). The error cannot increase: the averaged occupation is a rate-weighted average of two occupations compared to the same target. The resulting $`\Gamma`$ is even, real and has only even Fourier modes, with degree at most $`r=2\lfloor R/2\rfloor`$. Replacing $`R`$ by $`r`$ in the normalization changes the logarithms by bounded constants. Write $`M=\eta_R/t_0^r`$ and $`Y=\log M\log\log M`$, where

```math
\kappa_m=\operatorname{arsinh}\left(\frac{(2m+1)\pi}{B}\right),
\quad
t_m=e^{-\kappa_m},\quad x_m=t_m^2,
\quad
w_m=\frac{2}{B\cosh\kappa_m}.
```

Thus $`x_0=e^{-2\kappa}`$, the positive nodes decrease strictly to zero, and $`x_m\asymp_B(m+1)^{-2}`$, $`w_m\asymp_B(m+1)^{-1}`$. In particular their sum $`\sum_m x_m`$ is finite. The thermal Fourier formula in the earlier proof is $`\widehat f_n=(-1)^{(n+1)/2}\sum_m w_m t_m^n`$ for positive odd $`n`$.

An admissible rate defines $`U=(1-\Gamma)/t_0^r`$ with $`0\le U\le M`$. Associate the real polynomial

```math
C(z)=\sum_{\ell=0}^r
(-1)^{r/2+\ell}\widehat U_{r-2\ell}z^\ell.
```

All its coefficients have modulus at most $`M`$. For every odd $`j\ge3`$, the frequency $`r+j`$ exceeds $`R`$, so the gain polynomial has no coefficient there. Substitution of the pole expansion into the Fourier convolution gives the signed, normalized residual coefficient

```math
\frac{(-1)^{(r+j+1)/2}}{t_0^r}\widehat{(f\Gamma-p)}_{r+j}
 =\sum_{m\ge0}w_m t_m^j\bigl[D_m-C(x_m)\bigr],
\qquad D_m=(t_m/t_0)^r.
```

Every such coefficient has modulus at most $`\delta=\|p/\Gamma-f\|_\infty/t_0^r`$. Here $`D_0=1`$, and $`D_m\le e^{-c_Br}`$ for all $`m\ge1`$ with fixed $`c_B\gt0`$.

## Converse: a positive moment test and analytic interpolation

Suppose for some fixed $`\epsilon\gt0`$ there is a sequence of admissible pairs with $`\delta\le e^{-(2/\kappa+\epsilon)Y}`$. Let $`C_K`$ be the polynomial formed by keeping the first $`K+1`$ coefficients of $`C`$, with $`K=\lceil A Y\rceil`$. A sufficiently large fixed $`A`$ depending on $`B,\epsilon`$ makes $`M^2x_0^K`$ negligible compared with $`e^{-(2/\kappa+\epsilon)Y}`$; the regime $`Y=o(r)`$ ensures $`K\lt r`$ eventually. At all nodes,

```math
|C(x_m)-C_K(x_m)|\le \frac{Mx_0^{K+1}}{1-x_0}.
```

Take $`a_m=w_m t_m^3`$. The residual coefficients with $`j=2k+3`$ bound the moments of $`D_m-C(x_m)`$ against $`a_m x_m^k`$ by $`\delta`$ for all $`k\ge0`$. Test these moments with the polynomial $`(x_0-z)C_K(z)`$. Its coefficient sum in absolute value is bounded by $`(1+x_0)(K+1)M`$. Its contribution from the target at node zero is exactly zero. Replacing $`C`$ by its truncation, and bounding the contribution from $`D_m`$ on the tail, gives

```math
\begin{aligned}
Q&:=\sum_{m\ge1}a_m(x_0-x_m)C_K(x_m)^2\\
 &\le(1+x_0)(K+1)M\delta+
 O_B(Me^{-c_B r}+M^2x_0^K)\\
 &\le e^{-(2/\kappa+\epsilon+o(1))Y}.
\end{aligned}
```

Indeed $`\log M=o(Y)`$, and the truncation avoids introducing a factor growing with $`R`$ when the prefactor diverges very slowly. The degree-zero moment now gives $`C_K(x_0)=1+o(1)`$. To see this, use Cauchy–Schwarz:

```math
\sum_{m\ge1}a_m |C_K(x_m)|
\le \sqrt{Q}\left(\sum_{m\ge1}\frac{a_m}{x_0-x_m}\right)^{1/2},
```

with the second factor finite; the truncation error and $`D_m`$ tail also vanish.

To contradict this, interpolate $`C_K`$ on the first $`L`$ tail nodes, where

```math
L=\left\lceil \frac{\log M+2\log\log M}{2\kappa}\right\rceil.
```

For $`1\le m\le L`$, the weight $`a_m(x_0-x_m)`$ is at least $`c'_B/(L+1)^4`$. Thus every one of these values has modulus at most $`\exp[-(1/\kappa+\epsilon/2+o(1))Y]`$. At $`x_0`$ the sum of absolute Lagrange coefficients is at most $`\exp[2L\log L+O_B(L)]`$. In fact, differentiating the smooth formula for $`x_m`$ gives for distinct $`i,j\le L`$

```math
|x_i-x_j|\ge\frac{c''_B|i-j|}{(L+1)^3}.
```

The product of differences in the denominator of the coefficient indexed by $`i`$ is at least $`[c''_B/(L+1)^3]^{L-1}(i-1)!(L-i)!`$. Stirling's bound yields the asserted sum. Since $`2L\log L=(1/\kappa+o(1))Y`$, all interpolated contributions at $`x_0`$ tend to zero.

For the remainder, use the Cauchy interpolation formula on the circle of radius $`\rho=1-1/(L+2)`$:

```math
\frac{\prod_{i=1}^L(x_0-x_i)}{2\pi i}
\oint_{|z|=\rho}
\frac{C_K(z)}{(z-x_0)\prod_{i=1}^L(z-x_i)}\,dz.
```

Here $`|C_K(z)|\le M(L+2)`$, $`|z-x_0|`$ is uniformly bounded below for large $`L`$, and $`\prod_i|z-x_i|\ge\rho^L\prod_i(1-x_i/\rho)`$ is bounded away from zero since the nodes are summable. The numerator is at most $`x_0^L`$. The modulus of the remainder is therefore $`O_B(M(L+2)x_0^L)=o(1)`$. We obtain $`C_K(x_0)=o(1)`$, a contradiction. Taking arbitrary positive $`\epsilon`$ gives the required lower bound on the achievable error.

## Attainment: optimizing the residual pole moments

To match the converse, use a weighted orthogonal projection rather than pointwise cancellation of a fixed number of poles. Let the positive discrete measure have masses $`v_m=w_m t_m`$ at the nodes $`x_m`$. Write $`D(x_0)=1`$ and $`D(x_m)=0`$ for $`m\ge1`$. Let $`C_L`$ be the weighted square-norm projection of $`D`$ onto real polynomials of degree at most $`L`$. For every polynomial $`P`$ of degree at most $`L`$,

```math
\sum_{m\ge0}v_m[D(x_m)-C_L(x_m)]P(x_m)=0.
```

Choose $`L=\lfloor(\log M-c)/(2\kappa)\rfloor`$ with a sufficiently large fixed constant $`c`$ depending on $`B`$. Then $`L\to\infty`$ and $`L\log L=o(r)`$.

### Bound the coefficients without spending additional radius

The projection is not identically zero because its integral equals $`v_0\gt0`$. In the projection identity take $`P(z)=(x_0-z)Q(z)`$ for every polynomial $`Q`$ of degree at most $`L-1`$. This gives

```math
\sum_{m\ge1}v_m(x_0-x_m)C_L(x_m)Q(x_m)=0.
```

Consequently $`C_L`$ is proportional to the degree-$`L`$ orthogonal polynomial for the positive tail measure with these masses. It has degree exactly $`L`$, since otherwise testing with itself would make it zero on infinitely many nodes. Its zeros $`s_1\gt\cdots\gt s_L`$ are simple and positive, lying below $`x_1`$. Moreover $`s_j\le x_j`$: the zeros are the eigenvalues of the multiplication-by-$`z`$ operator compressed to polynomials of degree at most $`L-1`$ (its characteristic polynomial obeys the monic orthogonal-polynomial recurrence). The ambient operator is diagonal with decreasing eigenvalues $`x_1,x_2,\ldots`$, so the min-max principle bounds each compressed eigenvalue.

The projection property gives $`\|C_L\|^2=v_0C_L(x_0)\le v_0`$ and hence $`0\lt C_L(x_0)\le1`$. With $`C_L(z)=\sum_{\ell=0}^L b_\ell z^\ell`$, the alternating coefficients from its positive roots yield

```math
\begin{aligned}
\sum_{\ell=0}^L |b_\ell|
 &=C_L(x_0)\prod_{j=1}^L\frac{1+s_j}{x_0-s_j}\\
 &\le x_0^{-L}\prod_{j\ge1}\frac{1+x_j}{1-x_j/x_0}
 \le C_B x_0^{-L}.
\end{aligned}
```

The infinite product converges since the nodes are summable and $`x_1\lt x_0`$. Use the rate profile

```math
\begin{aligned}
U(k)&=2\sum_{\ell=0}^L|b_\ell|
+2\sum_{\ell=0}^L(-1)^{r/2+\ell}b_\ell
\cos((r-2\ell)k),\\
\Gamma(k)&=1-t_0^rU(k).
\end{aligned}
```

Since $`r\gt2L`$ eventually, the harmonics are distinct and positive. The bound $`0\le U\le4\sum |b_\ell|\le4C_Bx_0^{-L}`$ places the total rate in the desired band when $`c`$ is chosen sufficiently large.

### Why the projection doubles the approximation exponent

Consider the degree-$`L`$ pointwise interpolant

```math
H_L(z)=\prod_{i=1}^L\frac{z-x_i}{x_0-x_i}.
```

It equals $`D`$ at nodes zero through $`L`$. At all remaining nodes its modulus is bounded by $`\prod_{i=1}^L x_i/(x_0-x_i)\le\exp[-2L\log L+O_B(L)]`$. The projection cannot have a larger square-norm error than this interpolant. In the weighted norm for masses $`v_m`$,

```math
\|D-C_L\|_2\le\|D-H_L\|_2
\le\exp[-2L\log L+O_B(L)].
```

For $`k\gt L`$, let $`I_k`$ interpolate the monomial $`z^k`$ at nodes $`x_0,\ldots,x_L`$. The polynomial interpolation remainder on the real interval from zero to $`x_0`$ gives at every remaining node

```math
|x_m^k-I_k(x_m)|
\le\binom{k}{L+1}x_0^{k-L-1}\prod_{i=0}^L x_i.
```

The product of nodes has the same $`\exp[-2L\log L+O_B(L)]`$ bound. All errors are zero on the first $`L+1`$ nodes. Orthogonality eliminates $`I_k`$ from the residual moment, so Cauchy–Schwarz multiplies the two square-norm bounds. Summing the resulting geometric-binomial series gives

```math
\begin{aligned}
\sum_{k\ge0}\left|\sum_{m\ge0}
v_m x_m^k[D(x_m)-C_L(x_m)]\right|
&\le
\sum_{k\gt L}\binom{k}{L+1}x_0^{k-L-1}
e^{-4L\log L+O_B(L)}\\
&\le e^{-4L\log L+O_B(L)}.
\end{aligned}
```

The terms for $`k\le L`$ vanish exactly; the other binomial factors sum to $`(1-x_0)^{-L-2}`$, costing only the indicated $`O_B(L)`$ in the exponent.

### Positive gain/loss realization

Take the degree-$`R`$ Fourier truncation of $`f\Gamma`$ as $`p`$, and put $`q=\Gamma-p`$. In the Fourier residual above $`R`$, every even frequency is zero. At positive odd frequency $`r+2k+1`$ exceeding $`R`$, the signed coefficient after division by $`t_0^r`$ consists of the moment just bounded plus two remainders. Replacing $`D(x_m)`$ by $`D_m`$ adds total error $`O_B(e^{-c_Br})`$ across all these harmonics. The constant and negative frequencies of $`U`$ add total error $`O_B(t_0^r\sum|b_\ell|)`$, by the thermal coefficient geometric bound (their thermal frequencies are at least $`r+2k+1`$). These are negligible because $`Y=o(r)`$. Including the negative Fourier tail therefore gives

```math
\frac{\|f\Gamma-p\|_\infty}{t_0^r}
\le \exp[-4L\log L+O_B(L)].
```

The total rate tends uniformly to one, since $`\log M=o(r)`$. At fixed temperature both $`f`$ and $`1-f`$ are bounded away from zero; consequently $`p,q`$ are positive eventually. Their degrees do not exceed $`R`$ and their sum is exactly the specified profile. Scalar Fejér–Riesz factorization realizes them by one gain and one loss jump template supported on at most $`R+1`$ consecutive fermionic sites. Dividing the residual by $`\Gamma`$ does not change the leading error exponent. Since $`4L\log L=(2/\kappa+o(1))Y`$, this matches the converse.

The [verification guide](../verification/README.md#near-critical-pole-projection) explains finite high-precision checks of the projection and rate construction. Numerical checks corroborate the construction but the asymptotic result follows from the proof, not the tested examples. The theorem concerns the continuum covariance error, ideal effective generator coefficients and fixed $`B`$; neither finite-ring optimality under this new varying band nor a microscopic hardware precision guarantee is inferred.
