"""Check the finite rate-flatness witness using Python's standard library."""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, factorial, isqrt


WITNESS_DIAMETERS = (4, 6, 8)
GRID_HALF_WIDTH = 256


def pade_coefficients(diameter):
    return [
        Fraction(
            factorial(2 * diameter - j) * factorial(diameter),
            factorial(2 * diameter) * factorial(diameter - j) * factorial(j),
        )
        for j in range(diameter + 1)
    ]


def check_pade_residual():
    """Check both the vanishing terms and the beta-integral coefficients."""
    for diameter in range(1, 13):
        coefficients = pade_coefficients(diameter)
        for n in range(2 * diameter + 9):
            actual = sum(
                (-1) ** j * coefficients[j] / factorial(n - j)
                for j in range(min(n, diameter) + 1)
            )
            if n <= diameter:
                actual -= coefficients[n]
            first_nonzero = 2 * diameter + 1
            if n < first_nonzero:
                expected = Fraction(0)
            else:
                power = n - first_nonzero
                expected = Fraction(
                    (-1) ** diameter * factorial(diameter + power) * factorial(diameter),
                    factorial(2 * diameter) * factorial(power)
                    * factorial(2 * diameter + power + 1),
                )
            assert actual == expected, (diameter, n, actual, expected)


def forward_difference(values):
    return [right - left for left, right in zip(values, values[1:])]


def check_finite_difference_inverse():
    """Exercise the exact inversion used in the variable-rate lower bound."""
    for diameter in range(1, 9):
        step_ratio = Fraction(diameter + 5, diameter + 4)
        increment = step_ratio - 1
        p = [Fraction(j**diameter - j + 1, 3) for j in range(2 * diameter + 2)]
        q = [Fraction(j**diameter + 2 * j + 3, 5) for j in range(2 * diameter + 2)]
        residual = [step_ratio**j * pj - qj for j, (pj, qj) in enumerate(zip(p, q))]
        for _ in range(diameter + 1):
            residual = forward_difference(residual)
        difference = [value / step_ratio**j for j, value in enumerate(residual)]
        reconstructed = Fraction(0)
        for k in range(diameter + 1):
            reconstructed += (
                (-1) ** k * comb(diameter + k, k)
                * (step_ratio / increment) ** k * difference[0]
            )
            difference = forward_difference(difference)
        reconstructed /= increment ** (diameter + 1)
        assert reconstructed == p[0], diameter


def check_positive_rates():
    """Certify the B=1 rate cap and lower bound without rounded exponentials."""
    half = Fraction(1, 2)
    last_term = 20
    exponential_terms = [half**j / factorial(j) for j in range(last_term + 1)]
    # All ratios in the omitted tail are no greater than 1/2.
    tail_upper = 2 * half ** (last_term + 1) / factorial(last_term + 1)
    exp_upper = sum(exponential_terms) + tail_upper
    cosh_upper = sum(exponential_terms[::2]) + tail_upper
    assert exp_upper < 2
    assert 1 / cosh_upper > Fraction(88, 100)

    for diameter in WITNESS_DIAMETERS:
        coefficients = pade_coefficients(diameter)
        assert coefficients[0] == 1
        assert all(0 < c <= half**j / factorial(j) for j, c in enumerate(coefficients))
        # On |x| <= 1, A_R(±x) >= 2 - exp(1/2), and A_R(x)+A_R(-x)
        # has positive even coefficients dominated by those of 2 cosh(x/2).
        assert 1 - sum(coefficients[1:]) >= 2 - exp_upper > 0


def atan_bounds(inverse, terms):
    """Return rational enclosures for arctan(1/inverse) by alternation."""
    total = sum(
        Fraction((-1) ** j, (2 * j + 1) * inverse ** (2 * j + 1))
        for j in range(terms)
    )
    next_total = total + Fraction(
        (-1) ** terms, (2 * terms + 1) * inverse ** (2 * terms + 1)
    )
    return min(total, next_total), max(total, next_total)


def first_omitted_fourier_lower(diameter):
    """Lower-bound the first pole pair's contribution using rational inputs."""
    first_odd = diameter + 1 if diameter % 2 == 0 else diameter + 2
    _, atan_five_upper = atan_bounds(5, 24)
    atan_239_lower, _ = atan_bounds(239, 12)
    pi_upper = 16 * atan_five_upper - 4 * atan_239_lower
    scale = 10**32
    radicand = (1 + pi_upper**2) * scale**2
    sqrt_upper = Fraction(isqrt(radicand.numerator // radicand.denominator) + 1, scale)
    return Fraction(2) / (sqrt_upper * (sqrt_upper + pi_upper) ** first_odd)


def as_decimal(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def evaluate(coefficients, x):
    result = Decimal(0)
    for coefficient in reversed(coefficients):
        result = x * result + coefficient
    return result


def check_finite_witness():
    flat_thresholds = ("5.48276083203e-5", "1.32260381659e-6", "3.19051096568e-8")
    ripple_thresholds = ("1.96837994458e-8", "8.68995878617e-14", "1.09225223558e-19")
    with localcontext() as context:
        context.prec = 75
        reference = Decimal(1) / 2
        normalization = 1 / (reference.exp() + (-reference).exp())
        print("B = 1, eta = 0.12, 513 energy samples per diameter")
        print("R   Padé upper (approx.)   grid maximum          flat lower (approx.)")
        for diameter, flat_threshold, ripple_threshold in zip(
            WITNESS_DIAMETERS, flat_thresholds, ripple_thresholds
        ):
            ripple_upper = Fraction(
                factorial(diameter) ** 2,
                2 * factorial(2 * diameter) * factorial(2 * diameter + 1),
            )
            flat_lower = first_omitted_fourier_lower(diameter)
            assert flat_lower > Fraction(flat_threshold)
            assert ripple_upper < Fraction(ripple_threshold)
            assert flat_lower > ripple_upper
            coefficients = [as_decimal(value) for value in pade_coefficients(diameter)]
            max_grid_error = Decimal(0)
            for j in range(-GRID_HALF_WIDTH, GRID_HALF_WIDTH + 1):
                x = Decimal(j) / GRID_HALF_WIDTH
                p = normalization * evaluate(coefficients, -x)
                q = normalization * evaluate(coefficients, x)
                gamma = p + q
                target = 1 / (1 + x.exp())
                max_grid_error = max(max_grid_error, abs(p / gamma - target))
                assert p > 0 and q > 0
                assert Decimal("0.88") <= gamma <= 1
            assert max_grid_error < as_decimal(ripple_upper)
            assert max_grid_error > as_decimal(ripple_upper / 3)
            print(
                f"{diameter:<3} {as_decimal(ripple_upper):.12e}"
                f"    {max_grid_error:.12e}    {as_decimal(flat_lower):.12e}"
            )


def main():
    check_pade_residual()
    check_finite_difference_inverse()
    check_positive_rates()
    check_finite_witness()
    print("Exact arithmetic and high-precision sample checks passed.")


if __name__ == "__main__":
    main()
