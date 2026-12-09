import ScaleWeyl.Tail
import ScaleWeyl.RealMass
import RealBox.Lower

namespace FixedRank.ScaleWeyl
open Tilt EdgeProfile EdgeError Extraction
noncomputable section

theorem remove_tail {a J L δ B C M F : ℝ} (ha : 0 < a) (hj : 0 < J) (hL : 0 ≤ L)
    (hsize : C ≤ B*δ/2*a)
    (hm : B/(a^2*Real.sqrt a*J)*(δ*(L/a^3)) ≤ M)
    (he : |M-F| ≤ C*L/(a^6*Real.sqrt a*J)) :
    B*δ/2*(L/a^3)/(a^2*Real.sqrt a*J) ≤ F := by
  have hs := Real.sqrt_pos.mpr ha
  have hm' : B/(a^2*Real.sqrt a)*(δ*(L/a^3)) ≤ M*J := by
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right hm hj.le)
    field_simp
  have he' : |M*J-F*J| ≤ C*L/(a^6*Real.sqrt a) := by
    rw [← sub_mul,abs_mul,abs_of_pos hj]
    refine (mul_le_mul_of_nonneg_right he hj.le).trans_eq ?_
    field_simp
  apply le_of_mul_le_mul_right _ hj
  refine le_trans (le_of_eq ?_) (RealBox.subtract_tail ha hL hsize hm' he')
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha.le]

theorem box_lower {K : ℝ} (hK : 0 < K) (D : ℝ) :
    ∃ A : ℝ, 0 < A ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ z t L : ℝ,
    0 < z → z ≤ 1/2 → 0 < t → t ≤ 1 → 8 ≤ br t (a+1) →
    1/4 ≤ z*br t (a+1) → z*br t (a+1) ≤ K → 1 ≤ L → L^2 ≤ D*(a:ℝ)^3 →
    A*(L/(a:ℝ)^3*(1-t)^2)/((a:ℝ)^2*Real.sqrt a*br t (a+1)) ≤
      (average 3 (proxy a z t L)).re := by
  obtain ⟨B,hB,hb⟩ := total_lower hK
  obtain ⟨δ,hδ,hm⟩ := ScaleBox.profile hK D
  obtain ⟨C,_,he⟩ := tail
  have hbd : 0 < B*δ/2 := by positivity
  obtain ⟨N,hN⟩ := exists_nat_gt (C/(B*δ/2))
  refine ⟨B*δ/2/(2*Real.pi)^3,by positivity,N+8,?_⟩
  intro a ha z t L hz hz2 ht ht1 hJ hzJ hk hL hD
  have ha8 : 8 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hl := zero_le_one.trans hL
  have hsize : C ≤ B*δ/2*(a:ℝ) := by
    rw [mul_comm,← div_le_iff₀ hbd]
    exact hN.le.trans (Nat.cast_le.mpr (by omega : N ≤ a))
  have hm' := (mul_le_mul_of_nonneg_right (hb a ha8 z t hz hz2 ht ht1 hJ hzJ hk)
    (by positivity : 0 ≤ δ*(L/(a:ℝ)^3))).trans (hm a ha8 z t L hz hz2 ht ht1 hJ hzJ hk hL hD).2
  have h := remove_tail ha0 (by linarith : 0 < br t (a+1)) hl hsize hm'
    (he a ha8 z t L hz hz2 ht ht1 hJ hzJ hl)
  rw [proxy_re]
  refine le_trans (le_of_eq ?_) (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_right h (sq_nonneg (1-t))) (by positivity : 0 ≤ (2*Real.pi)^3))
  ring

end
end FixedRank.ScaleWeyl
