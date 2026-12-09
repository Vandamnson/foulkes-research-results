import Variation.Multiplier

/-! A sufficient relative moment bound for the actual signed comparison.
The weight includes the count angle and both free coordinates. -/
namespace FixedRank.Variation
open Finset Shells Extraction
noncomputable section

theorem transfer {b : ℕ} {F G : (Fin 3 → ℝ) → ℂ} {K M B c δ : ℝ}
    (hF : Continuous F) (hFG : Continuous (fun ψ => F ψ * G ψ))
    (hB : 0 ≤ B) (hδ : 0 ≤ δ) (hc : c ≤ 1 - δ)
    (hmain : B ≤ (average 3 F).re)
    (herror : ∀ ψ, ‖G ψ - (c:ℂ)‖ ≤ K * size b ψ)
    (hbound : ∀ H : (Fin 3 → ℝ) → ℂ, (∀ ψ, ‖H ψ‖ ≤ K * size b ψ) →
      ‖average 3 (fun ψ => F ψ * H ψ)‖ ≤ K * M)
    (hgap : K*M < δ*B) :
    (average 3 (fun ψ => F ψ * G ψ)).re < (average 3 F).re := by
  refine re_lt_of_decomp (average 3) F G (size b) K M B δ c hB hδ hc hmain herror hbound ?_ hgap
  have h := average_sub (G:=fun ψ => (c:ℂ)*F ψ) hFG (continuous_const.mul hF : Continuous (fun ψ => (c:ℂ) * F ψ))
  rw [average_const_mul] at h
  have he : (fun ψ => F ψ * (G ψ - (c:ℂ))) = fun ψ => F ψ * G ψ - (c:ℂ) * F ψ := by
    funext ψ
    ring
  rw [he,h]
  ring

theorem sufficient {ρ κ : ℝ} (hρ : 0 ≤ ρ) (hρ1 : ρ < 1) (hk : 0 < κ) :
    ∃ K : ℝ, 0 < K ∧ ∀ a b : ℕ, a < b → ∀ (z : ℝ) (x : Fin 3 → ℝ),
      0 < z → z ≤ ρ → x 0 = 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ →
      (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) →
      ∀ l : Shape 2, IsShape a b l → ∀ S : Finset (Equiv.Perm (Fin 3)), S.Nonempty →
      (∀ π ∈ S, ∀ i, x (π i) = x i) →
      let F := corrected a b l z x S
      Continuous F → Continuous (fun ψ => F ψ * multiplier a b z x ψ) →
      ∀ B M : ℝ, 0 ≤ B → B ≤ (average 3 F).re →
      (∀ H : (Fin 3 → ℝ) → ℂ, (∀ ψ, ‖H ψ‖ ≤ K * size b ψ) →
        ‖average 3 (fun ψ => F ψ * H ψ)‖ ≤ K * M) →
      K*M < (1-Real.exp (-κ))*B → Compare a b l := by
  obtain ⟨K,hK,h⟩ := variation hρ hρ1 hk
  refine ⟨K,hK,?_⟩
  intro a b hab z x hz hzr hx0 hx ht hsc l hl S hne hS F hF hFG B M hB hm he hgap
  obtain ⟨_,hc,herror⟩ := h a b hab z x hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht hsc
  have hδ : 0 ≤ 1-Real.exp (-κ) := sub_nonneg.mpr
    (Real.exp_le_one_iff.mpr (neg_nonpos.mpr hk.le))
  apply (common_compare hl hab.le hz (hzr.trans_lt hρ1) hx hx0 S hne hS).mpr
  exact (transfer hF hFG hB hδ (hc.trans_eq (sub_sub_cancel _ _).symm) hm herror he hgap).le

end
end FixedRank.Variation
