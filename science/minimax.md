# Optimal covariance error at fixed range

Let $`B=2\beta |J|\gt 0`$, $`x(k)=B\cos k`$, and $`f(x)=(1+e^x)^{-1}`$. We work at fixed $`B`$ and range $`R`$, where each translated jump is supported on an interval of diameter at most $`R`$. Write $`p(k)`$ and $`q(k)`$ for the gain and loss rates, respectively. The occupation at stationarity is $`p/(p+q)`$. Define

```math
E_R(\eta)=\inf_{p,q}\left\|\frac{p}{p+q}-f(x(\cdot))\right\|_\infty,
\qquad
1-\eta\le \Gamma(k)=p(k)+q(k)\le1,
```

where $`0\le\eta\lt 1`$. The range constraint is equivalent to $`p,q`$ being nonnegative trigonometric polynomials of degree at most $`R`$. One direction follows by taking squared moduli of the jump symbols. For the other direction, Fejér–Riesz factorization realizes each rate with a single translated template, as shown in the [reservoir model](model.md).

Set $`\kappa=\mathrm{arsinh}(\pi/B)`$. The two asymptotic laws are

```math
\begin{aligned}
E_R(0)&=\Theta_B(e^{-\kappa R}),\\
\log E_R(\eta)&=-2R\log R+O_{B,\eta}(R),\qquad 0\lt \eta\lt 1\text{ fixed}.
\end{aligned}
```

The norm is the one-particle covariance operator norm in the translation-invariant model. The constants may depend on temperature and bandwidth and, for the second law, on the fixed rate tolerance.

## Exactly flat total rate

When $`\eta=0`$, the admissible approximants are trigonometric polynomials $`p`$ of degree at most $`R`$ with $`0\le p\le1`$, since $`q=1-p`$. To estimate their best error, set $`\rho=e^\kappa`$ and use the meromorphic function

```math
F(z)=f\!\left(\frac{B}{2}(z+z^{-1})\right).
```

Its boundary values on $`|z|=1`$ are the target occupation. The poles of $`f`$ occur at $`x=(2m+1)i\pi`$ for $`m\in\mathbb Z`$, with residue $`-1`$. The closest poles of $`F`$ outside the unit circle are $`z=\pm i\rho`$. Their common residue is $`-D`$, where

```math
D=\frac{2}{B(1+\rho^{-2})}.
```

Choose a fixed $`r`$ with $`\rho\lt r\lt \exp(\mathrm{arsinh}(3\pi/B))`$. For $`n\ge1`$, let $`c_n`$ be the Fourier coefficient with convention

```math
c_n=\frac{1}{2\pi}\int_{-\pi}^{\pi}F(e^{ik})e^{-ink}\,dk.
```

Moving its contour from $`|z|=1`$ to $`|z|=r`$ gives

```math
c_n=D\bigl[(i\rho)^{-n-1}+(-i\rho)^{-n-1}\bigr]+O_{B,r}(r^{-n}).
```

For odd $`n`$ the two terms add, so $`|c_n|\sim 2D\rho^{-n-1}`$. For positive even $`n`$, $`c_n=0`$ by $`F(-z)=1-F(z)`$.

The first odd $`n\gt R`$ satisfies $`n\le R+2`$. A degree-$`R`$ approximant has zero $`n`$-th coefficient. Since the modulus of a Fourier coefficient is bounded above by the uniform norm, the error is at least $`|c_n|\ge c_B\rho^{-R}`$ for all large $`R`$. Conversely, $`c_{-n}=c_n`$, and the degree-$`R`$ Fourier truncation has uniform error at most $`2\sum_{n\gt R}|c_n|\le C_B\rho^{-R}`$. The target is bounded away from both 0 and 1 on the compact band. Hence the truncation eventually takes values in $`[0,1]`$ and is an admissible gain rate with complementary loss rate.

## A finite-difference lower bound with rate tolerance

Fix $`0\lt \eta\lt 1`$. Write $`\varepsilon`$ for the uniform occupation error of an admissible pair. The pointwise inequalities

```math
-\varepsilon\Gamma(k)\le p(k)-f(x(k))\Gamma(k)\le\varepsilon\Gamma(k)
```

are linear in the two rates. Since $`x(k)`$ is even, averaging the rates at $`k`$ and $`-k`$ preserves these inequalities and the rate bounds. An even real trigonometric polynomial of degree at most $`R`$ is a real polynomial of degree at most $`R`$ in $`x=B\cos k`$. We therefore use $`p,q`$ as polynomials on $`[-B,B]`$ for the rest of this bound.

Let $`m_B=(1+e^B)^{-1}`$. If $`\varepsilon\lt m_B/2`$, the error and rate bounds imply $`p(x)\ge (1-\eta)m_B/2`$ throughout the band. The case $`\varepsilon\ge m_B/2`$ already satisfies the claimed asymptotic lower bound. Define

```math
u(x)=e^x p(x)-q(x)=(1+e^x)\bigl[p(x)-f(x)\Gamma(x)\bigr],
\qquad
\left\|u\right\|_\infty\le (1+e^B)\varepsilon.
```

