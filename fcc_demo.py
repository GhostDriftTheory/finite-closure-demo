# fcc_demo.py
# Minimal, reproducible demo for Finite Constructive Closure (FCC) ideas.
# Focus: exact rationals (fractions), outward-rounded bounds, and finite-window positivity.
#
# What it shows (toy model, but faithful to the principles):
#   1) ρ_C -> ρ_K : From a fast Cauchy name for α=√2 to a kernel-window representation
#      using K(α)=1/(1+λ α^2) with λ=1 (monotone decreasing for α≥0).
#   2) Finite-band positivity on [-Γ,Γ] : δ = 1/(1+λ Γ^2).
#   3) Σ1-style certificate table: rational bounds that can be checked independently.
#
# No external dependencies. Works with Python 3.x.

from fractions import Fraction
from typing import Tuple, List

def sqrt2_cauchy_bound(n_bits:int) -> Tuple[Fraction, Fraction]:
    """
    Return rational lower/upper bounds [L, U] for sqrt(2) with width <= 2^{-n_bits}.
    Uses binary scaling: floor(sqrt(2)*2^n)/2^n and ceil counterpart.
    """
    scale = 1 << n_bits
    # We cannot compute sqrt exactly; use integer bounds via squaring.
    # Find largest m with m^2 <= 2*scale^2.
    target = 2 * scale * scale
    # Integer sqrt via binary search
    lo, hi = 0, 2*scale  # obviously enough
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid*mid <= target:
            lo = mid
        else:
            hi = mid
    # lo^2 <= target < (lo+1)^2
    lower = Fraction(lo, scale)
    # Upper bound: if lo^2 == target it's exact; else next dyadic up
    if lo*lo == target:
        upper = Fraction(lo, scale)
    else:
        upper = Fraction(lo+1, scale)
    return lower, upper

def K_of_alpha(alpha:Fraction, lam:Fraction=Fraction(1,1)) -> Fraction:
    """K(α) = 1/(1 + λ α^2) (even, decreasing on α>=0)."""
    return Fraction(1,1) / (Fraction(1,1) + lam * alpha * alpha)

def K_bounds(alpha_interval:Tuple[Fraction,Fraction], lam:Fraction=Fraction(1,1)) -> Tuple[Fraction,Fraction]:
    """
    Given α in [L,U] with L>=0, and K decreasing in α,
    we have K(α) in [ K(U), K(L) ].
    """
    L, U = alpha_interval
    assert L >= 0 and U >= 0
    low = K_of_alpha(U, lam)  # lower bound
    up  = K_of_alpha(L, lam)  # upper bound
    return (low, up)

def invert_K_interval(K_interval:Tuple[Fraction,Fraction], lam:Fraction=Fraction(1,1), steps:int=60) -> Tuple[Fraction,Fraction]:
    """
    Recover α-interval from K-interval by monotone bisection on α ∈ [0, 2].
    (Enough for sqrt(2)≈1.4142...)
    Uses exact rational comparisons with K(α).
    """
    K_low, K_up = K_interval
    # Search for bounds a s.t. K(a) >= K_up and K(a) <= K_low (monotonicity).
    # Lower α bound (aL): smallest α with K(α) <= K_up? Actually K_up is upper of K; we want α_L s.t. K(α_L)=K_up from above.
    # We'll bracket by checking K(mid) vs target and shrink interval.
    def find_alpha_for_K(target:Fraction, tolerance_bits:int=60) -> Fraction:
        lo, hi = Fraction(0,1), Fraction(2,1)
        for _ in range(tolerance_bits):
            mid = (lo + hi) / 2
            val = K_of_alpha(mid, lam)
            if val > target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    # α in [aL, aU] with aL from K_up (bigger val -> smaller α), aU from K_low (smaller val -> larger α).
    aL = find_alpha_for_K(K_up, steps)
    aU = find_alpha_for_K(K_low, steps)
    return (aL, aU)

def finite_band_delta(Gamma:Fraction, lam:Fraction=Fraction(1,1)) -> Fraction:
    """Finite-band positivity δ = min_{|ξ|<=Gamma} 1/(1+λ ξ^2) = 1/(1+λ Γ^2)."""
    return Fraction(1,1) / (Fraction(1,1) + lam * Gamma * Gamma)

def as_p_over_q(fr:Fraction) -> str:
    return f"{fr.numerator}/{fr.denominator}"

def demo_certificate(rows:int=6, start_bits:int=8, step_bits:int=4, lam:Fraction=Fraction(1,1), Gamma:Fraction=Fraction(3,1)):
    """
    Produce a Σ1-style certificate rows for α = sqrt(2).
    Columns:
      n_bits, alpha_L, alpha_U, K_L, K_U, delta(Gamma), comment
    """
    cert = []
    delta = finite_band_delta(Gamma, lam)
    for i in range(rows):
        n = start_bits + i*step_bits
        aL, aU = sqrt2_cauchy_bound(n)
        KL, KU = K_bounds((aL, aU), lam)
        cert.append({
            "n_bits": n,
            "alpha_L": as_p_over_q(aL),
            "alpha_U": as_p_over_q(aU),
            "K_L": as_p_over_q(KL),
            "K_U": as_p_over_q(KU),
            "delta": as_p_over_q(delta),
            "comment": "dyadic Cauchy -> kernel window (outward bounds)"
        })
    return cert

def main():
    lam = Fraction(1,1)
    Gamma = Fraction(3,1)

    print("=== FCC minimal demo ===")
    # (A) ρ_C -> ρ_K bounds for α=√2
    for n in [8, 12, 16, 20]:
        aL, aU = sqrt2_cauchy_bound(n)
        KL, KU = K_bounds((aL, aU), lam)
        print(f"n={n:2d}: alpha in [{aL}, {aU}]  ->  K(alpha) in [{KL}, {KU}]")

    # (B) Finite-band positivity on [-Γ, Γ]
    delta = finite_band_delta(Gamma, lam)
    print(f"Finite-band positivity: δ = 1/(1+λ Γ^2) with Γ={Gamma}, λ={lam}  => δ = {delta}")

    # (C) Invert K-interval back to α-interval via monotone bisection
    aL, aU = sqrt2_cauchy_bound(16)
    KL, KU = K_bounds((aL, aU), lam)
    invL, invU = invert_K_interval((KL, KU), lam, steps=70)
    print(f"Inversion check: α in [{float(invL):.6f}, {float(invU):.6f}]  (should cover ~1.4142)")

    # (D) Σ1-style certificate table preview
    cert = demo_certificate(rows=6, start_bits=8, step_bits=6, lam=lam, Gamma=Gamma)
    print("\nCertificate preview (first 3 rows):")
    for row in cert[:3]:
        print(row)

if __name__ == "__main__":
    main()
