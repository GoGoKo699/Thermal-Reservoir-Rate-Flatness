# Verification

From the repository root, run the Python standard-library verifier.

```sh
python3 verification/run_checks.py
python3 verification/check_finite_ring.py
```

The verifier uses exact fractions for the Padé coefficients, their vanishing and nonvanishing residual coefficients, and the finite-difference identity that reconstructs the rate numerator in the lower bound. It also checks the rate budget and the arithmetic behind the uniform-error witness at $`B=2\beta \lvert J\rvert=1`$.

For each diameter $`R`$, the witness uses $`p=sP_R(-x)`$ and $`q=sP_R(x)`$, with $`x=\cos k`$ and $`s=1/[2\cosh(1/2)]`$. Positive Padé coefficients bounded by those of $`e^{x/2}`$ certify $`p,q\gt 0`$ and $`0.88\lt \mathrm{sech}(1/2)\le\Gamma=p+q\le1`$ for every $`x\in[-1,1]`$. Positivity and trigonometric degree at most $`R`$ give the finite-support factors by Fejér–Riesz.

| Diameter $`R`$ | Uniform error of the $`0.12`$-ripple witness is smaller than | Largest error on 513 grid points | Every flat-rate error is larger than |
| ---: | ---: | ---: | ---: |
| 4 | $`1.96837994458\times10^{-8}`$ | $`7.96906989806\times10^{-9}`$ | $`5.48276083203\times10^{-5}`$ |
| 6 | $`8.68995878617\times10^{-14}`$ | $`3.48500892507\times10^{-14}`$ | $`1.32260381659\times10^{-6}`$ |
| 8 | $`1.09225223558\times10^{-19}`$ | $`4.35949238093\times10^{-20}`$ | $`3.19051096568\times10^{-8}`$ |

The uniform upper certificate is $`(R!)^2/[2(2R)!(2R+1)!]`$. It follows by bounding $`e^{tx}/(1+e^x)\le1`$ for $`0\le t\le1`$ in the Padé integral remainder and using $`P_R(x)+P_R(-x)\ge2`$.

The flat-rate certificate uses the first odd Fourier mode $`n\gt R`$, where the nearest pole pair contributes $`2/[\sqrt{1+\pi^2}(\sqrt{1+\pi^2}+\pi)^n]`$ in magnitude. Contributions from the remaining pole pairs have the same phase. The verifier encloses $`\pi`$ by Machin's formula and bounds the square root from above with exact integer arithmetic, so the stated comparisons use conservative rounding.

The grid evaluates the covariance $`p/(p+q)`$ against $`1/(1+e^x)`$ at $`x=j/256`$ for $`j=-256,\ldots,256`$ with 75 decimal digits of working precision. These samples corroborate the finite witness. The analytic certificates apply throughout the continuum interval and the approximation proofs establish the asymptotic laws.

## Whole-state certificate on a 64-site ring

The second command certifies the [finite-ring example](../science/finite_ring_optimum.md#a-finite-ring-with-certified-separation) at $`B=1`$ and diameter six. Discrete orthogonality excludes the seventh Fourier mode from every flat-rate design. A geometric alias bound transfers the continuum pole certificate to the sampled mode. The product affinity then gives a trace-distance lower certificate greater than $`5.59\times10^{-11}`$. For the 12% ripple construction the existing Padé certificate and Pinsker's inequality give trace distance smaller than $`1.22\times10^{-12}`$. The inequalities against the common tolerance $`10^{-11}`$ use exact rational arithmetic.

## Near-critical pole projection

The additional high-precision diagnostic for the [quantitative near-critical theorem](../science/critical_prefactor.md) uses the pinned optional dependency:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_critical_prefactor.py
```

It obtains the discrete pole moments independently by integrating the thermal Fourier coefficients at 100 decimal digits, then solves the weighted projection normal equations. At each of $`B=1,3`$ and $`L=2,4,6,8`$, the first $`L+1`$ residual moments vanish to less than $`10^{-65}`$ in absolute value; the coefficient norm satisfies the root-based bound. The partial moment tail (indices zero through 22) is smaller than that of the ordinary pointwise interpolation comparator in all eight examples. For example, at $`B=1,L=8`$, these two partial tails are about $`5.98\times10^{-51}`$ and $`2.06\times10^{-18}`$, respectively.

The script also reconstructs both degree-24 gain and loss rate pairs at $`L=2`$, using a shared ripple budget (the larger of the two explicit coefficient-norm bounds). The gain polynomial is the direct finite Fourier convolution and truncation of the gain target. The script checks a conservative sufficient tail-envelope positivity margin and samples the resulting physical rate polynomials and occupations at 257 momenta:

| Band parameter | Shared ripple cap | Projected occupation error (sample maximum) | Pointwise interpolation error (sample maximum) |
| ---: | ---: | ---: | ---: |
| 1 | $`3.16\times10^{-16}`$ | $`3.64\times10^{-32}`$ | $`2.72\times10^{-24}`$ |
| 3 | $`5.89\times10^{-8}`$ | $`3.95\times10^{-18}`$ | $`1.12\times10^{-13}`$ |

These are high-precision finite diagnostics, not interval-certified error bounds or estimates of the optimal asymptotic constant. The square-norm projection, coefficient budget, and universal moment-test converse are established in the analytical proof; the finite arithmetic tests support the construction and distinguish the two approximation mechanisms.
