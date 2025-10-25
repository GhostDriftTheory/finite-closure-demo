# verifier_sigma1.py
# Verify Σ1-style certificate table with exact rationals.
# Checks:
#   - alpha_L <= alpha_U
#   - K_L = 1/(1+alpha_U^2), K_U = 1/(1+alpha_L^2)  (monotone bounds)
#   - delta = 1/(1+Gamma^2) for a fixed Gamma (read from first row)
#   - (alpha_L)^2 <= 2 <= (alpha_U)^2 for sqrt(2) example (witnessing a valid bracket)
#
import csv
from fractions import Fraction
from typing import Tuple

def parse(fr_str:str) -> Fraction:
    p, q = fr_str.split('/')
    return Fraction(int(p), int(q))

def K_of_alpha(a:Fraction, lam:Fraction=Fraction(1,1)) -> Fraction:
    return Fraction(1,1) / (Fraction(1,1) + lam * a * a)

def main():
    rows = []
    with open("certificate_sigma1.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    assert rows, "empty certificate"
    # Assume lambda=1, Gamma fixed (we infer delta from first row and recover Gamma^2 = (1-delta)/delta)
    delta = parse(rows[0]["delta"])
    # Recover Gamma^2 as (1-delta)/delta (works for lam=1)
    gamma_sq = (Fraction(1,1) - delta) / delta

    for i, r in enumerate(rows):
        aL = parse(r["alpha_L"]); aU = parse(r["alpha_U"])
        KL = parse(r["K_L"]); KU = parse(r["K_U"])
        d  = parse(r["delta"])

        assert aL <= aU, f"row {i}: alpha_L > alpha_U"
        # Monotone bounds
        assert KL == K_of_alpha(aU), f"row {i}: K_L mismatch"
        assert KU == K_of_alpha(aL), f"row {i}: K_U mismatch"
        # Same delta
        assert d == delta, f"row {i}: delta inconsistent"
        # sqrt(2) witnessing
        assert aL*aL <= Fraction(2,1) <= aU*aU, f"row {i}: not bracketing sqrt(2)"
    print("OK: all Σ1 certificate checks passed.")
    print(f"Recovered Gamma^2 = {gamma_sq} (delta={delta})")

if __name__ == "__main__":
    main()
