# Optimal support for global thermal accuracy

The [stationary covariance bounds](minimax.md) control each momentum occupation. On a finite ring, many individually small errors can still make the two many-body states distinguishable. We determine the jump diameter needed to control their trace distance at fixed positive temperature.

## Statement

Use the [one-band gain/loss model](model.md) on an $`N`$-site periodic ring. The gain and loss rates $`p,q`$ are globally nonnegative trigonometric polynomials of degree at most $`R`$. The relaxation band $`1-\eta\le \Gamma(k)\le1`$, where $`\Gamma=p+q`$, need only hold at the sampled momenta $`K_N`$. The jump templates may depend on $`N`$. The target has mode occupations $`f_B(k)=(1+e^{B\cos k})^{-1}`$ with fixed $`B\gt 0`$. Write $`D_{N,R}(\eta)`$ for the optimal stationary trace distance and $`R_{\rm tr}(N,\varepsilon,\eta)`$ for the least diameter giving distance at most $`\varepsilon`$.

Let $`\kappa=\mathrm{arsinh}(\pi/B)`$ and $`s=\tfrac12\log N+\log(1/\varepsilon)`$, with natural logarithms. For any fixed $`0\lt \varepsilon_{\max}\lt 1`$, in the regime $`N\to\infty`$, $`0\lt \varepsilon\le\varepsilon_{\max}`$ and $`s=o(N)`$,

```math
\begin{aligned}
R_{\rm tr}(N,\varepsilon,0)
   &= \frac{s}{\kappa}+O_{B,\varepsilon_{\max}}(1),\\
R_{\rm tr}(N,\varepsilon,\eta)
   &= (1+o(1))\,\frac{s}{2\log s}
      &&\text{for every fixed }0\lt \eta\lt 1 .
\end{aligned}
```

At fixed trace error, these laws are $`(\log N)/(2\kappa)+O(1)`$ and $`(1+o(1))(\log N)/(4\log\log N)`$. Both retain the unit peak relaxation rate and a uniform positive rate floor. The Fourier and Padé constructions from the covariance theorem realize the upper bounds with one translated gain and one translated loss template.

## Whole-state error is set by the root sum of squared mode errors

The occupation eigenbasis is common to the two states. Their trace distance equals the total variation distance between the product laws with Bernoulli parameters $`r_k=p(k)/\Gamma(k)`$ and $`f_B(k)`$. Set $`\delta_k=r_k-f_B(k)`$, $`S^2=\sum_{k\in K_N}\delta_k^2`$, and $`m_B=(1+e^B)^{-1}`$. Then

```math
c\,\min(1,S)
 \le \tfrac12\left\|\rho_*-\rho_\beta\right\|_1
 \le \min\left(1,\frac{S}{\sqrt{2m_B(1-m_B)}}\right),
```

