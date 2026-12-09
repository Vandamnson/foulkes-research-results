import Arc.Truncate
import Thin.Gaussian

/-! The Gaussian coefficients are supported on the rectangle. Consequently
finite evaluation preserves the recurrence for every complex argument. -/
namespace FixedRank.Tilt
open Arc Thin Finset
noncomputable section

def G (q : ℂ) (b a : ℕ) : ℂ := Arc.poly (b*a) (Thin.gaussian b a) q

theorem gaussian_support {b a r : ℕ} (hr : b*a < r) :
    PowerSeries.coeff r (gaussian b a) = 0 := by
  induction b generalizing a r with
  | zero =>
    rw [gaussian_zero_left, PowerSeries.coeff_one, ite_eq_right (by omega)]
  | succ b ihb =>
    induction a generalizing r with
    | zero =>
      rw [gaussian_zero_right, PowerSeries.coeff_one, ite_eq_right (by omega)]
    | succ a iha =>
      have hsmall : (b+1)*a < r :=
        (Nat.mul_le_mul_left (b+1) (Nat.le_succ a)).trans_lt hr
      have hrest : b*(a+1) < r-(a+1) := by
        rw [Nat.succ_mul] at hr
        omega
      rw [gaussian_step, map_add, iha hsmall, zero_add, PowerSeries.coeff_X_pow_mul']
      split
      · exact ihb hrest
      · rfl

theorem poly_extend {N M : ℕ} (P : PowerSeries ℤ) (q : ℂ) (h : N ≤ M)
    (hs : ∀ r, N < r → PowerSeries.coeff r P = 0) :
    poly M P q = poly N P q := by
  induction M, h using Nat.le_induction with
  | base => rfl
  | succ m hm ih => exact (poly_succ P q (hs _ (Nat.lt_succ_of_le hm))).trans ih

theorem poly_shift (N k : ℕ) (P : PowerSeries ℤ) (q : ℂ) :
    poly (N+k) (PowerSeries.X^k * P) q = q^k * poly N P q := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.add_succ, pow_succ' PowerSeries.X, mul_assoc, poly_X, ih,
      pow_succ' q, mul_assoc]

theorem poly_add (N : ℕ) (P Q : PowerSeries ℤ) (q : ℂ) :
    poly N (P+Q) q = poly N P q + poly N Q q := by
  unfold poly eval
  simp only [map_add, Int.cast_add, add_mul, sum_add_distrib]

theorem G_zero_left (q : ℂ) (a : ℕ) : G q 0 a = 1 := by
  rw [G, Nat.zero_mul, gaussian_zero_left]
  simp [poly, eval]

theorem G_zero_right (q : ℂ) (b : ℕ) : G q b 0 = 1 := by
  rw [G, Nat.mul_zero, gaussian_zero_right]
  simp [poly, eval]

theorem G_step (q : ℂ) (b a : ℕ) :
    G q (b+1) (a+1) = G q (b+1) a + q^(a+1) * G q b (a+1) := by
  unfold G
  rw [gaussian_step, poly_add]
  apply congrArg₂ (· + ·)
  · exact poly_extend _ _ (Nat.mul_le_mul_left (b+1) (Nat.le_succ a))
      (fun _ hr => gaussian_support hr)
  · rw [Nat.succ_mul b (a+1), poly_shift]

end
end FixedRank.Tilt
