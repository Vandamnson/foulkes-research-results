import Mathlib.Analysis.Real.Sqrt
import Growth.Ratio

/-! The dimension gain eventually absorbs any fixed multiple of the
square root of the smaller degree, even when the degrees are adjacent. -/
namespace FixedRank.Growth

theorem root_gain (d A : ℕ) (hd : 1 ≤ d) {K : ℝ} (hK : 0 < K) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      K * Real.sqrt a * dim d a b ≤ dim d b a := by
  obtain ⟨M,hM⟩ := exists_nat_gt (max (charge d A) ((K * charge d A)^2))
  refine ⟨max (d+2) M, ?_⟩
  intro a b ha hab hb
  have hA : 1 ≤ A := by
    by_contra! h
    have h0 : A = 0 := by omega
    rw [h0, zero_mul] at hb
    omega
  have hc := hM.le.trans (Nat.cast_le.mpr (max_le_iff.mp ha).2)
  have hp := charge_pos d hA
  have hs : K * charge d A ≤ Real.sqrt a := by
    simpa only [Real.sqrt_sq (mul_pos hK hp).le] using
      Real.sqrt_le_sqrt (max_le_iff.mp hc).2
  have hw : charge d A * (K * Real.sqrt a) ≤ (a:ℝ) := by
    calc
      _ = K * charge d A * Real.sqrt a := by ring
      _ ≤ Real.sqrt a * Real.sqrt a := mul_le_mul_of_nonneg_right hs (Real.sqrt_nonneg _)
      _ = _ := Real.mul_self_sqrt (Nat.cast_nonneg _)
  apply le_of_mul_le_mul_left _ hp
  rw [← mul_assoc]
  exact (mul_le_mul_of_nonneg_right hw (dim_nonneg _ _ _)).trans
    (ratio hd (max_le_iff.mp ha).1 hab hb (max_le_iff.mp hc).1)

end FixedRank.Growth
