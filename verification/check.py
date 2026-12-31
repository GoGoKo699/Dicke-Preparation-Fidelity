"""Check exact combinatorics and phase integrals for small Dicke arrays."""
from fractions import Fraction
from math import comb, pi, sqrt
from cmath import exp


def binomial(n, j, p):
    if j < 0 or j > n:
        return 0
    return comb(n, j) * p**j * (1 - p)**(n - j)


def endpoint_domination(n, k, m):
    p = Fraction(k, n)
    rest = n - 2 * m
    largest = max(binomial(rest, j, p) for j in range(rest + 1))
    base = binomial(n, k, p)
    total = 0
    for j in range(2 * m + 1):
        hit = (Fraction(comb(2 * m, j) * comb(rest, k - j), comb(n, k))
               if 0 <= k - j <= rest else 0)
        ref = binomial(2 * m, j, p)
        assert hit * base == ref * binomial(rest, k - j, p)
        assert hit * base <= ref * largest
        total += hit
    assert total == 1


def integral_test(b, m, p):
    # Exactly integrate the coherent profile using Fourier quadrature,
    # then compare with the squared norm of its coefficient sequence.
    q = b * m // 2
    angles = [2 * pi * j / (2 * q + 1) for j in range(2 * q + 1)]
    values = [abs((1 - p) + p * exp(1j * t)) ** (2 * q) for t in angles]
    integral = sum(values) / len(angles)
    exact = sum(binomial(q, j, p)**2 for j in range(q + 1))
    assert abs(integral - exact) < 1e-12
    return integral * sqrt(2 * pi * m * b * p * (1 - p))


def split(n, k, b):
    def prob(j):
        if not 0 <= k - j <= n - b:
            return Fraction(0)
        return Fraction(comb(b, j) * comb(n - b, k - j), comb(n, k))
    masses = [prob(j) for j in range(b + 1)]
    assert sum(masses) == 1
    return max(masses)


if __name__ == "__main__":
    for n in range(4, 25):
        for k in range(1, n):
            for m in range(1, n // 4 + 1):
                endpoint_domination(n, k, m)
    print("endpoint ratios exact through 24 sites")
    assert split(12, 6, 4) == Fraction(5, 11)
    print("8+4 split", split(12, 6, 4))
    for p in (0.5, 0.125):
        print("normalized coherent moments at", p,
              [round(integral_test(16, m, p), 6) for m in (4, 12, 32)])
