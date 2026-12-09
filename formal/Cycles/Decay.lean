import Cycles.Step

/-! A simultaneous majorant for the full character and the transform
with a specified marked letter. The small parameter is proportional
to the count divided by the alphabet size. -/
namespace FixedRank.Cycles
open Finset Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

theorem cast_step (k : ℕ) (x : ℂ) :
    ‖((k : ℂ)+1) * x‖ = ((k : ℝ)+1) * ‖x‖ := by
  rw [norm_mul, ← Complex.ofReal_natCast, ← Complex.ofReal_one, ← Complex.ofReal_add,
    Complex.norm_of_nonneg (by positivity)]

theorem joint_bound (w : ι → ℂ) (hw : ∀ v, ‖w v‖ = 1) {ρ q : ℝ}
    (hr : 0 ≤ ρ) (hr' : ρ ≤ 1) (hq : 1/2 ≤ q) (hs : ‖single w‖ + ρ ≤ q)
    (a : ℕ) (ha : 4 * (a : ℝ) ≤ ρ * (Fintype.card ι : ℝ)) :
    ‖cChar w a‖ ≤ volume ι a * q^a ∧
      ∀ v, ‖marked w a v‖ ≤ ρ * (volume ι a * q^a) := by
  have hq0 : 0 ≤ q := by linarith
  induction a with
  | zero =>
    simp only [cChar_zero, norm_one, volume_zero, pow_zero, mul_one, marked_zero, norm_zero]
    exact ⟨le_rfl, fun _ => hr⟩
  | succ k ih =>
    rw [Nat.cast_succ] at ha
    obtain ⟨hc, hm⟩ := ih (by linarith)
    let M := (Fintype.card ι : ℝ)
    let V := volume ι k * q^k
    have hV : 0 ≤ V := mul_nonneg (volume_nonneg ι k) (pow_nonneg hq0 k)
    have hM : 0 ≤ M := Nat.cast_nonneg _
    have hvol : M * V * q ≤ ((k:ℝ)+1) * (volume ι (k+1) * q^(k+1)) := by
      rw [← mul_assoc ((k:ℝ)+1), pow_succ]
      refine le_trans (le_of_eq (show M * V * q = M * volume ι k * (q^k*q) by unfold V; ring)) ?_
      exact mul_le_mul_of_nonneg_right (volume_lower ι k)
        (mul_nonneg (pow_nonneg hq0 k) hq0)
    have hk : 0 < (k:ℝ)+1 := by positivity
    constructor
    · apply (mul_le_mul_iff_right₀ hk).mp
      rw [← cast_step, character_step w k 0, mul_zero, add_zero]
      refine (norm_add_le _ _).trans ?_
      rw [norm_mul, norm_mul, Complex.norm_natCast]
      have he := residual_le w k 0 zero_le_one (fun v => by rw [sub_zero, hw]) hm
      calc
        _ ≤ M * ‖single w‖ * V + M * (1 * (ρ * V)) :=
          add_le_add (mul_le_mul_of_nonneg_left hc (mul_nonneg hM (norm_nonneg _))) he
        _ = M * V * (‖single w‖ + ρ) := by ring
        _ ≤ M * V * q := mul_le_mul_of_nonneg_left hs (mul_nonneg hM hV)
        _ ≤ _ := hvol
    · intro v
      rw [marked_succ, norm_mul, hw, one_mul]
      have hcoef : ((k:ℝ)+1) * (1+ρ) ≤ ρ * M * q := by
        change 4 * ((k:ℝ)+1) ≤ ρ * M at ha
        calc
          _ ≤ ((k:ℝ)+1) * 2 := mul_le_mul_of_nonneg_left (by linarith) hk.le
          _ ≤ ρ * M * (1/2) := by linarith
          _ ≤ _ := mul_le_mul_of_nonneg_left hq (mul_nonneg hr hM)
      apply (mul_le_mul_iff_right₀ hk).mp
      calc
        _ ≤ ((k:ℝ)+1) * (V + ρ * V) :=
          mul_le_mul_of_nonneg_left ((norm_add_le _ _).trans (add_le_add hc (hm v))) hk.le
        _ = ((k:ℝ)+1) * (1+ρ) * V := by ring
        _ ≤ ρ * M * q * V := mul_le_mul_of_nonneg_right hcoef hV
        _ = ρ * (M * V * q) := by ring
        _ ≤ ρ * (((k:ℝ)+1) * (volume ι (k+1) * q^(k+1))) := mul_le_mul_of_nonneg_left hvol hr
        _ = _ := by ring

end
end FixedRank.Cycles
