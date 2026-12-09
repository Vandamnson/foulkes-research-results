import Conditioned.Integral
import Extraction.AverageBounds
import Extraction.Comparison

/-! Bound the source by one using the count marginal and the
ordinary character. No Weyl-factor estimate or source calibration is needed. -/
namespace FixedRank.TiltBridge
open Conditioned Extraction Finset
noncomputable section
variable {d a b : ℕ}

theorem count_mass_le (a b : ℕ) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    countMass a b z x ≤ 1 := by
  unfold countMass countSlice
  refine (Complex.re_le_norm _).trans (mean_norm_le _ fun t => ?_)
  rw [norm_mul,countWave,Complex.norm_exp]
  have he : (-(a:ℂ)*Complex.I*(t:ℂ)).re = 0 := by simp
  rw [he,Real.exp_zero,mul_one,joint,norm_prod]
  refine prod_le_one₀ (fun _ _ => norm_nonneg _) fun v _ => ?_
  obtain ⟨hp,hp1⟩ := weightParam_bounds hz hz1 hx v
  refine rarePhi_norm_le_one (div_nonneg hp.le (sub_nonneg.mpr hp1.le)) ?_
  rw [norm_mul,wave_norm,phase_norm,one_mul]

theorem source_le {l : Shape (d+1)} (hl : IsShape a b l) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    (integral a b l z x).re ≤ 1 := by
  have h := (normalized_joint hl hz hz1 hx).trans_le
    (density_bounds hl x (fun i => (hx i).1)).2
  exact ((div_le_one (count_mass_pos a b hz hz1 hx)).mp h).trans (count_mass_le a b hz hz1 hx)

end
end FixedRank.TiltBridge
