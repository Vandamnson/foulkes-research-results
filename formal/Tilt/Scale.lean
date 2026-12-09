import Tilt.Brackets
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith

/-! Bounds for the finite geometric sum on the tilted scale. -/
namespace FixedRank.Tilt
open Finset

theorem br_lower {ρ : ℝ} (hρ : 0 < ρ) (hu : ρ ≤ 1) (n : ℕ) :
    (n : ℝ) * ρ ^ n ≤ br ρ n := by
  calc
    (n : ℝ) * ρ ^ n = ∑ _i ∈ range n, ρ ^ n := by
      rw [sum_const, card_range, nsmul_eq_mul]
    _ ≤ br ρ n := sum_le_sum fun _ hi =>
      pow_le_pow_of_le_one hρ.le hu (mem_range.mp hi).le

private theorem theta_tail {q θ : ℝ} (hq : 0 ≤ q) (hs : (θ + 1) * q ≤ 1) (b : ℕ) :
    θ * (br q (b + 1) - 1) + q ^ b ≤ 1 := by
  induction b with
  | zero => simp [br]
  | succ b ih =>
    have he : br q (b + 1 + 1) = br q (b + 1) + q ^ (b + 1) := by
      unfold br
      rw [sum_range_succ]
    rw [he, pow_succ q b]
    linarith only [ih, mul_le_mul_of_nonneg_right hs (pow_nonneg hq b)]

theorem br_upper {θ : ℝ} {L b : ℕ} (ht : 0 ≤ θ) (hL : 2 ≤ L)
    (hcut : b = L ∨ 1 ≤ θ * ((L : ℝ) + 1)) :
    br (Real.exp (-θ)) (b + 1) ≤ 3 * (L : ℝ) := by
  let q := Real.exp (-θ)
  have hq : 0 < q := Real.exp_pos _
  have hu : q ≤ 1 := Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht)
  have hLr : (2 : ℝ) ≤ L := by exact_mod_cast hL
  change br q (b + 1) ≤ _
  rcases hcut with heq | hc
  · subst b
    calc
      br q (L + 1) ≤ ∑ _i ∈ range (L + 1), (1 : ℝ) :=
        sum_le_sum fun _ _ => pow_le_one₀ hq.le hu
      _ = (L : ℝ) + 1 := by simp
      _ ≤ 3 * (L : ℝ) := by linarith
  · have hs : (θ + 1) * q ≤ 1 := by
      calc
        _ ≤ Real.exp θ * q := mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) hq.le
        _ = 1 := by dsimp [q]; rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have he := theta_tail hq.le hs b
    have hb : θ * (br q (b + 1) - 1) ≤ 1 :=
      (le_add_of_nonneg_right (pow_nonneg hq.le b)).trans he
    have hp : 0 < θ := by
      by_contra! hz
      have heq := le_antisymm hz ht
      rw [heq, zero_mul] at hc
      exact (not_le_of_gt zero_lt_one) hc
    have hbound := (mul_le_mul_iff_right₀ hp).mp (hb.trans hc)
    linarith

end FixedRank.Tilt
