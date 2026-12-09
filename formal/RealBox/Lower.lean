import RealBox.Estimate

/-! The finite-box proxy has the same positive lower scale as the
full-space model when the shifted first gap is bounded after rescaling. -/
namespace FixedRank.RealBox
open EdgeProfile EdgeError Extraction
noncomputable section

theorem subtract_tail {a L δ B C M F : ℝ} (ha : 0 < a) (hL : 0 ≤ L)
    (hsize : C ≤ B*δ/2*a)
    (hm : B/(a^2*Real.sqrt a)*(δ*(L/a^3)) ≤ M)
    (he : |M-F| ≤ C*L/(a^6*Real.sqrt a)) :
    B*δ/2*L*Real.sqrt a/a^6 ≤ F := by
  have hs := Real.sqrt_pos.mpr ha
  have heq : B/(a^2*Real.sqrt a)*(δ*(L/a^3)) = B*δ*L*a/(a^6*Real.sqrt a) := by
    field_simp
  have heq' : B*δ/2*L*Real.sqrt a/a^6 = B*δ/2*L*a/(a^6*Real.sqrt a) := by
    field_simp
    ring_nf
    rw [Real.sq_sqrt ha.le]
  rw [heq] at hm
  rw [heq']
  have hden : 0 < a^6*Real.sqrt a := by positivity
  have h1 := (div_le_iff₀ hden).mp hm
  have h2 := (le_div_iff₀ hden).mp (le_trans (le_abs_self _) he)
  apply (div_le_iff₀ hden).mpr
  linarith only [h1,h2,mul_le_mul_of_nonneg_right hsize hL]

theorem lower {ε ρ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) (D : ℝ) :
    ∃ A : ℝ, 0 < A ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ z t L : ℝ,
    0 < z → z ≤ ρ → 0 < t → t ≤ ρ → ε ≤ z*t → 1 ≤ L → L^2 ≤ D*(a:ℝ)^3 →
    A*L*Real.sqrt a/(a:ℝ)^6 ≤ (average 3 (proxy a z t L)).re := by
  obtain ⟨B,hB,hb⟩ := total_lower hε hr hr1
  obtain ⟨δ,hδ,hm⟩ := EdgeProfile.uniform hε hr hr1 D
  obtain ⟨C,_,he⟩ := tail hε
  have hbd : 0 < B*δ/2 := by positivity
  have hr' := sub_pos.mpr hr1
  obtain ⟨N,hN⟩ := exists_nat_gt (C/(B*δ/2))
  refine ⟨B*δ/2*(1-ρ)^2/(2*Real.pi)^3,by positivity,N+2,?_⟩
  intro a ha z t L hz hzr ht htr hzt hL hD
  have ha2 : 2 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hl := zero_le_one.trans hL
  have hsize : C ≤ B*δ/2*(a:ℝ) := by
    rw [mul_comm,← div_le_iff₀ hbd]
    exact hN.le.trans (Nat.cast_le.mpr (by omega : N ≤ a))
  have hm' := (mul_le_mul_of_nonneg_right (hb a ha2 z t hz hzr ht htr hzt)
    (by positivity : 0 ≤ δ*(L/(a:ℝ)^3))).trans (hm a ha2 z t L hz hzr ht htr hzt hL hD).2
  have hf := subtract_tail ha0 hl hsize hm' (he a ha2 z t L hz (hzr.trans_lt hr1) ht
    (htr.trans hr1.le) hzt hl)
  rw [proxy_re]
  refine le_trans (le_of_eq ?_) (div_le_div_of_nonneg_right
    (mul_le_mul hf (pow_le_pow_left₀ hr'.le (sub_le_sub_left htr 1) 2)
      (sq_nonneg _) ((by positivity : 0 ≤ B*δ/2*L*Real.sqrt a/(a:ℝ)^6).trans hf))
    (by positivity : 0 ≤ (2*Real.pi)^3))
  ring

end
end FixedRank.RealBox
