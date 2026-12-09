import FixedRank.Horizontal
import Layers.Exceptional
import Layers.OversizeSplit

/-! Separate the ordinary lower-rank Weyl coefficient and the signed
exceptional contribution. All sums are over finite multisets. -/
namespace FixedRank.Layers
open Equiv.Perm Finset
noncomputable section
variable {a b d : ℕ} {l : Shape (d+2)}

def chargeSum (a : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  ∑ ρ : Equiv.Perm (Fin (d+2)), if Charged a l s ρ then (sign ρ : ℤ) else 0

theorem weightTerm_zero (μ v : Shape d) (hne : mass v ≠ mass μ) :
    weightTerm μ v = 0 := by
  refine sum_eq_zero fun σ _ => ite_eq_right (fun h => hne ?_)
  have he := sum_congr (s₁:=univ) rfl (fun i _ => h i)
  rw [← Nat.cast_sum, sum_add_distrib, shift_sum,
    Equiv.sum_comp σ (fun i : Fin (d+1) => (i.val : ℤ))] at he
  unfold mass at *
  omega

theorem nonfull_charge (s : Core b (mass (tail l)) (d+2)) (hl : Antitone l)
    (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 ≤ 2*a+2)
    (hne : mass s.val.sum ≠ mass (tail l)) :
    contribution a l s.val = -chargeSum a l s.val := by
  let e := (decomposeFin' (n:=d+1)).symm.trans
    (Equiv.mulRight (Equiv.swap (0 : Fin (d+3)) 1))
  rw [contribution_det, ← Equiv.sum_comp e, Fintype.sum_prod_type, sum_eq_single 0]
  · unfold chargeSum
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro ρ _
    change (if Hit a l s.val (cross ρ) then (sign (cross ρ) : ℤ) else 0) = _
    simp only [hit_cross_iff (s:=s.val) (fun v hv => (s.property.2 v hv).1) ht, cross_sign]
    split <;> simp
  · intro i _ hi
    apply sum_eq_zero
    intro ρ _
    apply ite_eq_right
    intro hh
    have hn : e (i,ρ) 0 ≠ 0 := fun h => hne (hh.full_mass h)
    have hz := Hit.interior (s:=s) hh hn hl hu
    apply hi
    simpa only [e,Equiv.trans_apply,decomposeFin'_symm,Equiv.coe_mulRight,
      mul_apply,Equiv.swap_apply_right,decomposeFin'Symm_zero] using hz
  · simp

theorem contribution_two (s : Core b (mass (tail l)) (d+2)) (hl : Antitone l)
    (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 ≤ 2*a+2) :
    contribution a l s.val = weightTerm (tail l) s.val.sum - chargeSum a l s.val := by
  by_cases he : mass s.val.sum = mass (tail l)
  · have hs : ∀ v ∈ s.val, 2 ≤ mass v := fun v hv => (s.property.2 v hv).1
    have hc := core_size hs
    have hz : chargeSum a l s.val = 0 := by
      apply sum_eq_zero
      intro ρ _
      exact ite_eq_right (fun h => (h.lt hs ht).2.ne he)
    rw [hz,sub_zero]
    exact contribution_full l s.val (by omega)
  · rw [weightTerm_zero _ _ he, zero_sub]
    exact nonfull_charge s hl ht hu he

theorem coeff_two (hb : 1 ≤ b) (hl : Antitone l) (ht : mass (tail l) ≤ 2*a+1)
    (hu : mass (tail l) + l 2 ≤ 2*a+2) :
    coeff a b l = fullSum b (tail l) -
      ∑ s : Core b (mass (tail l)) (d+2), chargeSum a l s.val := by
  rw [coeff_core a b hb l, fullSum, ← sum_sub_distrib]
  exact sum_congr rfl fun s _ => contribution_two s hl ht hu

end
end FixedRank.Layers
