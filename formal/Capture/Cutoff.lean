import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Keep the order of choices in the exponential comparison explicit.
The source tail constants and gain rate precede the cutoff. Every
polynomial loss and its multiplicative constant can be chosen after it. -/
namespace FixedRank.BulkCheck
open Filter Real
open scoped Topology

theorem choose_cutoff {c δ : ℝ} (hc : 0 < c) (hδ : 0 < δ) (C : ℝ) :
    ∀ᶠ B : ℕ in atTop, ∀ M : ℝ, 0 < M → ∀ k : ℕ, ∀ᶠ a : ℕ in atTop,
      M * (a:ℝ)^k * exp (C * exp (-(δ * B)) * a) ≤ exp (c * a) := by
  have hn : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hz : Tendsto (fun B : ℕ => C * exp (-(δ * B))) atTop (𝓝 0) := by
    simpa only [Function.comp_def,mul_zero] using
      (tendsto_exp_neg_atTop_nhds_zero.comp (hn.const_mul_atTop hδ)).const_mul C
  filter_upwards [hz.eventually (gt_mem_nhds hc)] with B hB
  intro M hM k
  have hgap : 0 < c - C * exp (-(δ * B)) := sub_pos.mpr hB
  have he := (isLittleO_pow_exp_pos_mul_atTop k hgap).def (one_div_pos.mpr hM)
  filter_upwards [hn.eventually he] with a ha
  simp only [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (Nat.cast_nonneg a : (0:ℝ) ≤ _) k),
    abs_of_pos (exp_pos _)] at ha
  rw [div_mul_eq_mul_div,one_mul] at ha
  have h := (le_div_iff₀ hM).mp ha
  rw [mul_comm _ M] at h
  refine (mul_le_mul_of_nonneg_right h (exp_pos _).le).trans_eq ?_
  rw [← exp_add,sub_mul,sub_add_cancel]

end FixedRank.BulkCheck
