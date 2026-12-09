import Weighted.Replacement
import Proxy.Majorant
import Coupling.WeylIntegral
import Conditioned.Symmetry

/-! Triangle inequality for the angularly weighted error and continuity
of the two normalized character functions on the anchored torus. -/
namespace FixedRank.Central
open Extraction Walls
noncomputable section

theorem average_add {n : ℕ} {F G : (Fin n → ℝ) → ℂ} (hF : Continuous F) (hG : Continuous G) :
    average n (fun θ => F θ + G θ) = average n F + average n G := by
  have h := average_sub hF (continuous_const.mul hG :
    Continuous (fun θ => (-1 : ℂ) * G θ))
  change average n (fun x => F x - (-1 : ℂ) * G x) =
    average n F - average n (fun x => (-1 : ℂ) * G x) at h
  rw [average_const_mul] at h
  simpa only [neg_one_mul, sub_neg_eq_add] using h

theorem weighted_triangle {d : ℕ} {F G H : (Fin (d+1) → ℝ) → ℂ}
    (hf : Continuous F) (hg : Continuous G) (hh : Continuous H) :
    Weighted.weighted d (fun θ => F θ - H θ) ≤
      Weighted.weighted d (fun θ => F θ - G θ) +
      Weighted.weighted d (fun θ => G θ - H θ) := by
  let A (θ : Fin (d+1) → ℝ) := angularProduct (Fin.cons 0 θ : Fin (d+2) → ℝ)^2
  let X (θ : Fin (d+1) → ℝ) := ‖F θ - G θ‖ * A θ
  let Y (θ : Fin (d+1) → ℝ) := ‖G θ - H θ‖ * A θ
  have hA (θ) : 0 ≤ A θ := sq_nonneg _
  have ca : Continuous A := by
    have h : Continuous (fun φ : Fin (d+2) → ℝ => angularProduct φ ^ 2) := by
      unfold angularProduct
      fun_prop
    exact h.comp Conditioned.continuous_anchor
  have cx : Continuous X := (hf.sub hg).norm.mul ca
  have cy : Continuous Y := (hg.sub hh).norm.mul ca
  have maj : ‖average (d+1) (fun θ => ((‖F θ - H θ‖ * A θ : ℝ) : ℂ))‖ ≤
      (average (d+1) (fun θ => ((X θ + Y θ : ℝ) : ℂ))).re := by
    apply Proxy.average_majorant _ (fun θ => X θ + Y θ) (cx.add cy)
    intro θ _
    rw [Complex.norm_of_nonneg (mul_nonneg (norm_nonneg _) (hA θ))]
    dsimp only [X, Y]
    rw [← add_mul]
    exact mul_le_mul_of_nonneg_right (norm_sub_le_norm_sub_add_norm_sub _ _ _) (hA θ)
  have cx' : Continuous (fun θ => (X θ : ℂ)) := Complex.continuous_ofReal.comp cx
  have cy' : Continuous (fun θ => (Y θ : ℂ)) := Complex.continuous_ofReal.comp cy
  change ‖average (d+1) (fun θ => ((‖F θ - H θ‖ * A θ : ℝ) : ℂ))‖ ≤
    ‖average (d+1) (fun θ => (X θ : ℂ))‖ + ‖average (d+1) (fun θ => (Y θ : ℂ))‖
  refine maj.trans ((Complex.re_le_norm _).trans ?_)
  simp only [Complex.ofReal_add]
  rw [average_add cx' cy']
  exact norm_add_le _ _

private theorem continuous_phase {n : ℕ} (p : Fin n → ℕ) :
    Continuous (fun θ : Fin n → ℝ => phase θ p) := by
  unfold phase
  fun_prop

theorem continuous_actual (d a g : ℕ) : Continuous (Decay.actual (d := d) a g) := by
  unfold Decay.actual
  apply Continuous.div_const
  unfold tiltedCharacter
  refine continuous_finsetSum _ fun s _ => continuous_const.mul ?_
  exact (continuous_phase (fullSum s)).comp Conditioned.continuous_anchor

theorem continuous_independent (d a g : ℕ) : Continuous (Decay.independent (d := d) a g) := by
  unfold Decay.independent Cycles.single
  apply Continuous.pow
  apply Continuous.div_const
  refine continuous_finsetSum _ fun v _ => ?_
  exact (continuous_phase (expandLetter v)).comp Conditioned.continuous_anchor

end
end FixedRank.Central
