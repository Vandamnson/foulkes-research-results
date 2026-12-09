import Series.Products
import Layers.Core

/-! Group a multiset by the tags of its entries. A fixed multiset of
tags determines a product of complete plethysms when the allowed weights
at each occupied tag run exactly once over all monomials of its degree. -/

namespace FixedRank.Layers
open Radial Radial.Words

variable {ι : Type} {β : Type*} {d : ℕ} [DecidableEq ι]

/-- The additive operation of selecting all entries of one given tag. -/
private def tagPart (tag : β → ι) (t : ι) : Multiset β →+ Multiset β where
  toFun s := s.filter fun v => t = tag v
  map_zero' := rfl
  map_add' := Multiset.filter_add _

private theorem tagPart_sum (tag : β → ι) (u : Multiset ι)
    (s : {s : Multiset β // s.map tag = u}) :
    ∑ t : ↥u.toFinset, tagPart tag t.val s.val = s.val := by
  classical
  apply Multiset.ext.mpr
  intro v
  rw [Multiset.count_sum']
  change (∑ t : ↥u.toFinset, (s.val.filter fun x => t.val = tag x).count v) =
    s.val.count v
  by_cases hv : tag v ∈ u
  · let z : ↥u.toFinset := ⟨tag v, Multiset.mem_toFinset.mpr hv⟩
    rw [Finset.sum_eq_single_of_mem z (Finset.mem_univ _)]
    · exact Multiset.count_filter_of_pos rfl
    · intro t _ ht
      exact Multiset.count_filter_of_neg fun e => ht (Subtype.ext e)
  · have hvs : v ∉ s.val := by
      intro h
      apply hv
      rw [← s.property]
      exact Multiset.mem_map.mpr ⟨v, h, rfl⟩
    rw [Multiset.count_eq_zero_of_notMem hvs]
    refine Finset.sum_eq_zero fun t _ => ?_
    apply Multiset.count_filter_of_neg
    intro e
    exact hv (e ▸ Multiset.mem_toFinset.mp t.property)

/-- Record the histogram multiset independently at each occupied tag. -/
def taggedMap (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (s : {s : Multiset β // s.map tag = u}) :
    ProdLabel (fun t : ↥u.toFinset => u.count t.val) (fun t => deg t.val) d :=
  fun t => ⟨(tagPart tag t.val s.val).map wt, by
    constructor
    · rw [Multiset.card_map]
      exact (Multiset.count_map tag s.val t.val).symm.trans
        (congrArg (fun z : Multiset ι => z.count t.val) s.property)
    · intro y hy
      obtain ⟨v, hv, rfl⟩ := Multiset.mem_map.mp hy
      exact (ht v).trans (congrArg deg (Multiset.mem_filter.mp hv).2.symm)⟩

private theorem taggedMap_injective (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (hi : Function.Injective (fun v => (tag v, wt v))) :
    Function.Injective (taggedMap tag wt deg ht u) := by
  intro s r h
  apply Subtype.ext
  rw [← tagPart_sum tag u s, ← tagPart_sum tag u r]
  refine Finset.sum_congr rfl fun t _ => ?_
  apply Multiset.map_injective hi
  have he (x : Multiset β) :
      (tagPart tag t.val x).map (fun v => (tag v, wt v)) =
        ((tagPart tag t.val x).map wt).map (fun y => (t.val, y)) := by
    rw [Multiset.map_map]
    refine Multiset.map_congr rfl fun v hv => ?_
    exact Prod.ext (Multiset.mem_filter.mp hv).2.symm rfl
  rw [he, he]
  exact congrArg (Multiset.map (fun y => (t.val, y)))
    (congrArg Subtype.val (congrFun h t))

omit [DecidableEq ι] in
private theorem lift_tag_block (tag : β → ι) (wt : β → Shape d) (t : ι) (n : ℕ)
    (ho : ∀ y : Shape d, mass y = n → ∃ v, tag v = t ∧ wt v = y)
    (s : Multiset (Shape d)) (hs : ∀ y ∈ s, mass y = n) :
    ∃ x : Multiset β, (∀ v ∈ x, tag v = t) ∧ x.map wt = s := by
  induction s using Multiset.induction_on with
  | empty => exact ⟨0, by simp, rfl⟩
  | @cons y s ih =>
    obtain ⟨v, hv, hwt⟩ := ho y (hs y (Multiset.mem_cons_self _ _))
    obtain ⟨x, hx, he⟩ := ih (fun z hz => hs z (Multiset.mem_cons_of_mem hz))
    refine ⟨v ::ₘ x, ?_, by rw [Multiset.map_cons, hwt, he]⟩
    intro z hz
    rcases Multiset.mem_cons.mp hz with rfl | hz
    · exact hv
    · exact hx z hz

private theorem tagPart_assemble (tag : β → ι) (u : Multiset ι)
    (x : ↥u.toFinset → Multiset β) (hx : ∀ t, ∀ v ∈ x t, tag v = t.val) (t : ι) :
    tagPart tag t (∑ z, x z) = if h : t ∈ u.toFinset then x ⟨t,h⟩ else 0 := by
  rw [map_sum]
  have hz (z : ↥u.toFinset) (hne : t ≠ z.val) : tagPart tag t (x z) = 0 := by
    change (x z).filter (fun v => t = tag v) = 0
    apply Multiset.filter_eq_nil.mpr
    exact fun v hv e => hne (e.trans (hx z v hv))
  split
  next h =>
    rw [Finset.sum_eq_single_of_mem ⟨t,h⟩ (Finset.mem_univ _)]
    · change (x ⟨t,h⟩).filter (fun v => t = tag v) = x ⟨t,h⟩
      exact Multiset.filter_eq_self.mpr fun v hv => (hx ⟨t,h⟩ v hv).symm
    · exact fun z _ hn => hz z fun he => hn (Subtype.ext he.symm)
  next h =>
    refine Finset.sum_eq_zero fun z _ => hz z ?_
    intro he
    exact h (he.symm ▸ z.property)

private theorem taggedMap_surjective (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (ho : ∀ t ∈ u, ∀ y : Shape d, mass y = deg t → ∃ v, tag v = t ∧ wt v = y) :
    Function.Surjective (taggedMap tag wt deg ht u) := by
  intro y
  choose x hx hw using fun t : ↥u.toFinset =>
    lift_tag_block tag wt t.val (deg t.val) (ho t.val (Multiset.mem_toFinset.mp t.property))
      (y t).val (y t).property.2
  have htag : (∑ z, x z).map tag = u := by
    apply Multiset.ext.mpr
    intro t
    rw [Multiset.count_map]
    change (tagPart tag t (∑ z, x z)).card = u.count t
    rw [tagPart_assemble tag u x hx t]
    split
    next h =>
      have hc := congrArg Multiset.card (hw ⟨t,h⟩)
      rw [Multiset.card_map] at hc
      exact hc.trans (y ⟨t,h⟩).property.1
    next h =>
      exact (Multiset.count_eq_zero_of_notMem (fun ht => h (Multiset.mem_toFinset.mpr ht))).symm
  refine ⟨⟨∑ z, x z, htag⟩, ?_⟩
  funext t
  apply Subtype.ext
  change (tagPart tag t.val (∑ z, x z)).map wt = (y t).val
  rw [tagPart_assemble tag u x hx t.val, dite_eq_left t.property]
  exact hw t

/-- Regrouping only needs the lifting hypothesis on tags present in u. -/
noncomputable def taggedEquiv (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (hi : Function.Injective (fun v => (tag v, wt v)))
    (ho : ∀ t ∈ u, ∀ y : Shape d, mass y = deg t → ∃ v, tag v = t ∧ wt v = y) :
    {s : Multiset β // s.map tag = u} ≃
      ProdLabel (fun t : ↥u.toFinset => u.count t.val) (fun t => deg t.val) d :=
  Equiv.ofBijective (taggedMap tag wt deg ht u)
    ⟨taggedMap_injective tag wt deg ht u hi, taggedMap_surjective tag wt deg ht u ho⟩

theorem taggedEquiv_weight (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (hi : Function.Injective (fun v => (tag v, wt v)))
    (ho : ∀ t ∈ u, ∀ y : Shape d, mass y = deg t → ∃ v, tag v = t ∧ wt v = y)
    (s : {s : Multiset β // s.map tag = u}) :
    (s.val.map wt).sum =
      prodWt (fun t : ↥u.toFinset => u.count t.val) (fun t => deg t.val)
        (taggedEquiv tag wt deg ht u hi ho s) := by
  let W : Multiset β →+ Shape d :=
    { toFun := fun x => (x.map wt).sum
      map_zero' := by simp
      map_add' := fun x y => by rw [Multiset.map_add, Multiset.sum_add] }
  exact (congrArg W (tagPart_sum tag u s).symm).trans
    (map_sum W (fun t : ↥u.toFinset => tagPart tag t.val s.val) Finset.univ)

/-- The signed Weyl sum on a fixed tag profile is nonnegative. -/
theorem tagged_schur_nonneg (tag : β → ι) (wt : β → Shape d) (deg : ι → ℕ)
    (ht : ∀ v, mass (wt v) = deg (tag v)) (u : Multiset ι)
    (hi : Function.Injective (fun v => (tag v, wt v)))
    (ho : ∀ t ∈ u, ∀ y : Shape d, mass y = deg t → ∃ v, tag v = t ∧ wt v = y)
    (l : Shape d) (hl : Antitone l) :
    0 ≤ ∑ σ : Perm d, (Equiv.Perm.sign σ : ℤ) *
      (Nat.card {s : {s : Multiset β // s.map tag = u} //
        ∀ i, ((s.val.map wt).sum i : ℤ) = shifted l i + (σ i).val} : ℤ) := by
  refine le_of_le_of_eq (prod_schur_nonneg (fun t : ↥u.toFinset => u.count t.val)
    (fun t => deg t.val) l hl) ?_
  symm
  refine Finset.sum_congr rfl fun σ _ => congrArg
    (fun n : ℕ => (Equiv.Perm.sign σ : ℤ) * (n : ℤ)) ?_
  apply Nat.card_congr
  refine Equiv.subtypeEquiv (taggedEquiv tag wt deg ht u hi ho) fun s => ?_
  rw [taggedEquiv_weight tag wt deg ht u hi ho s]

end FixedRank.Layers
