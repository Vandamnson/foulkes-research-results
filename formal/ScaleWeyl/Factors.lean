import ScaleWeyl.Coordinates
import EdgeOrdinary.Average

namespace FixedRank.ScaleWeyl
open ScaleBox EdgeWall Conditioned
noncomputable section

theorem base_pos {q t J κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (hJ : 0 < J) (hk : 0 < κ) (hsep : κ ≤ (q-t)*J) : 0 < base q t := by
  have htq := sub_pos.mp (pos_of_mul_pos_left (hk.trans_le hsep) hJ.le)
  exact mul_pos (sub_pos.mpr (htq.trans_le hq1)) (sub_pos.mpr ((div_lt_one hq).mpr htq))

theorem transverse {a : ℕ} {q t J κ η : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t)
    (hJ : 0 < J) (hJa : J ≤ 2*a) (hk : 0 < κ) (hsep : κ ≤ (q-t)*J)
    (hη : 0 < η) (hη1 : η ≤ 1) (hs : 6 ≤ η*κ*Real.sqrt a) (ψ : Fin 3 → ℝ) :
    let P := polynomial a J ψ
    let T := factor q t (ψ 1) (ψ 2)
    ‖T‖ ≤ 4*base q t*P^2 ∧ ‖T-(base q t:ℂ)‖ ≤ 3*η*base q t*P^2 := by
  have hb := base_pos hq hq1 hJ hk hsep
  have htq := (sub_pos.mp (pos_of_mul_pos_left (hk.trans_le hsep) hJ.le)).le
  obtain ⟨hd,hu⟩ := relative hq hq1 ht htq hJ hk hsep (ψ 1) (ψ 2)
  let P := polynomial a J ψ
  let d := J*(|ψ 1|+|ψ 2|)/κ
  have hp : 1 ≤ P := (coords hJ.le ψ).1
  have hp0 := zero_lt_one.trans_le hp
  have hd0 : 0 ≤ d := by unfold d; positivity
  have he : d ≤ η*P := tilt_error hJ.le hJa hk hs ψ
  have he' := he.trans (mul_le_of_le_one_left hp0.le hη1)
  refine ⟨hu.trans ?_,hd.trans ?_⟩
  · refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity : 0 ≤ 1+d)
      (by linarith only [hp,he'] : 1+d ≤ 2*P) 2) hb.le).trans_eq ?_
    unfold P
    ring
  · refine (mul_le_mul_of_nonneg_left (mul_le_mul he
      (show 2+d ≤ 3*P by linarith only [hp,he']) (by positivity) (by positivity)) hb.le).trans_eq ?_
    unfold P
    ring

theorem at_one (t y w : ℝ) :
    factor 1 t y w = EdgeWall.transverse t y w ∧ base 1 t = (1-t)^2 := by
  have hdiv : (t:ℂ)*wave w/wave y = (t:ℂ)*wave (w-y) := by
    rw [mul_div_assoc,wave,wave,wave,← Complex.exp_sub]
    push_cast
    rw [mul_sub]
  rw [factor,EdgeWall.transverse,base,div_one,hdiv,pow_two]
  exact ⟨rfl,rfl⟩

theorem ordinary_root {a : ℕ} {J q η : ℝ} (hJ : 0 ≤ J) (hq : 0 < q) (hq1 : q ≤ 1)
    (hη : 0 < η) (hη1 : η ≤ 1) (hs : 3 ≤ η*(1-q)*(a*Real.sqrt a)) (ψ : Fin 3 → ℝ) :
    let P := polynomial a J ψ
    let R := 1-(q:ℂ)*wave (ψ 1)
    let S := ((1-q:ℝ):ℂ)
    ‖R‖ ≤ 2*(1-q)*P ∧ ‖S‖ ≤ (1-q)*P ∧ ‖R-S‖ ≤ η*(1-q)*P := by
  have hq0 := sub_nonneg.mpr hq1
  obtain ⟨hp,_,hc⟩ := coords (a:=a) hJ ψ
  have hp0 := zero_le_one.trans hp
  have hS : ‖((1-q:ℝ):ℂ)‖ ≤ (1-q)*polynomial a J ψ := by
    rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hq0]
    exact le_mul_of_one_le_right hq0 hp
  have hd : ‖1-(q:ℂ)*wave (ψ 1)-((1-q:ℝ):ℂ)‖ ≤ η*(1-q)*polynomial a J ψ := by
    rw [Complex.ofReal_sub,Complex.ofReal_one]
    refine (EdgeTransfer.root_bound hq.le hq1 (ψ 1)).2.trans ?_
    have ha : 0 < (a:ℝ)*Real.sqrt a :=
      pos_of_mul_pos_right (by linarith only [hs] : 0 < η*(1-q)*(a*Real.sqrt a)) (by positivity)
    apply le_of_mul_le_mul_left _ ha
    unfold span at hc
    linarith only [hc,mul_le_mul_of_nonneg_right hs hp0,show
      0 ≤ Real.sqrt a*(|ψ 0|+J*|ψ 2|) by positivity]
  refine ⟨?_,hS,hd⟩
  have h := norm_add_le (1-(q:ℂ)*wave (ψ 1)-((1-q:ℝ):ℂ)) ((1-q:ℝ):ℂ)
  rw [sub_add_cancel] at h
  linarith only [h,hS,hd,mul_le_mul_of_nonneg_right hη1 (mul_nonneg hq0 hp0)]

end
end FixedRank.ScaleWeyl
