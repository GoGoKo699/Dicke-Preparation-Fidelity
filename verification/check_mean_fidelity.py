"""Exact counts of same-sign pairs and the independent-spin benchmark."""
from fractions import Fraction
from itertools import combinations
from math import comb, exp

for n in (8, 16, 32, 64):
    count = comb(n, 2)
    weight = Fraction()
    mean = Fraction()
    for row in range(n):
        signs = [(-1)**((row & site).bit_count()) for site in range(n)]
        support = sum(a == b for a, b in combinations(signs, 2))
        probability = Fraction(4*support, n*n*(n-1))
        weight += probability
        mean += probability*Fraction(support, count)
    assert weight == 1 and mean == Fraction(n, 2*(n-1))
    product = count*Fraction(2,n)**2*Fraction(n-2,n)**(n-2)
    assert 2*exp(-2) < product < mean
    print(f"{n} fixed {mean} product {float(product):.8f}")
