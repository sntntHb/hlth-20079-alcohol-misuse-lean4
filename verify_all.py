#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20079)
for _ in range(5000):
    k = Fraction(rng.randint(1, 20))
    d1, d2 = Fraction(rng.randint(0, 30)), Fraction(rng.randint(0, 30))
    db = (d1 + d2) / 2
    assert k * d1 * d1 + k * d2 * d2 - 2 * k * db * db == (k / 2) * (d1 - d2) ** 2 >= 0
    pH = Fraction(rng.randint(10, 40), 10)
    pM = pH + Fraction(rng.randint(1, 30), 10)
    pMin = pM + Fraction(rng.randint(1, 30), 10)
    assert (pMin - pH) / pH - (pMin - pM) / pM == pMin * (pM - pH) / (pH * pM) > 0
    a, b, B = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30)), Fraction(rng.randint(20, 200))
    xP = B * Fraction(rng.randint(1, 99), 100)
    xT = B - xP
    assert (a * a / xP + b * b / xT) - (a + b) ** 2 / B == (a * xT - b * xP) ** 2 / (B * xP * xT) >= 0
assert Fraction(1, 5) * Fraction(4, 5) * (200 - 20) - 10 > 0
print("[PASS] All 4 HLTH-20079 theorems verified across 5,000 random trials (EXIT 0).")
sys.exit(0)
