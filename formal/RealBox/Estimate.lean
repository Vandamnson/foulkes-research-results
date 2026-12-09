import RealBox.Gaussian
import EdgeProfile.Uniform

/-! Quantitative comparison between the compact box and full real space. -/
namespace FixedRank.RealBox
open MeasureTheory EdgeError EdgeProfile
noncomputable section

theorem total_lower {ε ρ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ B : ℝ, 0 < B ∧ ∀ a : ℕ, 2 ≤ a → ∀ z t : ℝ, 0 < z → z ≤ ρ → 0 < t → t ≤ ρ →
      ε ≤ z*t → B/((a:ℝ)^2 * Real.sqrt a) ≤ total a z t := by
  obtain ⟨K,hK,h⟩ := upper hr hr1
  refine ⟨constant K,by unfold constant; positivity,?_⟩
  intro a ha z t hz hzr ht htr hzt
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hg := domination ha hz (hzr.trans_lt hr1) ht (htr.trans hr1.le) hε hzt
  have hf : Integrable (unsigned a z t) := by
    refine (gaussian_integrable ha0 (by positivity : 0 < 3*(ε^2/3000))).mono' ?_ ?_
    · unfold unsigned EdgeNormal.quad CompactEdge.tri EdgeNormal.angle
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · refine ae_of_all _ fun p => ?_
      rw [Real.norm_eq_abs,abs_of_pos (show 0 < unsigned a z t p from Real.exp_pos _)]
      exact hg p
  have he : total a z t = ∫ p, unsigned a z t p := (full hf).symm
  rw [he,← gaussian_integral ha0 K]
  refine integral_mono (gaussian_integrable ha0 hK) hf fun p => ?_
  unfold gaussian unsigned
  rw [Real.exp_le_exp]
  linarith only [h a (by omega) z t hz hzr ht.le htr p]

theorem tail {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ a : ℕ, 2 ≤ a → ∀ z t L : ℝ, 0 < z → z < 1 → 0 < t → t ≤ 1 →
      ε ≤ z*t → 0 ≤ L → |model a z t L - box a z t L| ≤
        C*L / ((a:ℝ)^6 * Real.sqrt a) := by
  let c := ε^2/3000
  have hc : 0 < c := by unfold c; positivity
  let D := (1+1/c)^2
  have hD : 0 < D := by unfold D; positivity
  refine ⟨D*constant c,by unfold constant; positivity,?_⟩
  intro a ha z t L hz hz1 ht ht1 hzt hl
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have ha1 : 1 ≤ (a:ℝ) := by exact_mod_cast (show 1 ≤ a by omega)
  let F := signed a z t L
  let G := gaussian a c
  have hG : Integrable G := gaussian_integrable ha0 hc
  have he (p : Space) : |F p| * (a:ℝ)^3 * (1+energy a p) ≤ L*D * G p :=
    signed_le ha hz hz1 ht ht1 hε hzt hl p
  have hf : Integrable F := by
    refine (hG.const_mul (L*D/(a:ℝ)^3)).mono' ?_ ?_
    · unfold F signed density EdgeNormal.quad CompactEdge.tri EdgeNormal.angle
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · refine ae_of_all _ fun p => ?_
      rw [Real.norm_eq_abs,div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
      exact (le_mul_of_one_le_right (by positivity)
        (le_add_of_nonneg_right (energy_nonneg ha0.le p))).trans (he p)
  have hb (p : Space) (hp : p ∉ cube) : |F p| ≤ L*D/(a:ℝ)^4 * G p := by
    rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity),pow_succ _ 3,← mul_assoc]
    exact (mul_le_mul_of_nonneg_left ((outside_energy ha1 hp).trans
      (le_add_of_nonneg_left zero_le_one)) (by positivity)).trans (he p)
  have hi := outside hf (hG.const_mul (L*D/(a:ℝ)^4))
    (fun p => mul_nonneg (by positivity) (Real.exp_pos _).le) hb
  refine hi.trans_eq ?_
  unfold G
  rw [integral_const_mul,gaussian_integral ha0 c]
  ring

end
end FixedRank.RealBox
