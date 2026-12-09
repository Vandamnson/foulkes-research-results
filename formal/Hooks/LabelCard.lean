import Series.Products
import FixedRank.Units
import Mathlib.Data.Sym.Card
import Mathlib.SetTheory.Cardinal.Finite

/-! Counting the labels of a product of complete plethysms.

A shape of mass `p` in `d+1` letters is the histogram of an element of
`Sym (Fin (d+1)) p`. A multiset of `h` such shapes is an element of
`Sym` on the subtype of shapes of mass `p`. A product label is an
independent choice of one such multiset for each factor. -/

namespace FixedRank.Hooks
noncomputable section
open Finset

/-- Histogram equivalence between `Sym (Fin n) p` and maps `Fin n → ℕ`
of total mass `p`. -/
def symEquiv (n p : ℕ) : Sym (Fin n) p ≃ {v : Fin n → ℕ // ∑ i, v i = p} where
  toFun s := ⟨fun i => Multiset.count i (s : Multiset (Fin n)), by
    show ∑ i, Multiset.count i (s : Multiset (Fin n)) = p
    rw [Multiset.sum_count_eq_card (fun i _ => mem_univ i)]
    exact s.2⟩
  invFun v := Sym.mk (∑ i, Multiset.replicate (v.1 i) i) (by
    rw [card_finset_sum]
    simpa using v.2)
  left_inv s := by
    apply Sym.ext
    show (∑ i, Multiset.replicate (Multiset.count i (s : Multiset (Fin n))) i)
      = (s : Multiset (Fin n))
    refine Multiset.ext.mpr fun j => ?_
    simp only [Multiset.count_sum', Multiset.count_replicate]
    simp
  right_inv v := by
    apply Subtype.ext
    funext j
    show Multiset.count j (∑ i, Multiset.replicate (v.1 i) i) = v.1 j
    simp only [Multiset.count_sum', Multiset.count_replicate]
    simp

private lemma map_val_pmap {α : Type*} {P : α → Prop} (m : Multiset α) :
    ∀ H : ∀ a ∈ m, P a, (m.pmap Subtype.mk H).map Subtype.val = m := by
  refine Multiset.induction_on m (fun H => by simp) fun a m ih H => ?_
  simp only [Multiset.pmap_cons, Multiset.map_cons, ih]

/-- Unordered `k`-collections of elements satisfying `P`, as a `Sym` on the subtype. -/
def symSubEquiv {α : Type*} (P : α → Prop) (k : ℕ) :
    Sym {x // P x} k ≃ {s : Multiset α // Multiset.card s = k ∧ ∀ v ∈ s, P v} where
  toFun s := ⟨(s : Multiset {x // P x}).map Subtype.val,
    by rw [Multiset.card_map]; exact s.2,
    by
      intro v hv
      obtain ⟨x, _, rfl⟩ := Multiset.mem_map.mp hv
      exact x.2⟩
  invFun s := Sym.mk (s.1.pmap Subtype.mk s.2.2) (by
    rw [Multiset.card_pmap]
    exact s.2.1)
  left_inv s := by
    apply Sym.ext
    apply Multiset.map_injective Subtype.val_injective
    exact map_val_pmap _ _
  right_inv s := by
    apply Subtype.ext
    exact map_val_pmap _ _

theorem shape_mass_card (d p : ℕ) :
    Nat.card {v : Shape d // mass v = p} = Nat.multichoose (d+1) p := by
  have e : Sym (Fin (d+1)) p ≃ {v : Shape d // mass v = p} := symEquiv (d+1) p
  rw [← Nat.card_congr e, Nat.card_eq_fintype_card, Sym.card_sym_eq_multichoose,
    Fintype.card_fin]

theorem multiset_mass_card (d p h : ℕ) :
    Nat.card {s : Multiset (Shape d) // s.card = h ∧ ∀ v ∈ s, mass v = p} =
      Nat.multichoose (Nat.multichoose (d+1) p) h := by
  classical
  have : Finite {v : Shape d // mass v = p} := Finite.of_equiv _ (symEquiv (d+1) p)
  let _ : Fintype {v : Shape d // mass v = p} := Fintype.ofFinite _
  have hT : Fintype.card {v : Shape d // mass v = p} = Nat.multichoose (d+1) p := by
    rw [← Nat.card_eq_fintype_card]
    exact shape_mass_card d p
  have e : Sym {v : Shape d // mass v = p} h ≃
      {s : Multiset (Shape d) // s.card = h ∧ ∀ v ∈ s, mass v = p} :=
    symSubEquiv (fun v : Shape d => mass v = p) h
  rw [← Nat.card_congr e, Nat.card_eq_fintype_card, Sym.card_sym_eq_multichoose, hT]

theorem prodLabel_card {ι : Type} [Fintype ι] (a b : ι → ℕ) (d : ℕ) :
    Nat.card (Radial.Words.ProdLabel a b d) =
      ∏ t, Nat.multichoose (Nat.multichoose (d+1) (b t)) (a t) := by
  calc Nat.card (Radial.Words.ProdLabel a b d)
      = ∏ t, Nat.card {s : Multiset (Shape d) // s.card = a t ∧ ∀ v ∈ s, mass v = b t} :=
        Nat.card_pi
    _ = _ := Finset.prod_congr rfl fun t _ => multiset_mass_card d (b t) (a t)

end

end FixedRank.Hooks