Take $`h=2B/(2R+1)`$ and define the shift $`T_h v(x)=v(x+h)`$ and the forward difference $`\Delta_h=T_h-I`$. Since $`\Delta_h^{R+1}q=0`$, applying $`\Delta_h^{R+1}`$ to $`u`$ gives

```math
\Delta_h^{R+1}u(x)=e^x v(x),\qquad
v=(e^h T_h-I)^{R+1}p.
```

At the grid points $`x_j=-B+jh`$ with $`0\le j\le R`$, the differences only use points up to $`x_{2R+1}=B`$. Thus

```math
|v(x_j)|\le e^B 2^{R+1}(1+e^B)\varepsilon.
```

Let $`a=e^h-1`$. On polynomials of degree at most $`R`$, $`\Delta_h^{R+1}=0`$ and $`e^h T_h-I=aI+e^h\Delta_h`$. The inverse of its $`(R+1)`$-st power is a finite binomial expansion.

```math
p=a^{-(R+1)}\sum_{j=0}^R(-1)^j
  \binom{R+j}{j}\left(\frac{e^h}{a}\right)^j\Delta_h^j v.
```

Every term at $`x_0=-B`$ is controlled by the same grid bound, with $`|\Delta_h^j v(x_0)|\le 2^j\max_{0\le \ell\le R}|v(x_\ell)|`$. For large $`R`$ we have $`0\lt h\le1`$, $`a\ge h`$, $`e^h\le e`$, and $`\binom{R+j}{j}\le4^R`$. Consequently,

```math
|p(-B)|\le C_B\,\varepsilon\,\exp(O(R))h^{-(2R+1)}.
```

The positive lower bound on $`p(-B)`$ and $`h=2B/(2R+1)`$ now give

```math
E_R(\eta)\ge \exp[-2R\log R-O_{B,\eta}(R)].
```

## Padé construction with bounded total rate

For every integer $`n\ge0`$, use the polynomial

```math
P_n(x)=\sum_{j=0}^n
\frac{(2n-j)!\,n!}{(2n)!\,(n-j)!\,j!}x^j.
```

The diagonal Padé remainder for the exponential is

```math
e^xP_n(-x)-P_n(x)
 =\frac{(-1)^n x^{2n+1}}{(2n)!}
   \int_0^1 e^{tx}t^n(1-t)^n\,dt.
```

To verify it, integrate $`x^{2n+1}\int_0^1 e^{tx}H(t)\,dt`$ by parts $`2n+1`$ times with $`H(t)=t^n(1-t)^n`$. The remaining integral vanishes since $`H`$ has degree $`2n`$. For $`n\le j\le 2n`$, the boundary derivatives are $`H^{(j)}(0)=(-1)^{j-n}j!\binom{n}{j-n}`$ and $`H^{(j)}(1)=(-1)^jH^{(j)}(0)`$. Derivatives of lower order vanish at both endpoints. Substituting gives the stated identity, including $`x=0`$ by continuity.

For $`|x|\le B`$, its absolute value is at most

```math
\frac{e^B B^{2n+1}(n!)^2}{(2n)!(2n+1)!}
=\exp[-2n\log n+O_B(n)]
```

as $`n\to\infty`$, using the beta integral and Stirling's formula. Moreover, $`P_n(x)\to e^{x/2}`$ uniformly on every compact set in the complex plane. For degree $`j`$, the coefficient is $`1/j!`$ times $`\prod_{\ell=0}^{j-1}(n-\ell)/(2n-\ell)`$. It converges to $`2^{-j}/j!`$ and is bounded by it, which proves uniform convergence by the exponential series. Thus $`P_n(x)`$ and $`P_n(-x)`$ are positive on the real band for all sufficiently large $`n`$, and

```math
Q_n(x)=P_n(x)+P_n(-x)\longrightarrow Q(x)=2\cosh(x/2).
```

The occupation $`P_n(-x)/Q_n(x)`$ has error at most $`\exp[-2n\log n+O_B(n)]`$, since its difference from $`f(x)`$ is the Padé remainder divided by $`Q_n(x)(1+e^x)`$, whose denominator is bounded below on the band.

The Padé rates use a common positive multiplier to fit a prescribed rate tolerance. Fix $`\eta\gt 0`$ and choose a real polynomial $`s`$ of degree $`M`$ so that $`\left\|sQ-1\right\|_\infty\le\eta/8`$. Uniform polynomial approximation to $`1/Q`$ on the band gives such a polynomial, and the inequality makes $`s`$ positive there. For all sufficiently large $`n`$, $`\left\|sQ_n-1\right\|_\infty\le\eta/4`$. Set

```math
p(x)=\frac{s(x)P_n(-x)}{1+\eta/4},
\qquad
q(x)=\frac{s(x)P_n(x)}{1+\eta/4}.
```

Both rates are positive and their sum lies in $`[(1-\eta/4)/(1+\eta/4),\,1]\subseteq[1-\eta,1]`$. The common multiplier leaves the occupation unchanged. Its degree $`M`$ is independent of $`R`$ for fixed $`B,\eta`$. Taking $`n=R-M`$ and substituting $`x=B\cos k`$ gives the claimed upper bound with realizable nonnegative trigonometric rates of degree at most $`R`$.
