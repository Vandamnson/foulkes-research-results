import Cycles.Decay

/-! Approximation by the transform of independent letters. The error
inherits the same exponential envelope as the unmarked transform.
In addition, it is proportional to the oscillation of one letter. -/
namespace FixedRank.Cycles
open Finset Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

theorem error_bound (w : ι → ℂ) (hw : ∀ v, ‖w v‖ = 1) {ρ q D : ℝ}
    (hr : 0 ≤ ρ) (hr' : ρ ≤ 1) (hq : 1/2 ≤ q) (hs : ‖single w‖ + ρ ≤ q)
    (hd : 0 ≤ D) (hdw : ∀ v, ‖w v - single w‖ ≤ D)
    (a : ℕ) (ha : 4 * (a : ℝ) ≤ ρ * (Fintype.card ι : ℝ)) :
    ‖err w a‖ ≤ 2 * (a:ℝ) * ρ * D * (volume ι a * q^a) := by
  have hq0 : 0 ≤ q := by linarith
  induction a with
  | zero => simp [err, cChar_zero, volume_zero]
  | succ k ih =>
    rw [Nat.cast_succ] at ha ⊢
    have hk' : 4 * (k:ℝ) ≤ ρ * (Fintype.card ι : ℝ) := by linarith
    have hm := (joint_bound w hw hr hr' hq hs k hk').2
    have he := residual_le w k (single w) hd hdw hm
    let M := (Fintype.card ι : ℝ)
    let V := volume ι k * q^k
    have hV : 0 ≤ V := mul_nonneg (volume_nonneg ι k) (pow_nonneg hq0 k)
    have hM : 0 ≤ M := Nat.cast_nonneg _
    have hk : 0 < (k:ℝ)+1 := by positivity
    have hA : ‖((Fintype.card ι : ℂ) + k) * single w‖ ≤ (M+k) * q := by
      rw [norm_mul, ← Complex.ofReal_natCast, ← Complex.ofReal_natCast,
        ← Complex.ofReal_add, Complex.norm_of_nonneg (by positivity)]
      exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    have hB : M ≤ 2 * (M + k) * q := by
      have h := mul_le_mul_of_nonneg_left hq (show 0 ≤ 2 * (M + k) by positivity)
      linarith
    apply (mul_le_mul_iff_right₀ hk).mp
    rw [← cast_step, err_step]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul]
    calc
      _ ≤ (M+k)*q * (2*(k:ℝ)*ρ*D*V) + M * (D * (ρ * V)) :=
        add_le_add (mul_le_mul hA (ih hk') (norm_nonneg _) (by positivity)) he
      _ ≤ (M+k)*q * (2*(k:ℝ)*ρ*D*V) + 2*(M+k)*q * (D * (ρ * V)) :=
        add_le_add le_rfl (mul_le_mul_of_nonneg_right hB (by positivity))
      _ = 2*((k:ℝ)+1)*ρ*D * (((Fintype.card ι:ℝ)+k) * volume ι k) * q^(k+1) := by
        unfold M V
        rw [pow_succ]
        ring
      _ = _ := by rw [← volume_succ]; ring

end
end FixedRank.Cycles
