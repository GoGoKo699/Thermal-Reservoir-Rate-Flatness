# How small can the rate variation be?

Fix $`B=2\beta|J|\gt 0`$, set $`x=B\cos k`$, and write $`f(k)=(1+e^x)^{-1}`$. The steady occupation of a range-$`R`$ reservoir is $`n=p/\Gamma`$, where $`p`$ is the gain rate, $`q`$ is the loss rate, and $`\Gamma=p+q`$. The rates are nonnegative trigonometric polynomials of degree at most $`R`$. The admissible band is $`1-\eta\leq\Gamma\leq1`$, and $`E_R(\eta)`$ is the infimum of $`\left\|n-f\right\|_\infty`$ on the continuous Brillouin zone. Let $`\kappa=\mathrm{arsinh}(\pi/B)`$.

The crossover is at the exponential scale $`e^{-\kappa R}`$. If $`\eta_R\leq M e^{-\kappa R}`$ for a fixed $`M`$, then $`E_R(\eta_R)=\Theta_{B,M}(e^{-\kappa R})`$. More generally,

```math
E_R(\eta_R)=o(e^{-\kappa R})\quad\Longleftrightarrow\quad \frac{\eta_R}{e^{-\kappa R}}\longrightarrow\infty.
```

If $`\eta_R=e^{-\alpha R}`$ with $`0\lt \alpha\lt \kappa`$, then for every $`\kappa'\in(\alpha,\kappa)`$,

```math
\log E_R(\eta_R)\leq-2\left(1-\frac{\alpha}{\kappa'}\right)R\log R+O_{B,\alpha,\kappa'}(R).
```

The critical-scale result includes every fixed prefactor at $`\alpha=\kappa`$. The last bound proves superexponential accuracy below that exponent. The optimal leading coefficient for $`0\lt \alpha\lt \kappa`$ remains open here.

The [near-critical prefactor theorem](critical_prefactor.md) strengthens the qualitative equivalence: if $`M_R=\eta_R e^{\kappa R}\to\infty`$ and $`\log M_R\log\log M_R=o(R)`$, the normalized log error is $`-(2/\kappa+o(1))\log M_R\log\log M_R`$. The proof uses a different weighted pole-moment projection and a matching quantitative converse. It does not settle the fixed-exponent subcritical bound above.

The equivalence applies along subsequences as well. An unbounded ratio has a subsequence tending to infinity, which yields an improvement on that subsequence. A full-sequence improvement requires the ratio itself to tend to infinity.

## The critical scale

The flat-rate construction gives the upper bound. To prove the lower bound, first average each rate with its reflection $`k\mapsto-k`$. Then average the pair with its shift $`k\mapsto k+\pi`$ followed by interchanging gain and loss. These operations preserve the admissible band. Each new occupation is a weighted average of two occupations with the same target $`f(k)`$, using $`f(k+\pi)=1-f(k)`$ for the second operation. The error therefore cannot increase. The resulting $`\Gamma`$ has only even Fourier frequencies and degree at most $`r=2\lfloor R/2\rfloor`$.

Use the Fourier convention $`\widehat g_n=(2\pi)^{-1}\int_{-\pi}^\pi g(k)e^{-ink}\,dk`$. For positive odd $`n`$ the thermal coefficients satisfy

```math
\widehat f_n=(-1)^{(n+1)/2}\sum_{m=0}^{\infty} w_m t_m^{n}.
```

The coefficients use the pole distances

```math
\kappa_m=\mathrm{arsinh}\!\left(\frac{(2m+1)\pi}{B}\right),
\qquad
t_m=e^{-\kappa_m},
\qquad
w_m=\frac{2}{B\cosh\kappa_m}.
```

