import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset

namespace FixedRank.BinaryTilt

theorem truncate (f : ℕ → ℝ) (M : ℝ) (hM : 0 ≤ M) (hf : ∀ i, f i ≤ M) (n j : ℕ) :
    (∑ i ∈ Finset.range n, f i) ≤ (∑ i ∈ Finset.range (n - j), f i) + (j : ℝ) * M := by
  induction j with
  | zero => simp
  | succ j ih =>
    have key : (∑ i ∈ Finset.range (n - j), f i)
        ≤ (∑ i ∈ Finset.range (n - (j + 1)), f i) + M := by
      rcases Nat.eq_zero_or_pos (n - j) with h | h
      · have h' : n - (j + 1) = 0 := by omega
        rw [h, h']
        simp [hM]
      · have h' : n - j = n - (j + 1) + 1 := by omega
        rw [h', Finset.sum_range_succ]
        linarith [hf (n - (j + 1))]
    have hc : ((j + 1 : ℕ) : ℝ) * M = (j : ℝ) * M + M := by push_cast; ring
    rw [hc]
    linarith

theorem budget (t : ℝ) (h0 : 0 ≤ t) (h1 : t < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ n : ℕ, (∑ j ∈ Finset.range n, (j : ℝ) * t ^ j) ≤ K := by
  have hn : ‖t‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg h0]; exact h1
  have hs : Summable (fun j : ℕ => (j : ℝ) * t ^ j) := by
    simpa only [pow_one] using summable_pow_mul_geometric_of_norm_lt_one 1 hn
  have hnn : ∀ j : ℕ, 0 ≤ (j : ℝ) * t ^ j :=
    fun j => mul_nonneg (by positivity) (pow_nonneg h0 j)
  refine ⟨(∑' j : ℕ, (j : ℝ) * t ^ j) + 1, ?_, fun n => ?_⟩
  · have : 0 ≤ ∑' j : ℕ, (j : ℝ) * t ^ j := tsum_nonneg hnn
    linarith
  · have := hs.sum_le_tsum (Finset.range n) (fun j _ => hnn j)
    linarith

end FixedRank.BinaryTilt
