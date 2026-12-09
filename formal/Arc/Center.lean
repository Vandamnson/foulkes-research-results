import Arc.Truncate

/-! Reflection about degree N/2 turns into conjugation on the unit
circle. Removing the phase leaves a real value, even for odd N. -/
namespace FixedRank.Arc
open Finset
open scoped ComplexConjugate

theorem poly_reverse (N : ℕ) (P : PowerSeries ℤ)
    (hs : ∀ i j : ℕ, i+j=N → PowerSeries.coeff i P = PowerSeries.coeff j P)
    (q : ℂ) (hq : q ≠ 0) : poly N P q = q^N * poly N P q⁻¹ := by
  simp only [poly, eval]
  rw [← sum_range_reflect (fun j => ((PowerSeries.coeff j P : ℤ) : ℂ) * q^j) (N+1), mul_sum]
  refine sum_congr rfl fun j hj => ?_
  have hj' : j ≤ N := Nat.le_of_lt_succ (mem_range.mp hj)
  rw [Nat.add_sub_cancel, hs (N-j) j (Nat.sub_add_cancel hj'), pow_sub₀ q hq hj', inv_pow]
  ac_rfl

theorem poly_conj (N : ℕ) (P : PowerSeries ℤ) (q : ℂ) :
    conj (poly N P q) = poly N P (conj q) := by
  simp only [poly, eval]
  rw [map_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [map_mul, map_intCast, map_pow]

theorem poly_center (N : ℕ) (P : PowerSeries ℤ)
    (hs : ∀ i j : ℕ, i+j=N → PowerSeries.coeff i P = PowerSeries.coeff j P) (t : ℝ) :
    star (Complex.exp (-((N:ℂ) * t * Complex.I / 2)) *
      poly N P (Complex.exp ((t:ℂ)*Complex.I))) =
    Complex.exp (-((N:ℂ) * t * Complex.I / 2)) *
      poly N P (Complex.exp ((t:ℂ)*Complex.I)) := by
  have hunit : conj (Complex.exp ((t:ℂ) * Complex.I)) =
      (Complex.exp ((t:ℂ) * Complex.I))⁻¹ := by
    rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, mul_neg,
      Complex.exp_neg]
  have hphase : conj (Complex.exp (-((N:ℂ) * t * Complex.I / 2))) =
      Complex.exp (-((N:ℂ) * t * Complex.I / 2)) *
        Complex.exp ((t:ℂ) * Complex.I)^N := by
    rw [← Complex.exp_conj, ← Complex.exp_nat_mul, ← Complex.exp_add]
    apply congrArg Complex.exp
    rw [map_neg, map_div₀, map_mul, map_mul, map_natCast, Complex.conj_ofReal,
      Complex.conj_I, map_ofNat]
    ring
  rw [Complex.star_def, map_mul, poly_conj, hunit, hphase, mul_assoc,
    ← poly_reverse N P hs _ (Complex.exp_ne_zero _)]

end FixedRank.Arc