This follows by applying $`f(x)=\tfrac12-\sum_{m\geq0}[1/(x-i(2m+1)\pi)+1/(x+i(2m+1)\pi)]`$ at $`x=B\cos k`$. The two terms of each pair are summed together, giving uniform convergence for real $`k`$. For a pole pair, the Fourier coefficient follows from the geometric expansion of $`1/(z-\cos k)`$, taking the branch of $`\sqrt{z^2-1}`$ for which $`|z-\sqrt{z^2-1}|\lt 1`$. The paired partial fractions follow by differentiating the infinite product for $`\cosh(x/2)`$. In particular $`t_0=e^{-\kappa}`$, and the higher $`t_m`$ decrease strictly to zero. [DLMF §4.36.2](https://dlmf.nist.gov/4.36.E2)

Suppose, along a sequence $`R\to\infty`$, there are admissible rates with error $`\delta=o(t_0^r)`$. Define $`U_R=(1-\Gamma)/t_0^r`$, so $`\left\|U_R\right\|_\infty\leq M`$. Choose a subsequence along which the coefficients

```math
(-1)^{r/2+\ell}\widehat U_{R,r-2\ell}\longrightarrow b_\ell
```

converge for every fixed integer $`\ell\geq0`$, where $`\widehat U_{R,d}`$ denotes the coefficient of $`U_R`$ at frequency $`d`$. The limits satisfy $`|b_\ell|\leq M`$, so $`C(z)=\sum_{\ell\geq0} b_\ell z^\ell`$ is analytic for $`|z|\lt 1`$.

For each fixed odd $`j\geq3`$, the frequency $`r+j`$ exceeds $`R`$. The coefficient of $`p`$ vanishes there, and $`\left\|f\Gamma-p\right\|_\infty\leq\delta`$. Consequently

```math
\frac{\widehat f_{r+j}}{t_0^r}-\widehat{U_R f}_{r+j}\longrightarrow0.
```

Multiply by $`(-1)^{r/2+(j+1)/2}`$. The first term then tends to $`w_0 t_0^j`$. For the second, each frequency $`r-2\ell`$ of $`U_R`$ couples to frequency $`j+2\ell`$ of $`f`$. Inserting the thermal coefficients and passing to the limit gives

```math
\sum_{m=0}^\infty w_m t_m^j C(t_m^2)=w_0 t_0^j
\qquad (j\geq3\text{ odd}).
```

The exchange of limit and sums follows from $`|\widehat U_{R,d}|\leq M`$, $`t_m\leq t_0\lt 1`$, and $`\sum_m w_m t_m^j\lt \infty`$. Divide by $`t_0^j`$ and let odd $`j`$ tend to infinity to obtain $`C(t_0^2)=1`$. Remove that term, divide by $`t_1^j`$, and repeat to obtain $`C(t_m^2)=0`$ for all $`m\geq1`$. The zeros accumulate at the interior point $`0`$, contradicting $`C(t_0^2)=1`$. This rules out $`\delta=o(t_0^r)`$ along any sequence. Since $`r`$ differs from $`R`$ by at most one, it gives the claimed lower bound.

## Improvement for a diverging prefactor

Suppose $`\eta_R/t_0^R\to\infty`$. Fix an integer $`L\geq1`$ and define

```math
C_L(z)=\prod_{m=1}^L\frac{z-t_m^2}{t_0^2-t_m^2}=\sum_{\ell=0}^L b_\ell z^\ell.
```

For $`r\gt 2L`$, choose the rate profile $`\Gamma=1-t_0^r U_R`$, where

```math
U_R(k)=2\sum_{\ell=0}^L|b_\ell|+2\sum_{\ell=0}^L(-1)^{r/2+\ell}b_\ell\cos((r-2\ell)k).
```

The profile is admissible for large $`R`$ because $`0\leq U_R\leq4\sum_{\ell=0}^L|b_\ell|`$, a bound independent of $`R`$ at fixed $`L`$. Take $`p`$ to be the degree-$`R`$ Fourier truncation of $`f\Gamma`$ and set $`q=\Gamma-p`$. We estimate the truncation error first. All even harmonics of $`f\Gamma`$ above degree $`R`$ vanish. At odd $`r+j\gt R`$, the positive frequencies $`r-2\ell`$ of $`U_R`$ combine with those of $`f`$ as in the critical-scale proof. After dividing the residual coefficient by $`t_0^r`$ and multiplying by $`(-1)^{r/2+(j+1)/2}`$, the result is

```math
\sum_{m\geq0}w_m t_m^j\left[\left(\frac{t_m}{t_0}\right)^r-C_L(t_m^2)\right]+O_{B,L}(t_0^{r+j}).
```

The remainder contains the constant and negative frequencies of $`U_R`$, which multiply Fourier coefficients of $`f`$ at frequencies at least $`r+j`$. The term with $`m=0`$ cancels, and $`C_L(t_m^2)=0`$ for $`1\leq m\leq L`$. Bounding the residual Fourier tail by the sum of its absolute coefficients on each side of zero therefore gives

```math
\limsup_{R\to\infty}t_0^{-r}\left\|f\Gamma-p\right\|_\infty
\leq 2\sum_{m\gt L}w_m |C_L(t_m^2)|\frac{t_m}{1-t_m^2}.
```

In particular the unscaled truncation error goes to zero, so both $`p`$ and $`q`$ are positive for large $`R`$ because $`f`$ and $`1-f`$ are bounded away from zero and $`\Gamma\to1`$ uniformly at fixed $`L`$. Dividing by $`\Gamma`$ gives the same upper bound on the scaled occupation error. For $`m\gt L`$,

```math
|C_L(t_m^2)|\leq \prod_{i=1}^L\frac{t_i^2}{t_0^2-t_i^2}.
```

This product goes to zero as $`L\to\infty`$ since its factors tend to zero, and $`\sum_m w_m t_m/(1-t_m^2)\lt \infty`$. The bound holds for every fixed $`L`$ and proves $`E_R(\eta_R)=o(t_0^R)`$. Conversely, if the ratio $`\eta_R/t_0^R`$ does not tend to infinity, a subsequence has bounded ratio and the critical-scale lower bound rules out an improvement of this order.

## Exponentially small variation above that scale

Let $`P_m`$ be the numerator of the diagonal Padé approximant $`P_m(x)/P_m(-x)`$ to $`e^x`$, normalized by $`P_m(0)=1`$. Write $`Q_m(x)=P_m(x)+P_m(-x)`$. The coefficient formula gives $`P_m(x)\to e^{x/2}`$ uniformly on compact complex sets. Hence $`Q_m(Bz)\to 2\cosh(Bz/2)`$ uniformly on every fixed closed Bernstein ellipse in $`z=x/B`$. [Derivation and remainder bound](minimax.md#padé-construction-with-bounded-total-rate)

Choose an ellipse of parameter $`e^{\kappa'}`$ with $`\alpha\lt \kappa'\lt \kappa`$. Its maximum imaginary coordinate is $`\sinh\kappa'\lt \pi/B`$, so the limit has no zeros on or inside the ellipse. Thus $`1/Q_m(Bz)`$ is analytic there for all large $`m`$, and its supremum on the ellipse stays bounded uniformly in $`m`$. Its degree-$`D`$ Chebyshev truncation gives a real polynomial $`s_{m,D}(x)`$ for which

```math
\max_{|x|\leq B}|s_{m,D}(x)Q_m(x)-1|\leq C_{B,\kappa'}e^{-\kappa'D}.
```

Take $`D=\lceil\alpha R/\kappa'+c\rceil`$, with a fixed $`c`$ large enough to make this error at most $`\eta_R/2`$, and let $`m=R-D`$. The gain and loss rates are

```math
p(k)=\frac{s_{m,D}(x)P_m(-x)}{1+\eta_R/2},\qquad
q(k)=\frac{s_{m,D}(x)P_m(x)}{1+\eta_R/2}.
```

Both are positive for sufficiently large $`R`$. The common scaling puts $`\Gamma`$ in $`[1-\eta_R,1]`$, and the common factor cancels in $`p/\Gamma`$. Each rate has trigonometric degree at most $`R`$, so spectral factorization realizes the pair with one gain and one loss jump per site. The Padé residual bounds the occupation error by $`\exp[-2m\log m+O_B(m)]`$. Substituting $`m=R-D`$ gives the stated estimate.

## Coupling precision

Write either implemented rate as $`|a(e^{ik})|^2`$ with $`a(z)=\sum_{j=0}^R a_jz^j`$. The nominal rate is at most one, so $`\left\|a\right\|_\infty\leq1`$. If each complex coefficient has absolute error at most $`u`$, the amplitude changes by at most $`v=(R+1)u`$ and the rate changes by at most $`s=2v+v^2`$, uniformly in $`k`$. Write the perturbed rates as $`\widetilde p,\widetilde q`$ and their sum as $`\widetilde\Gamma`$. When $`2s\lt 1-\eta`$, the change in occupation is bounded by

```math
\left|\frac{\widetilde p}{\widetilde\Gamma}-\frac{p}{\Gamma}\right|
=\frac{|q(\widetilde p-p)-p(\widetilde q-q)|}{\Gamma\widetilde\Gamma}
\leq\frac{s}{1-\eta-2s}.
```

For a fixed margin away from $`\eta=1`$, absolute coefficient precision of order $`\varepsilon/(R+1)`$ suffices for an additional mode error of order $`\varepsilon`$. At fixed $`B`$ and fixed positive slack, $`2R\log_2 R+O(R)`$ bits of coefficient precision are sufficient to retain the superexponential accuracy under this error model. To preserve the strict band in the implemented generator, design the nominal rates with interior margin and keep the rate errors within that margin. For example, one can use half the permitted variation then rescale the profile to center it in $`[1-\eta,1]`$. The arithmetic bound concerns coefficient accuracy and leaves timing, routing, and hardware noise outside the model.
