import Boundary.Perm
import Boundary.Support
import Layers.TwoTerms

/-! At the first boundary the extra permutation family contributes
with positive sign. Its image is disjoint from the negative charge term. -/
namespace FixedRank.Boundary
open Layers Equiv.Perm Finset
noncomputable section
variable {a b d : ℕ} {l : Shape (d+2)}

def edgeSum (a : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  ∑ ρ : Equiv.Perm (Fin (d+1)), if Hit a l s (edgePerm ρ) then (sign ρ : ℤ) else 0

private theorem sum_cross (f : Equiv.Perm (Fin (d+3)) → ℤ) :
    (∑ σ : Equiv.Perm (Fin (d+3)), if σ 1 = 0 then f σ else 0) =
      ∑ ρ : Equiv.Perm (Fin (d+2)), f (cross ρ) := by
  let e := (decomposeFin' (n := d+1)).symm.trans
    (Equiv.mulRight (Equiv.swap (0 : Fin (d+3)) 1))
  rw [← Equiv.sum_comp e, Fintype.sum_prod_type, sum_eq_single_of_mem 0 (mem_univ _)]
  · refine sum_congr rfl fun ρ _ => ?_
    change (if cross ρ 1 = 0 then f (cross ρ) else 0) = f (cross ρ)
    exact ite_eq_left (cross_one ρ)
  · intro i _ hi
    refine sum_eq_zero fun ρ _ => ite_eq_right ?_
    simpa only [e, Equiv.trans_apply, decomposeFin'_symm, Equiv.coe_mulRight,
      mul_apply, Equiv.swap_apply_right, decomposeFin'Symm_zero] using hi

private theorem sum_edge (f : Equiv.Perm (Fin (d+3)) → ℤ) :
    (∑ σ : Equiv.Perm (Fin (d+3)),
      if σ 1 ≠ 0 ∧ σ 0 = 1 ∧ σ 2 = 0 then f σ else 0) =
      ∑ ρ : Equiv.Perm (Fin (d+1)), f (edgePerm ρ) := by
  rw [← sum_filter]
  symm
  refine sum_bij (fun ρ _ => edgePerm ρ) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro ρ _
    refine mem_filter.mpr ⟨mem_univ _, ?_, edgePerm_zero ρ, edgePerm_two ρ⟩
    rw [edgePerm_one]
    exact Fin.succ_ne_zero _
  · exact fun _ _ _ _ he => edgePerm_injective d he
  · intro σ hσ
    obtain ⟨_, h0, h2⟩ := (mem_filter.mp hσ).2
    obtain ⟨ρ, he⟩ := edgePerm_exists σ h0 h2
    exact ⟨ρ, mem_univ _, he⟩

theorem nonfull_corrected (s : Core b (mass (tail l)) (d+2)) (hl : Antitone l)
    (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 = 2*a+3)
    (hne : mass s.val.sum ≠ mass (tail l)) :
    contribution a l s.val = -chargeSum a l s.val + edgeSum a l s.val := by
  have hs : ∀ v ∈ s.val, 2 ≤ mass v := fun v hv => (s.property.2 v hv).1
  let f (σ : Equiv.Perm (Fin (d+3))) := if Hit a l s.val σ then (sign σ : ℤ) else 0
  have hsplit (σ : Equiv.Perm (Fin (d+3))) :
      f σ = (if σ 1 = 0 then f σ else 0) +
        (if σ 1 ≠ 0 ∧ σ 0 = 1 ∧ σ 2 = 0 then f σ else 0) := by
    by_cases h1 : σ 1 = 0
    · simp [h1]
    rw [ite_eq_right h1, zero_add]
    by_cases he : σ 1 ≠ 0 ∧ σ 0 = 1 ∧ σ 2 = 0
    · rw [ite_eq_left he]
    rw [ite_eq_right he]
    apply ite_eq_right
    intro hh
    have h0 : σ 0 ≠ 0 := fun h => hne (hh.full_mass h)
    obtain ⟨hq, h2, _⟩ := edge_support hs hl hu hh h0 h1
    exact he ⟨h1, hq, h2⟩
  have hc : (∑ ρ : Equiv.Perm (Fin (d+2)), f (cross ρ)) = -chargeSum a l s.val := by
    unfold chargeSum
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun ρ _ => ?_
    simp only [f, hit_cross_iff (s := s.val) hs ht, cross_sign]
    split <;> simp
  have hadd := sum_congr (s₁ := univ) rfl fun σ _ => hsplit σ
  rw [contribution_det]
  change (∑ σ, f σ) = _
  rw [hadd, sum_add_distrib, sum_cross, sum_edge, hc]
  simp only [f, edgeSum, edgePerm_sign]

theorem contribution_corrected (s : Core b (mass (tail l)) (d+2)) (hl : Antitone l)
    (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 = 2*a+3) :
    contribution a l s.val =
      weightTerm (tail l) s.val.sum - chargeSum a l s.val + edgeSum a l s.val := by
  by_cases he : mass s.val.sum = mass (tail l)
  · have hs : ∀ v ∈ s.val, 2 ≤ mass v := fun v hv => (s.property.2 v hv).1
    have hc := core_size hs
    have hz : chargeSum a l s.val = 0 := by
      apply sum_eq_zero
      intro ρ _
      exact ite_eq_right (fun h => (h.lt hs ht).2.ne he)
    have hez : edgeSum a l s.val = 0 := by
      apply sum_eq_zero
      intro ρ _
      apply ite_eq_right
      intro h
      have hb := h.boundary (by simp)
      rw [edgePerm_zero, Fin.val_one] at hb
      have := hit_card_le h
      omega
    rw [hz, hez, sub_zero, add_zero]
    exact contribution_full l s.val (by omega)
  · rw [weightTerm_zero _ _ he, zero_sub]
    exact nonfull_corrected s hl ht hu he

theorem coeff_corrected (hb : 1 ≤ b) (hl : Antitone l) (ht : mass (tail l) ≤ 2*a+1)
    (hu : mass (tail l) + l 2 = 2*a+3) :
    coeff a b l = fullSum b (tail l) -
      (∑ s : Core b (mass (tail l)) (d+2), chargeSum a l s.val) +
      ∑ s : Core b (mass (tail l)) (d+2), edgeSum a l s.val := by
  rw [coeff_core a b hb l, fullSum, ← sum_sub_distrib, ← sum_add_distrib]
  exact sum_congr rfl fun s _ => contribution_corrected s hl ht hu

end
end FixedRank.Boundary
