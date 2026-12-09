import ScaleWeyl.Domination

namespace FixedRank.ScaleWeyl
open RealBox EdgeProfile EdgeError MeasureTheory Tilt
noncomputable section

theorem tail :
    ∃ C : ℝ, 0 < C ∧ ∀ a : ℕ, 8 ≤ a → ∀ z t L : ℝ, 0 < z → z ≤ 1/2 → 0 < t → t ≤ 1 →
      8 ≤ br t (a+1) → 1/4 ≤ z*br t (a+1) → 0 ≤ L → |model a z t L - box a z t L| ≤
        C*L / ((a:ℝ)^6 * Real.sqrt a*br t (a+1)) := by
  let c := rate
  have hc : 0 < c := rate_pos
  let D := (1+1/c)^2
  have hD : 0 < D := by unfold D; positivity
  refine ⟨D*constant c,by unfold constant; positivity,?_⟩
  intro a ha z t L hz hz2 ht ht1 hJ hzJ hl
  let J := br t (a+1)
  have hj : 0 < J := by unfold J; linarith
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have ha1 : 1 ≤ (a:ℝ) := by exact_mod_cast (show 1 ≤ a by omega)
  let F := signed a z t L
  let G := radial a J c
  have hG : Integrable G := radial_integrable ha0 hj hc
  have he (p : Space) : |F p| * (a:ℝ)^3 * (1+radius a J p) ≤ L*D * G p :=
    ScaleWeyl.signed_le ha hz hz2 ht ht1 hJ hzJ hl p
  have hf : Integrable F := by
    refine (hG.const_mul (L*D/(a:ℝ)^3)).mono' ?_ ?_
    · unfold F signed density EdgeNormal.quad CompactEdge.tri EdgeNormal.angle
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · refine ae_of_all _ fun p => ?_
      rw [Real.norm_eq_abs,div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
      exact (le_mul_of_one_le_right (by positivity)
        (le_add_of_nonneg_right (radius_nonneg J ha0.le p))).trans (he p)
  have hb (p : Space) (hp : p ∉ cube) : |F p| ≤ L*D/(a:ℝ)^4 * G p := by
    rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity),pow_succ _ 3,← mul_assoc]
    exact (mul_le_mul_of_nonneg_left ((exterior ha1 (show 1 ≤ J by unfold J; linarith) hp).trans
      (le_add_of_nonneg_left zero_le_one)) (by positivity)).trans (he p)
  have hi := outside hf (hG.const_mul (L*D/(a:ℝ)^4))
    (fun p => mul_nonneg (by positivity) (Real.exp_pos _).le) hb
  refine hi.trans_eq ?_
  unfold G
  rw [integral_const_mul,radial_integral ha0 hj c]
  unfold J
  ring

end
end FixedRank.ScaleWeyl
