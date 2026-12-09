import EdgeProfile.Split

/-! Upper bound for the contrast and a lower bound on the relative
signed mass when the squared shifted gap is at most D times the cubed degree. -/
namespace FixedRank.EdgeProfile
open EdgeNormal

theorem contrast_upper {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ a : ℕ, 1 ≤ a → ∀ z t : ℝ, 0 < z → z ≤ ρ → 0 ≤ t → t ≤ ρ →
      contrast a z t/2 ≤ K*(a:ℝ)^3 := by
  obtain ⟨K,hK,h⟩ := EdgeWall.upper hr hr1
  refine ⟨4*K,by positivity,?_⟩
  intro a ha z t hz hzr ht htr
  have ha' : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hd : distance a (-(a:ℝ)/2) 1 (1/2) ≤ 2*(a:ℝ) := by
    unfold distance
    rw [abs_div,abs_neg,abs_of_nonneg (Nat.cast_nonneg _),abs_two,abs_one,
      abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
    linarith
  have h0 : 0 ≤ distance a (-(a:ℝ)/2) 1 (1/2) := by unfold distance; positivity
  refine (div_le_div_of_nonneg_right
    (h a z 1 t (-(a:ℝ)/2) 1 (1/2) hz hzr zero_lt_one le_rfl ht htr)
    (by norm_num : (0:ℝ) ≤ 2)).trans ?_
  calc
    _ ≤ (2*(a:ℝ))*K*(2*(a:ℝ))^2/2 :=
      div_le_div_of_nonneg_right (mul_le_mul
        (mul_le_mul_of_nonneg_right (by linarith) hK.le)
        (pow_le_pow_left₀ h0 hd 2) (sq_nonneg _) (by positivity)) (by norm_num)
    _ = _ := by ring

theorem relative {A L c K b D : ℝ} (hA : 0 < A) (hL : 1 ≤ L)
    (hc : 0 < c) (hK : 0 < K) (hb : c*A ≤ b) (hb' : b ≤ K*A)
    (hD : L^2 ≤ D*A) :
    Real.exp (-(D/(4*c))) / (4*K) * (L/A) ≤
      Real.exp (-(L+1)^2/(16*b)) * (L/(4*b)) := by
  have hb0 := lt_of_lt_of_le (mul_pos hc hA) hb
  have hL0 : 0 ≤ L := by linarith
  have hD0 : 0 ≤ D := nonneg_of_mul_nonneg_left ((sq_nonneg L).trans hD) hA
  have he : (L+1)^2/(16*b) ≤ D/(4*c) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have hx : (L+1)^2 ≤ 4*(D*A) := by
      nlinarith only [hD, sq_nonneg (L-1), hL]
    linarith only [mul_le_mul_of_nonneg_right hx hc.le,mul_le_mul_of_nonneg_left hb hD0]
  rw [show Real.exp (-(D/(4*c))) / (4*K) * (L/A) =
    Real.exp (-(D/(4*c))) * (L/(4*(K*A))) by ring,neg_div]
  exact mul_le_mul (Real.exp_le_exp.mpr (neg_le_neg he))
    (div_le_div_of_nonneg_left hL0 (by positivity) (mul_le_mul_of_nonneg_left hb' (by norm_num)))
    (by positivity) (Real.exp_pos _).le

end FixedRank.EdgeProfile
