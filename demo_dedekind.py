# demo_dedekind.py
# Minimal Dedekind cut -> kernel-window (ρ_D -> ρ_K) for α = sqrt(2).
# The left cut is L = { q ∈ Q : q <= 0 or q^2 < 2 }.
# We produce dyadic brackets [a_n, b_n] by binary search, then derive K-bounds.
from fractions import Fraction

def in_left_cut_sqrt2(q:Fraction) -> bool:
    return (q <= 0) or (q*q < 2)

def bracket_from_cut(n_bits:int) -> (Fraction, Fraction):
    # search on [0, 2] for sqrt(2) with dyadic grid 2^{-n_bits}
    step = Fraction(1, 1<<n_bits)
    lo, hi = Fraction(0,1), Fraction(2,1)
    # invariant: lo ∈ L, hi ∉ L
    assert in_left_cut_sqrt2(lo) and not in_left_cut_sqrt2(hi)
    # binary search for ~n_bits steps
    for _ in range(n_bits):
        mid = (lo + hi) / 2
        if in_left_cut_sqrt2(mid):
            lo = mid
        else:
            hi = mid
    # outward rounding to grid
    aL = lo - (lo % step)         # round down to grid
    bU = hi if hi % step == 0 else hi + (step - hi % step)  # round up
    return aL, bU

def K_of_alpha(alpha:Fraction, lam:Fraction=Fraction(1,1)) -> Fraction:
    return Fraction(1,1)/(Fraction(1,1)+lam*alpha*alpha)

def main():
    lam = Fraction(1,1)
    for n in [8, 12, 16]:
        aL, bU = bracket_from_cut(n)
        KL = K_of_alpha(bU, lam)   # lower
        KU = K_of_alpha(aL, lam)   # upper
        print(f"n={n}: [aL,bU]=[{aL},{bU}]  ->  K∈[{KL},{KU}]")

if __name__ == "__main__":
    main()
