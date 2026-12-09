import Cycles.Size
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Increasing the number of letters by a factor c≥1 increases the
volume of multisets of size k by at most a factor c^k. -/
namespace FixedRank.Growth
open Cycles
noncomputable section
variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]

theorem volume_compare {c : ℝ} (hc : 1 ≤ c)
    (h : (Fintype.card ι : ℝ) ≤ c * Fintype.card κ) (k : ℕ) :
    volume ι k ≤ c^k * volume κ k := by
  have hc0 : 0 ≤ c := zero_le_one.trans hc
  induction k with
  | zero => rw [volume_zero, volume_zero, pow_zero, one_mul]
  | succ k ih =>
    have hk : (Fintype.card ι : ℝ) + k ≤ c * ((Fintype.card κ : ℝ) + k) := by
      rw [mul_add]
      exact add_le_add h (le_mul_of_one_le_left (Nat.cast_nonneg _) hc)
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < k+1)
    rw [volume_succ]
    calc
      _ ≤ (c * ((Fintype.card κ : ℝ) + k)) * (c^k * volume κ k) :=
        mul_le_mul hk ih (volume_nonneg _ _) (by positivity)
      _ = c^(k+1) * (((Fintype.card κ : ℝ) + k) * volume κ k) := by ring
      _ = _ := by rw [← volume_succ]; ring

theorem volume_exponential {x : ℝ} (hx : 0 ≤ x)
    (h : (Fintype.card ι : ℝ) ≤ (1+x) * Fintype.card κ) (k : ℕ) :
    volume ι k ≤ Real.exp ((k:ℝ)*x) * volume κ k := by
  have hx' : 1+x ≤ Real.exp x := by rw [add_comm]; exact Real.add_one_le_exp _
  apply (volume_compare (by linarith : 1 ≤ 1+x) h k).trans
  rw [Real.exp_nat_mul]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hx' k) (volume_nonneg _ _)

end
end FixedRank.Growth
