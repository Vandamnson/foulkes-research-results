import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Fourier transform for one draw from a uniform finite alphabet. -/
namespace FixedRank.Cycles
open Finset
noncomputable section
variable {ι : Type*} [Fintype ι]

def single (w : ι → ℂ) : ℂ := (∑ v, w v) / (Fintype.card ι : ℂ)

theorem sum_single [Nonempty ι] (w : ι → ℂ) :
    ∑ v, w v = (Fintype.card ι : ℂ) * single w := by
  rw [single, mul_div_cancel₀ _ (Nat.cast_ne_zero.mpr Fintype.card_pos.ne')]

theorem norm_single_le [Nonempty ι] (w : ι → ℂ) {b : ℝ} (hw : ∀ v, ‖w v‖ ≤ b) :
    ‖single w‖ ≤ b := by
  have hm : (0:ℝ) < Fintype.card ι := Nat.cast_pos.mpr Fintype.card_pos
  rw [single, norm_div, Complex.norm_natCast, div_le_iff₀ hm, mul_comm b]
  refine (norm_sum_le _ _).trans ?_
  simpa only [sum_const, card_univ, nsmul_eq_mul] using
    sum_le_sum (s := univ) (fun i _ => hw i)

theorem single_sub_const [Nonempty ι] (w : ι → ℂ) (z : ℂ) :
    single w - z = single (fun v => w v - z) := by
  have hn : (Fintype.card ι : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  rw [single, single, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul,
    sub_div, mul_div_cancel_left₀ _ hn]

theorem oscillation [Nonempty ι] (w : ι → ℂ) (z : ℂ) {b : ℝ} (hw : ∀ v, ‖w v - z‖ ≤ b)
    (v : ι) : ‖w v - single w‖ ≤ 2*b := by
  have h : ‖single w - z‖ ≤ b := by rw [single_sub_const]; exact norm_single_le _ hw
  calc
    _ ≤ ‖w v - z‖ + ‖z - single w‖ := norm_sub_le_norm_sub_add_norm_sub _ _ _
    _ ≤ b + b := add_le_add (hw v) (by rw [norm_sub_rev]; exact h)
    _ = _ := (two_mul b).symm

end
end FixedRank.Cycles
