"""Certify the B=1, N=64 example with rational arithmetic."""

from fractions import Fraction
from math import factorial

from run_checks import as_decimal, check_positive_rates, first_omitted_fourier_lower


def main():
    size = 64
    diameter = 6
    missing_mode = 7
    tolerance = Fraction("1e-11")
    assert diameter < missing_mode < size - diameter

    # The |z|=2 contour bounds the m-th coefficient by 2**(-abs(m)).
    alias_bound = (
        Fraction(1, 2 ** (size - missing_mode))
        + Fraction(1, 2 ** (size + missing_mode))
    ) / (1 - Fraction(1, 2**size))
    sampled_mode_lower = first_omitted_fourier_lower(diameter) - alias_bound
    assert sampled_mode_lower > Fraction("1.3e-6")

    half_squared_error = size * sampled_mode_lower**2 / 2
    flat_lower = half_squared_error / (1 + half_squared_error)
    assert flat_lower > tolerance

    check_positive_rates()
    pade_upper = Fraction(
        factorial(diameter) ** 2,
        2 * factorial(2 * diameter) * factorial(2 * diameter + 1),
    )
    # Since e < 3, the Bernoulli variance exceeds 3/16. Bound the
    # resulting Pinsker coefficient by 14 without a floating square root.
    assert 14**2 > Fraction(8 * size, 3)
    ripple_upper = 14 * pade_upper
    assert ripple_upper < tolerance

    print(f"Flat-rate trace distance exceeds {as_decimal(flat_lower):.5E}.")
    print(f"Ripple witness trace distance is below {as_decimal(ripple_upper):.5E}.")


if __name__ == "__main__":
    main()
