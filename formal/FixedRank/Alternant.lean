import FixedRank.Padding

/-! Full exponent vectors and the monomial definition of the Weyl alternant.
The ambient degree is imposed on each monomial. No variable is specialized.
This identifies the compressed coefficient with the full signed count.
-/
namespace FixedRank
noncomputable section
open Multiset

variable {d a b : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

/-- A weight basis configuration for the full monomial count, with Weyl shift. -/
def Full (a b : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :=
  {s : Multiset (Shape d) // s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
    ∀ i : Fin (d+1), s.sum i + i.val = l i + (σ i).val}

def completeSlot (b : ℕ) (v : Slot d) : Shape d := Fin.cons (b - mass v) v

@[simp] theorem tail_completeSlot (b : ℕ) (v : Slot d) :
    tail (completeSlot b v) = v := by
  funext i
  simp [tail, completeSlot]

theorem mass_tail (v : Shape d) : mass v = v 0 + mass (tail v) :=
  Fin.sum_univ_succ v

theorem completeSlot_tail {v : Shape d} (hv : mass v = b) :
    completeSlot b (tail v) = v := by
  rw [mass_tail] at hv
  funext i
  cases i using Fin.cases with
  | zero => simp [completeSlot]; omega
  | succ i => simp [completeSlot,tail]

theorem mass_completeSlot {v : Slot d} (hv : mass v ≤ b) :
    mass (completeSlot b v) = b := by
  rw [mass_tail, tail_completeSlot]
  simp [completeSlot, Nat.sub_add_cancel hv]

theorem tail_sum (s : Multiset (Shape d)) : (s.map tail).sum = tail s.sum := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons, sum_cons, ih, sum_cons]
    rfl

theorem completeSlot_sum (b : ℕ) (s : Multiset (Slot d)) :
    tail (s.map (completeSlot b)).sum = s.sum := by
  rw [← tail_sum, map_map]
  simp

theorem total_mass {s : Multiset (Shape d)} (hs : ∀ v ∈ s, mass v = b) :
    mass s.sum = s.card * b := by
  induction s using Multiset.induction_on with
  | empty => simp [mass]
  | @cons v s ih =>
    rw [mass_cons, hs v (mem_cons_self _ _), ih (fun w hw => hs w (mem_cons_of_mem hw)),
      card_cons, Nat.succ_mul, Nat.add_comm]

theorem all_complete (b : ℕ) {s : Multiset (Slot d)} (hs : ∀ v ∈ s, mass v ≤ b) :
    ∀ v ∈ s.map (completeSlot b), mass v = b := by
  intro v hv
  obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
  exact mass_completeSlot (hs w hw)

def fullEquiv (hl : IsShape a b l) (σ : Equiv.Perm (Fin (d+1))) :
    Padded a b l σ ≃ Full a b l σ where
  toFun x := ⟨x.val.map (completeSlot b), by
    refine ⟨by rw [card_map, x.property.1], all_complete b x.property.2.1, ?_⟩
    intro i
    cases i using Fin.cases with
    | zero =>
      have ht := total_mass (all_complete b x.property.2.1)
      rw [card_map, x.property.1, mass_tail, completeSlot_sum] at ht
      have he := first_exponent hl x
      rw [Fin.val_zero, Nat.add_zero, ← he, ← ht, Nat.add_sub_cancel]
    | succ i =>
      have ht := congrFun (completeSlot_sum b x.val) i
      change (x.val.map (completeSlot b)).sum i.succ = x.val.sum i at ht
      rw [ht]
      exact x.property.2.2 i⟩
  invFun x := ⟨x.val.map tail, by
    refine ⟨by rw [card_map, x.property.1], ?_, ?_⟩
    · intro v hv
      obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
      have hm := x.property.2.1 w hw
      rw [mass_tail] at hm
      omega
    · intro i
      rw [tail_sum]
      exact x.property.2.2 i.succ⟩
  left_inv x := by
    apply Subtype.ext
    change (x.val.map (completeSlot b)).map tail = x.val
    rw [map_map]
    simp
  right_inv x := by
    apply Subtype.ext
    change (x.val.map tail).map (completeSlot b) = x.val
    rw [map_map]
    exact (Multiset.map_congr rfl fun v hv => completeSlot_tail (x.property.2.1 v hv)).trans
      (Multiset.map_id' _)

def alternant (a b : ℕ) (l : Shape d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)), (Equiv.Perm.sign σ : ℤ) * (Nat.card (Full a b l σ) : ℤ)

theorem coeff_eq_alternant (hl : IsShape a b l) : coeff a b l = alternant a b l := by
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr ((paddedEquiv a b l σ).trans (fullEquiv hl σ))]

end
end FixedRank
