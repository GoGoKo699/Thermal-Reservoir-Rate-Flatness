"""High-precision diagnostics for the near-critical pole projection.

Moments are obtained independently via quadrature of the thermal Fourier
coefficients. This checks finite examples and is not interval arithmetic or
a proof of the uniform asymptotic theorem.
"""
import mpmath as mp

mp.mp.dps = 100


def run(B):
    B = mp.mpf(B)
    t = lambda m: mp.exp(-mp.asinh((2*m+1)*mp.pi/B))
    x = lambda m: t(m)**2
    w = lambda m: 2/(B*mp.cosh(mp.asinh((2*m+1)*mp.pi/B)))
    x0, a0 = x(0), w(0)*t(0)
    f = lambda k: 1/(1+mp.exp(B*mp.cos(k)))
    # mu_k=sum_m (w_m*t_m)*x_m**k, from independent Fourier quadrature
    mu = [(-1)**(k+1)*mp.quad(
        lambda theta: mp.cos((2*k+1)*theta)*f(theta),
        [0, mp.pi/2, mp.pi])/mp.pi for k in range(32)]

    for L in (2, 4, 6, 8):
        gram = mp.matrix([[mu[i+j] for j in range(L+1)]
                          for i in range(L+1)])
        coeff = list(mp.lu_solve(gram, mp.matrix(
            [a0*x0**k for k in range(L+1)])))
        pval = sum(coeff[j]*x0**j for j in range(L+1))

        # Pointwise interpolation comparator, using explicit thermal nodes.
        old = [mp.mpf(1)]
        for i in range(1, L+1):
            node = x(i)
            next_coeff = [mp.mpf(0)]*(len(old)+1)
            for j, value in enumerate(old):
                next_coeff[j] -= node*value/(x0-node)
                next_coeff[j+1] += value/(x0-node)
            old = next_coeff

        def moment(c, k):
            return a0*x0**k - sum(mu[k+j]*c[j] for j in range(L+1))

        norm = sum(abs(b) for b in coeff)
        root_bound = mp.fprod((1+x(i))/(1-x(i)/x0)
                              for i in range(1, L+1))
        assert 0 < pval <= 1+mp.mpf("1e-70")
        assert norm*x0**L <= root_bound*(1+mp.mpf("1e-70"))
        assert max(abs(moment(coeff, k)) for k in range(L+1)) < mp.mpf("1e-65")
        # Check a finite partial tail k<=22, not all residual moments.
        projected_tail = sum(abs(moment(coeff, k)) for k in range(23))
        old_tail = sum(abs(moment(old, k)) for k in range(23))
        assert projected_tail < old_tail
        print("B=", B, "L=", L, "normalized coefficient norm=",
              mp.nstr(norm*x0**L, 7),
              "bound=", mp.nstr(root_bound, 7),
              "partial projected tail=", mp.nstr(projected_tail, 7),
              "interpolation=", mp.nstr(old_tail, 7))

        if L == 2:
            physical_example(B, t(0), f, mu, coeff, old)


def physical_example(B, t0, f, mu, coeff, old):
    """Rebuild two finite trigonometric rate pairs at a common ripple cap."""
    r = R = 24
    L = len(coeff)-1

    def fourier_f(n):
        n = abs(n)
        if n == 0:
            return mp.mpf("0.5")
        if n % 2 == 0:
            return mp.mpf(0)
        k = (n-1)//2
        return (-1)**(k+1)*mu[k]

    budget = 4*t0**r*max(sum(abs(b) for b in coeff),
                         sum(abs(b) for b in old))
    mB = 1/(1+mp.exp(B))
    assert 0 < budget < 1

    def measure(b):
        U = {0: 2*sum(abs(v) for v in b)}
        for j, value in enumerate(b):
            d = r-2*j
            U[d] = U[-d] = (-1)**(r//2+j)*value
        gamma = {d: -t0**r*v for d, v in U.items()}
        gamma[0] += 1
        p = [fourier_f(n) - t0**r*sum(v*fourier_f(n-d)
             for d, v in U.items()) for n in range(R+1)]

        # Crude analytic tail envelope from |fhat_n|<=t0**(n-1), n>=1
        # (the first absolute coefficient is <=1). Numerically check the
        # resulting sufficient strict positivity margin, not an interval
        # certificate of the computed coefficients.
        residual_bound = 2*t0**r*(1+sum(abs(v) for v in U.values()))/(1-t0)
        assert residual_bound < mB*(1-budget)/2

        largest = mp.mpf(0)
        for j in range(257):
            k = mp.pi*j/128
            rate = gamma[0]+2*sum(v*mp.cos(d*k)
                                  for d, v in gamma.items() if d > 0)
            gain = p[0]+2*sum(p[n]*mp.cos(n*k) for n in range(1, R+1))
            assert 1-budget-mp.mpf("1e-90") <= rate <= 1+mp.mpf("1e-90")
            assert 0 < gain < rate
            largest = max(largest, abs(gain/rate-f(k)))
        return largest

    improved, baseline = measure(coeff), measure(old)
    assert improved < baseline
    print("  R=", R, "common ripple budget=", mp.nstr(budget, 7),
          "sampled projected error=", mp.nstr(improved, 7),
          "interpolation=", mp.nstr(baseline, 7))


if __name__ == "__main__":
    for band in (1, 3):
        run(band)
