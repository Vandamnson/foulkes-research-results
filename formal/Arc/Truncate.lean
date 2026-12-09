import Arc.Fourier
import Mathlib.RingTheory.PowerSeries.Basic

/-! Finite evaluation of integer power series. Multiplication by X shifts
the cutoff, and the difference formula keeps the endpoint condition explicit. -/
namespace FixedRank.Arc
open Finset
noncomputable section

def poly (N : ℕ) (P : PowerSeries ℤ) (q : ℂ) : ℂ :=
  eval N (fun j => ((PowerSeries.coeff j P : ℤ) : ℂ)) q

theorem poly_sub (N : ℕ) (P Q : PowerSeries ℤ) (q : ℂ) :
    poly N (P-Q) q = poly N P q - poly N Q q := by
  simp only [poly, eval]
  simp only [map_sub, Int.cast_sub, sub_mul, sum_sub_distrib]

theorem poly_succ {N : ℕ} (P : PowerSeries ℤ) (q : ℂ)
    (hz : PowerSeries.coeff (N+1) P = 0) : poly (N+1) P q = poly N P q := by
  simp only [poly, eval]
  rw [sum_range_succ, hz, Int.cast_zero, zero_mul, add_zero]

theorem poly_X (N : ℕ) (P : PowerSeries ℤ) (q : ℂ) :
    poly (N+1) (PowerSeries.X * P) q = q * poly N P q := by
  simp only [poly, eval]
  rw [sum_range_succ', PowerSeries.coeff_zero_X_mul, Int.cast_zero, zero_mul,
    add_zero, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [PowerSeries.coeff_succ_X_mul, pow_succ]
  ac_rfl

theorem poly_diff {N : ℕ} (P : PowerSeries ℤ) (q : ℂ)
    (hz : PowerSeries.coeff (N+1) P = 0) :
    poly (N+1) ((1-PowerSeries.X) * P) q = (1-q) * poly N P q := by
  rw [sub_mul, one_mul, poly_sub, poly_succ P q hz, poly_X, sub_mul, one_mul]

end
end FixedRank.Arc
