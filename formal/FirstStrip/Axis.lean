import CapSlice.Sum
import BinarySource.Source

/-! On the first strip the middle exponent of the residual weight is zero.
All row monomials are therefore determined by their third exponents. -/
namespace FixedRank.FirstStrip
open BinarySource
variable {a k s : ℕ} {p : Exponent 2}

def third (k : ℕ) (v : Shape 2) : Fin (k+1) :=
  ⟨min (v 2) k,Nat.lt_succ_of_le (min_le_right _ _)⟩

theorem third_val {v : Shape 2} (h : mass v = k) : (third k v).val = v 2 :=
  min_eq_left ((slot_le_mass v 2).trans_eq h)

def restore (k : ℕ) (x : Fin (k+1)) : Shape 2 := ![k-x.val,0,x.val]

theorem recover {u : Multiset (Shape 2)} (hm : ∀ v ∈ u, mass v = k) (h0 : u.sum 1 = 0) :
    (u.map (third k)).map (restore k) = u := by
  rw [Multiset.map_map]
  refine (Multiset.map_congr rfl ?_).trans (Multiset.map_id' _)
  intro v hv
  have hvk := hm v hv
  have h3 := third_val hvk
  have hv0 : v 1 = 0 := by
    obtain ⟨w,rfl⟩ := Multiset.exists_cons_of_mem hv
    rw [Multiset.sum_cons,Pi.add_apply] at h0
    omega
  rw [mass,Fin.sum_univ_three] at hvk
  funext j
  fin_cases j
  · change k - (third k v).val = v 0
    omega
  · exact hv0.symm
  · exact h3

theorem axis_weight (a k : ℕ) (h1 : p 1 = 0) (h2 : p 2 = s) :
    weightCount a k p ≤ binaryCount a k s := by
  let X := {u : Multiset (Shape 2) // u.card = a ∧ (∀ v ∈ u, mass v = k) ∧
    ∀ i, (u.sum i : ℤ) = p i}
  let f : X → Bin a k s := fun u =>
    ⟨Sym.mk (u.val.map (third k)) ((Multiset.card_map _ _).trans u.property.1),by
      change ((u.val.map (third k)).map Fin.val).sum = s
      rw [Multiset.map_map]
      have he : u.val.map (Fin.val ∘ third k) = u.val.map (fun v => v 2) :=
        Multiset.map_congr rfl fun v hv => third_val (u.property.2.1 v hv)
      rw [he,component_sum]
      exact Nat.cast_injective ((u.property.2.2 2).trans h2)⟩
  have hg (u : X) : (f u).val.val.map (restore k) = u.val := by
    apply recover u.property.2.1
    have hu := (u.property.2.2 1).trans h1
    omega
  have hinj : Function.Injective f := by
    intro u v he
    apply Subtype.ext
    rw [← hg u,← hg v,he]
  have hc : Nat.card (Bin a k s) = binaryCount a k s := by
    unfold Bin binaryCount
    rw [Nat.card_eq_fintype_card,Fintype.card_subtype]
  rw [← hc]
  exact Nat.card_le_card_of_injective f hinj

theorem axis {a k : ℕ} {l : Shape 2} (hk : l 1 = k) :
    CapSlice.cost a k l ≤ binaryCount a k (l 2) := by
  unfold CapSlice.cost
  apply axis_weight
  · simp [CapSlice.residual,CapSlice.top,hk]
  · simp [CapSlice.residual,CapSlice.top,show (2 : Fin 3) ≠ 1 by decide,
      show (2 : Fin 3) ≠ 0 by decide]

end FixedRank.FirstStrip
