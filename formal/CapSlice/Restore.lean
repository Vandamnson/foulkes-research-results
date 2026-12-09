import CapSlice.Divide
import CapSlice.Recover

/-! Restoring one first letter per row is a section of the normalized
restriction. Its image is exactly the kernel of the pure-row observation. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

open Classical in
def restore : GridFun a b d →ₗ[ℂ] GridFun a (b+1) d where
  toFun g w := if h : ∃ u, pack (padGrid (a:=a) (b:=b) u) = pack w then
    factor h.choose * g h.choose else 0
  map_add' f g := by
    funext w
    simp only [Pi.add_apply]
    split <;> simp [mul_add]
  map_smul' c f := by
    funext w
    simp only [Pi.smul_apply,RingHom.id_apply,smul_eq_mul]
    split <;> simp [mul_left_comm]

theorem restore_invariant (g : GridFun a b d) : restore g ∈ invariant a (b+1) d := by
  intro w v he
  simp only [restore,LinearMap.coe_mk,AddHom.coe_mk,he]

theorem restore_missing (g : GridFun a b d) (w : Grid a (b+1) d)
    (i : Fin a) (hi : row w i 0 = 0) : restore g w = 0 := by
  have hn : ¬ ∃ u, pack (padGrid (a:=a) (b:=b) u) = pack w := by
    rintro ⟨u,hu⟩
    obtain ⟨ρ,hρ⟩ := multiset_reindex (row (padGrid u)) (row w) hu
    have h := pad_positive u (ρ i)
    rw [hρ,hi] at h
    exact Nat.lt_irrefl _ h
  simp only [restore,LinearMap.coe_mk,AddHom.coe_mk,dite_eq_right hn]

theorem restore_apply (g : GridFun a b d) (hg : g ∈ invariant a b d) (w : Grid a b d) :
    restore g (padGrid w) = factor w * g w := by
  have h : ∃ u, pack (padGrid (a:=a) (b:=b) u) = pack (padGrid w) := ⟨w,rfl⟩
  have he := pad_reflect _ _ h.choose_spec
  simp only [restore,LinearMap.coe_mk,AddHom.coe_mk,dite_eq_left h,
    factor_inv _ _ he,invariant_iff.mp hg _ _ he]

theorem cut_restore (g : GridFun a b d) (hg : g ∈ invariant a b d) : cut (restore g) = g := by
  funext w
  rw [cut_apply,restore_apply _ hg,mul_div_cancel_left₀ _ (factor_ne _)]

theorem restore_highest (g : GridFun a b d) (hg : g ∈ invariant a b d)
    (i j : Ix d) (hij : i < j) (hh : E i j g = 0) : E i j (restore g) = 0 := by
  apply cut_faithful _ (E_invariant _ _ _ (restore_invariant g))
  · intro w r hr
    rw [E_apply]
    refine sum_eq_zero fun z _ => ?_
    split
    · exact restore_missing _ _ r (missing_update w r hr z j
        (lt_of_le_of_lt (Fin.zero_le _) hij).ne')
    · rfl
  funext w
  rw [cut_apply,E_apply,Fintype.sum_prod_type]
  simp_rw [← cut_row (restore g) (restore_invariant g) (restore_missing g) w _ i j hij,
    cut_restore _ hg]
  rw [← sum_mul,mul_div_cancel_right₀ _ (factor_ne _)]
  have h := congrFun hh w
  rw [E_apply,Fintype.sum_prod_type] at h
  exact h

theorem restore_weight (p : Exponent d) (g : invariant a b d)
    (hg : g ∈ (gridAction a b d).weight p) :
    (⟨restore g.val,restore_invariant _⟩ : invariant a (b+1) d) ∈
      (gridAction a (b+1) d).weight (shift a p) := by
  rw [grid_weight_iff] at hg ⊢
  intro w hw
  change restore g.val w = 0
  by_cases h : ∀ i, 0 < row w i 0
  · obtain ⟨u,hu⟩ := pad_onto w h
    rw [← invariant_iff.mp (restore_invariant g.val) _ _ hu,restore_apply _ g.property,
      hg _ ?_,mul_zero]
    intro hc
    apply hw
    rw [← hu]
    refine ⟨(pack_spec _).1,(pack_spec _).2,fun i => ?_⟩
    have hi : ((∑ r, row u r) i : ℤ) = p i := hc.2.2 i
    change ((∑ r, row (padGrid u) r) i : ℤ) = _
    rw [Finset.sum_apply] at hi ⊢
    simp only [row_pad,sum_add_distrib,sum_const,card_univ,Fintype.card_fin,smul_eq_mul,
      Nat.cast_add,shift,hi]
    split <;> simp
  push Not at h
  obtain ⟨i,hi⟩ := h
  exact restore_missing _ w i (Nat.eq_zero_of_le_zero hi)

end
end FixedRank.CapSlice
