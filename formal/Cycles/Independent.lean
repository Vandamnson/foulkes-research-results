import Cycles.Approximation
import Cycles.Envelope
import Cycles.Oscillation

/-! Explicit approximation of the ordinary unit-radius character.
All inputs to the estimate concern the alphabet size and the transform
of a single uniform letter. -/
namespace FixedRank.Cycles
open Finset Conditioned Extraction
open Concentration (Letters)
noncomputable section

theorem iid_bound {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (w : ι → ℂ) (hw : ∀ v, ‖w v‖ = 1) (a : ℕ) {c K D : ℝ}
    (hs : ‖single w‖ ≤ 1 - c) (hc : c ≤ 1/2) (hd : 0 ≤ D)
    (hdw : ∀ v, ‖w v - single w‖ ≤ D)
    (ha : 4 * (a:ℝ) ≤ (Fintype.card ι:ℝ))
    (hK : 4 * (a:ℝ)^2 ≤ K * (Fintype.card ι:ℝ)) :
    ‖cChar w a‖ ≤ volume ι a * (Real.exp K * Real.exp (-((a:ℝ)*c))) ∧
    ‖err w a‖ ≤ 2 * K * D * (volume ι a * (Real.exp K * Real.exp (-((a:ℝ)*c)))) := by
  let ρ := 4 * (a:ℝ) / (Fintype.card ι:ℝ)
  let q := 1 - c + ρ
  have hM : 0 < (Fintype.card ι:ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  have hr : 0 ≤ ρ := by unfold ρ; positivity
  have hr' : ρ ≤ 1 := (div_le_one hM).mpr ha
  have hn : 4 * (a:ℝ) ≤ ρ * (Fintype.card ι:ℝ) := (div_mul_cancel₀ _ hM.ne').symm.le
  have hq : 1/2 ≤ q := by unfold q; linarith
  have hs' : ‖single w‖ + ρ ≤ q := add_le_add_left hs _
  have hk : (a:ℝ) * ρ ≤ K := geometric_scale a hM hK
  have hp : q^a ≤ Real.exp K * Real.exp (-((a:ℝ)*c)) :=
    envelope_pow a (by linarith) le_rfl hk
  have hv := mul_le_mul_of_nonneg_left hp (volume_nonneg ι a)
  constructor
  · exact (joint_bound w hw hr hr' hq hs' a hn).1.trans hv
  · refine (error_bound w hw hr hr' hq hs' hd hdw a hn).trans ?_
    have h0 : 0 ≤ K := (mul_nonneg (Nat.cast_nonneg _) hr).trans hk
    have hq0 : 0 ≤ q := by linarith
    rw [mul_assoc 2 (a:ℝ) ρ]
    exact mul_le_mul (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hk (by norm_num)) hd)
      hv (mul_nonneg (volume_nonneg ι a) (pow_nonneg hq0 _)) (by positivity)

theorem ordinary_iid {d : ℕ} (a g : ℕ) (φ : Fin (d+2) → ℝ) {δ c K : ℝ}
    (hφ : ∀ i, |φ i| ≤ δ) (hs : ‖single (letterWave g φ)‖ ≤ 1 - c) (hc : c ≤ 1/2)
    (ha : 4 * (a:ℝ) ≤ (Fintype.card (Letters d g):ℝ))
    (hK : 4 * (a:ℝ)^2 ≤ K * (Fintype.card (Letters d g):ℝ)) :
    ‖tiltedCharacter a g (fun _ => 1) φ‖ ≤
      H a g (fun _ : Fin (d+2) => 1) * (Real.exp K * Real.exp (-((a:ℝ)*c))) ∧
    ‖tiltedCharacter a g (fun _ => 1) φ -
      (H a g (fun _ : Fin (d+2) => 1) : ℂ) * single (letterWave g φ)^a‖ ≤
      4 * K * (g:ℝ) * δ * (H a g (fun _ : Fin (d+2) => 1) *
        (Real.exp K * Real.exp (-((a:ℝ)*c)))) := by
  let : Nonempty (Letters d g) := ⟨⟨fun _ => 0, by simp⟩⟩
  have hδ := (abs_nonneg _).trans (hφ 0)
  have he : H a g (fun _ : Fin (d+2) => 1) = volume (Letters d g) a :=
    Complex.ofReal_injective ((H_one_eq_cChar a g).trans (cChar_unit _ _))
  have h := iid_bound _ (norm_letterWave g φ) a hs hc
    (show 0 ≤ 2 * ((g:ℝ)*δ) by positivity)
    (oscillation _ 1 (fun v => letterWave_sub_one_le g φ v hφ)) ha hK
  rw [err, cChar_letterWave, ← he, show 2*K*(2*((g:ℝ)*δ)) = 4*K*(g:ℝ)*δ by ring] at h
  exact h

end
end FixedRank.Cycles
