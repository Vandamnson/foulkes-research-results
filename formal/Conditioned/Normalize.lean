import Extraction.Rare
import Extraction.Factor

namespace FixedRank.Conditioned
noncomputable section

theorem geometric_factor (p : ℝ) (hp : p < 1) (v : ℂ) :
    Extraction.rarePhi (p / (1 - p)) v = ((1 - p : ℝ) : ℂ) * (1 - (p : ℂ) * v)⁻¹ := by
  have h : ((1 - p : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (sub_pos.mpr hp).ne'
  have key : (1 : ℂ) - ((p / (1 - p) : ℝ) : ℂ) * (v - 1)
      = (1 - (p : ℂ) * v) / ((1 - p : ℝ) : ℂ) := by
    rw [eq_div_iff h, Complex.ofReal_div]
    calc (1 - (p : ℂ) / ((1 - p : ℝ) : ℂ) * (v - 1)) * ((1 - p : ℝ) : ℂ)
        = ((1 - p : ℝ) : ℂ)
            - (p : ℂ) * (v - 1) * (((1 - p : ℝ) : ℂ)⁻¹ * ((1 - p : ℝ) : ℂ)) := by ring
      _ = 1 - (p : ℂ) * v := by
        rw [inv_mul_cancel₀ h, mul_one]
        push_cast
        ring
  unfold Extraction.rarePhi Extraction.rareU
  rw [one_div, key, inv_div, div_eq_mul_inv]

theorem phase_norm {n : ℕ} (θ : Fin n → ℝ) (a : Fin n → ℕ) :
    ‖Extraction.phase θ a‖ = 1 := by
  unfold Extraction.phase
  rw [norm_prod]
  refine Finset.prod_eq_one (fun i _ => ?_)
  rw [norm_pow, Complex.norm_exp_I_mul_ofReal, one_pow]

theorem phase_zero {n : ℕ} (a : Fin n → ℕ) : Extraction.phase 0 a = 1 := by
  simp [Extraction.phase]

theorem basis_bounds {d g : ℕ} (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (v : Concentration.Letters d g) :
    0 < Extraction.basisWeight x v ∧ Extraction.basisWeight x v ≤ 1 := by
  unfold Extraction.basisWeight
  refine ⟨Extraction.mon_pos x _ (fun i => (hx i).1), ?_⟩
  unfold Extraction.mon
  exact Finset.prod_le_one₀ (fun i _ => pow_nonneg (hx i).1.le _)
    (fun i _ => pow_le_one₀ (hx i).1.le (hx i).2)

end

end FixedRank.Conditioned