where $`c\gt 0.1798`$ is universal. For the lower bound, each marginal variation is $`|\delta_k|`$ and Theorem 1 of [Kontorovich](https://arxiv.org/html/2409.10368v2) applies to arbitrary product marginals. For the upper bound, the one-mode relative entropy is at most its chi-squared divergence $`\delta_k^2/[f_B(k)(1-f_B(k))]`$. Add relative entropies and apply Pinsker’s inequality.

For tolerances up to a fixed $`\varepsilon_{\max}\lt 1`$, another lower bound is useful. The one-mode affinity is
$`A_k=\sqrt{r_kf_B(k)}+\sqrt{(1-r_k)(1-f_B(k))}`$. Cauchy–Schwarz gives $`\delta_k^2\le 1-A_k^2\le 2(1-A_k)`$. Affinities multiply and the pointwise minimum of two masses is at most their geometric mean, so

```math
\tfrac12\left\|\rho_*-\rho_\beta\right\|_1
 \ge 1-\prod_k A_k
 \ge 1-e^{-S^2/2}.
```

When the trace distance is at most $`\varepsilon\le c/2`$, the tensorization bound gives $`S\le\varepsilon/c`$. When $`c/2\lt \varepsilon\le\varepsilon_{\max}`$, the affinity bound gives $`S\le\sqrt{2\log(1/(1-\varepsilon_{\max}))}`$. Together they imply that $`S=O_{\varepsilon_{\max}}(\varepsilon)`$ is necessary, while $`S\le\varepsilon\sqrt{2m_B(1-m_B)}`$ is sufficient.

## Exactly flat relaxation

For $`R\le N/3`$ and sufficiently large $`N`$, sampled flatness implies $`\Gamma=1`$ throughout the circle, since a trigonometric polynomial of degree at most $`R`$ with more than $`2R`$ distinct zeros is zero. It suffices to use $`r_k=p(k)`$ on the grid.

Let $`c_n`$ denote the continuous Fourier coefficients of $`f_B`$. The [thermal pole calculation](minimax.md#exactly-flat-total-rate) gives $`|c_n|\le C_Be^{-\kappa|n|}`$ for every $`n`$ and $`|c_n|\ge b_Be^{-\kappa n}`$ for all sufficiently large positive odd $`n`$. Choose an odd $`n\gt R`$ above that fixed threshold, with $`n-R=O_B(1)`$. Then $`n\lt N-R`$ and discrete orthogonality makes the sampled coefficient of $`p`$ vanish at $`n`$. The target’s sampled coefficient is

```math
\widetilde c_n=\frac1N\sum_{k\in K_N} f_B(k)e^{-ink}
              =\sum_{\ell\in\mathbb Z}c_{n+\ell N}.
```

The total alias contribution with $`\ell\ne0`$ is $`O_B(e^{-\kappa(N-n)})`$ by the geometric tail bound. Since $`n\le N/3+O_B(1)`$, this is smaller than half the leading coefficient for large $`N`$, uniformly in $`R\le N/3`$. Cauchy–Schwarz on the sampled coefficients gives
$`S/\sqrt N\ge|\widetilde c_n|\ge b'_B e^{-\kappa R}`$.

The positive truncated Fourier construction gives the reverse bound $`S/\sqrt N\le C'_B e^{-\kappa R}`$. Thus in this range

```math
D_{N,R}(0)\asymp_B\min\{1,\sqrt N\,e^{-\kappa R}\}.
```

The necessity and sufficiency in terms of $`S`$ give $`R_{\rm tr}=s/\kappa+O_{B,\varepsilon_{\max}}(1)`$. The sufficient candidate radius lies below $`N/3`$ when $`s=o(N)`$.

## Fixed positive rate variation

Consider first the continuum. For a fixed band tolerance $`0\lt \eta'\lt 1`$, the [finite-difference lower bound](minimax.md#a-finite-difference-lower-bound-with-rate-tolerance) gives
$`E_R(\eta')\ge \exp[-2R\log R-C_{B,\eta'}R]`$ for large $`R`$. We compare the finite-ring problem to this continuum bound in the sampled quadratic norm, even when the rate band was imposed only on $`K_N`$.

### Extend the sampled rate band

Denote the circle supremum norm by $`\left\|\cdot\right\|_\infty`$ and set $`d=\left\|\Gamma\right\|_\infty`$. Each point on the circle lies within $`\pi/N`$ of a sampled momentum. Bernstein’s trigonometric inequality gives
$`\left\|\Gamma'\right\|_\infty\le Rd`$, so

```math
d\le 1+\frac{\pi R}{N}d,\qquad
\min_k\Gamma(k)\ge1-\eta-\frac{\pi R}{N}d .
```

For $`\pi R/N\le(1-\eta)/4`$, these imply $`d\le2`$, $`\Gamma\ge(1-\eta)/2`$ and $`\Gamma/d\ge(1-\eta)/2`$. The last bound uses $`1/d\ge1-\pi R/N`$. Scaling both rates by $`1/d`$ preserves nonnegativity, the degree and the stationary ratio. It places the pair in the continuum rate band for $`\eta'=(1+\eta)/2`$. The unscaled residual $`g=p-\Gamma f_B`$ therefore satisfies

```math
\left\|g\right\|_\infty\ge \frac{1-\eta}{2}\exp[-2R\log R-C_{B,\eta'}R].
```

### Transfer the residual to the sampled norm

Write $`\left\|g\right\|_{2,N}^2=N^{-1}\sum_{k\in K_N}|g(k)|^2`$. Since $`\Gamma\le1`$ on the sample, $`S/\sqrt N\ge\left\|g\right\|_{2,N}`$. Let $`g_M`$ be the Fourier truncation of $`g`$ to frequencies $`|m|\le M`$, with $`M\gt R`$. The coefficients of $`\Gamma`$ have modulus at most $`d\le2`$. For $`|m|\gt R`$, $`p`$ has no contribution and $`\widehat g_m=-\sum_{|j|\le R}\widehat\Gamma_jc_{m-j}`$. Thus

```math
\tau_M=\left\|g-g_M\right\|_\infty
 \le C_B(R+1)e^{-\kappa(M-R)} .
```

If $`2M\lt N`$, the normalized sampled and circle quadratic norms of $`g_M`$ agree by orthogonality. Bounding its pointwise value by the Cauchy–Schwarz inequality for its $`2M+1`$ coefficients gives

```math
\left\|g\right\|_\infty
 \le \tau_M+\sqrt{2M+1}\bigl(\left\|g\right\|_{2,N}+\tau_M\bigr).
```

Take $`M=\lceil A_{B,\eta} R\log(R+2)\rceil`$ with $`A_{B,\eta}`$ large enough that the two tail terms in this inequality sum to at most half the continuum residual lower bound, for all sufficiently large $`R`$. The loss $`\sqrt{2M+1}`$ changes the logarithmic error by $`O(\log(R+2))`$. Consequently, for fixed $`B,\eta`$ and large $`R`$ with $`R\log(R+2)\le c_{B,\eta}N`$ for a sufficiently small constant,

```math
\frac{S}{\sqrt N}\ge \exp[-2R\log R-O_{B,\eta}(R)] .
```

The continuum Padé rates already satisfy the sampled band, and give
$`S/\sqrt N\le\exp[-2R\log R+O_{B,\eta}(R)]`$. Requiring $`S`$ of order $`\varepsilon`$ therefore reduces radius selection to $`2R\log R=s+O_{B,\eta,\varepsilon_{\max}}(R)`$. For any fixed $`0\lt a\lt 1`$, the radii nearest $`(1-a)s/(2\log s)`$ and $`(1+a)s/(2\log s)`$ are respectively impossible and sufficient for large $`N`$. Both lie in the sampled proof regime because $`s=o(N)`$. Lower diameters are excluded by inclusion of the feasible rate families as $`R`$ increases.

## A finite ring with certified separation

Take $`B=1`$, $`N=64`$ and $`R=6`$. The first missing odd frequency is $`n=7`$. The [pole bound](../verification/README.md) gives $`|c_7|\gt 1.32260381659\times10^{-6}`$. To certify sampling, use the contour $`|z|=2`$. There, $`|\mathrm{Im}[(z+z^{-1})/2]|\le3/4`$ and $`\mathrm{Re}(1+\exp[(z+z^{-1})/2])\ge1`$. It follows that $`|c_m|\le2^{-|m|}`$, using the evenness of the symbol for negative indices. The alias sum at frequency 7 is less than $`2^{-56}`$. Thus every flat range-six construction has $`S^2\ge64(1.3\times10^{-6})^2`$. The affinity lower bound implies trace distance greater than $`10^{-11}`$.

For $`\eta=0.12`$ the [range-six Padé witness](../verification/README.md) has uniform mode error less than $`8.69\times10^{-14}`$. At $`B=1`$, $`m_B(1-m_B)\gt 3/16`$ follows from $`e\lt 3`$. The trace upper bound is less than $`14(8.69\times10^{-14})\lt 10^{-11}`$. The [verifier](../verification/README.md) checks these endpoint inequalities in rational arithmetic.

## Time from an arbitrary input

For the constructed reservoirs, select stationary trace error at most $`\varepsilon/2`$ and use the [mixing bound](implications.md#what-changes-with-the-rate-constraint). Evolution time $`2\log(4N/\varepsilon)/(1-\eta)`$ suffices in the peak-rate normalization. For a converse in time, consider the vacuum and completely filled input. Their evolved momentum occupations differ by $`e^{-\Gamma(k)t}\ge e^{-t}`$ in every mode, and both distributions remain products. If both evolved states have trace distance at most $`\varepsilon`$ from the target, each occupation vector lies within $`O_{\varepsilon_{\max}}(\varepsilon)`$ of the target in Euclidean norm. Their Euclidean distance is at least $`\sqrt N e^{-t}`$, which implies $`t\ge s-O_{\varepsilon_{\max}}(1)`$. The time bounds establish the logarithmic order in the effective generator at fixed ripple. The support result is a stationary optimum for this time-independent reservoir family.
