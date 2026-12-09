import ScaleWeyl.Domination

namespace FixedRank.ScaleWeyl
open Tilt EdgeNormal EdgeProfile RealBox MeasureTheory
noncomputable section

theorem real_upper {L : ℝ} (hL : 0 < L) {a : ℕ} (ha : 1 ≤ a) {z t : ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (ht : 0 < t) (ht1 : t ≤ 1)
    (hJ : 1 ≤ br t (a+1)) (hk : z*br t (a+1) ≤ L) (p : Space) :
    quad a z 1 t p.2.2 p.1 p.2.1 /2 ≤ (3*(12336*L))*radius a (br t (a+1)) p := by
  let J := br t (a+1)
  have hj : 0 < J := zero_lt_one.trans_le hJ
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hd (u y w : ℝ) :
      ScaleBox.span a J u y w ^ 2 ≤ 3*(u^2+((a:ℝ)*y)^2+(J*w)^2) := by
    have h0 := sq_nonneg (|u|-|(a:ℝ)*y|)
    have h1 := sq_nonneg (|u|-|J*w|)
    have h2 := sq_nonneg (|(a:ℝ)*y|-|J*w|)
    unfold ScaleBox.span
    rw [show (a:ℝ)*|y| = |(a:ℝ)*y| by rw [abs_mul,Nat.abs_cast],
      show J*|w| = |J*w| by rw [abs_mul,abs_of_pos hj]]
    linarith only [h0,h1,h2,sq_abs u,sq_abs ((a:ℝ)*y),sq_abs (J*w)]
  refine (div_le_div_of_nonneg_right
    (ScaleBox.upper ha hz hz2 zero_lt_one le_rfl ht ht1 hJ hk p.2.2 p.1 p.2.1)
    (by norm_num : (0:ℝ) ≤ 2)).trans ?_
  calc
    _ ≤ 2*(a:ℝ)*(12336*L)*(3*(p.2.2^2+((a:ℝ)*p.1)^2+(J*p.2.1)^2))/2 :=
      div_le_div_of_nonneg_right (mul_le_mul
        (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
        (hd _ _ _) (sq_nonneg _) (by positivity)) (by norm_num)
    _ = _ := by unfold radius J; ring

theorem total_lower {K : ℝ} (hK : 0 < K) :
    ∃ B : ℝ, 0 < B ∧ ∀ a : ℕ, 8 ≤ a → ∀ z t : ℝ, 0 < z → z ≤ 1/2 → 0 < t → t ≤ 1 →
      8 ≤ br t (a+1) → 1/4 ≤ z*br t (a+1) → z*br t (a+1) ≤ K →
      B/((a:ℝ)^2*Real.sqrt a*br t (a+1)) ≤ total a z t := by
  let L := 3*(12336*K)
  have hL : 0 < L := by unfold L; positivity
  refine ⟨constant L,by unfold constant; positivity,?_⟩
  intro a ha z t hz hz2 ht ht1 hJ hzJ hk
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hj : 0 < br t (a+1) := by linarith
  have hg := ScaleWeyl.domination ha hz hz2 ht ht1 hJ hzJ
  have hf : Integrable (unsigned a z t) := by
    refine (radial_integrable ha0 hj (mul_pos (by norm_num : (0:ℝ) < 3) rate_pos)).mono' ?_ ?_
    · unfold unsigned EdgeNormal.quad CompactEdge.tri EdgeNormal.angle
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · refine ae_of_all _ fun p => ?_
      rw [Real.norm_eq_abs,abs_of_pos (show 0 < unsigned a z t p from Real.exp_pos _)]
      exact hg p
  have he : total a z t = ∫ p, unsigned a z t p := (full hf).symm
  rw [he,← radial_integral ha0 hj L]
  refine integral_mono (radial_integrable ha0 hj hL) hf fun p => ?_
  unfold radial unsigned L
  rw [Real.exp_le_exp]
  linarith only [real_upper hK (by omega : 1 ≤ a) hz hz2 ht ht1 (by linarith) hk p]

end
end FixedRank.ScaleWeyl
