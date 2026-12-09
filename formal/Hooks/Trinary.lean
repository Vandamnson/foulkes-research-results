import FixedRank.Binary
import Mathlib.Data.Fin.Embedding
import Mathlib.Data.Multiset.AddSub

/-! A marked Ferrers transpose for the binary exterior factor.
Merge a multiset of ordinary lengths and a subset of distinct lengths
into one rectangle. The marks are lengths occurring among the rows,
excluding the full width but allowing zero. Transposition carries each
mark c to the number of rows strictly longer than c. On the support
of the rectangle this operation is its own inverse after transposing. -/

namespace FixedRank.Hooks
open Finset
noncomputable section
variable {m n j : ℕ}

abbrev Marks (m j : ℕ) := {t : Finset (Fin m) // t.card = j}
abbrev Trinary (m n j : ℕ) := Sym (Fin (m+1)) (n-j) × Marks m j

def markedWeight (x : Trinary m n j) : ℕ :=
  binaryWeight x.1 + ∑ i ∈ x.2.val, i.val

/-- The marks are distinct row lengths. Every marked length occurs,
and a selected row cannot fill the entire width. -/
abbrev MarkedRect (m n j : ℕ) :=
  {x : Sym (Fin (m+1)) n × Finset (Fin (m+1)) //
    x.2.card = j ∧ ∀ c ∈ x.2, c.val < m ∧ c ∈ x.1.1}

private def above (s : Sym (Fin (m+1)) n) (c : Fin (m+1)) : Fin (n+1) :=
  ⟨s.1.countP (fun x => c.val+1 ≤ x.val),
    Nat.lt_succ_of_le ((Multiset.countP_le_card _ _).trans_eq s.2)⟩

private theorem rows_anti (s : Multiset (Fin (m+1))) {i k : ℕ} (h : i ≤ k) :
    s.countP (fun x => k+1 ≤ x.val) ≤ s.countP (fun x => i+1 ≤ x.val) := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih =>
    rw [Multiset.countP_cons, Multiset.countP_cons]
    split <;> split <;> omega

private theorem above_lt (s : Sym (Fin (m+1)) n) {c : Fin (m+1)}
    (hc : c ∈ s.1) : (above s c).val < n := by
  have h : (above s c).val < s.1.card := by
    change s.1.countP (fun x => c.val+1 ≤ x.val) < s.1.card
    obtain ⟨r, hr⟩ := Multiset.exists_cons_of_mem hc
    rw [hr, Multiset.countP_cons_of_neg _ (by omega), Multiset.card_cons]
    exact Nat.lt_succ_of_le (Multiset.countP_le_card _ _)
  exact h.trans_eq s.2

private theorem above_mem (s : Sym (Fin (m+1)) n) {c : Fin (m+1)}
    (hc : c.val < m) : above s c ∈ (binaryTranspose s).1 := by
  change above s c ∈ (univ : Finset (Fin m)).val.map (fun k => above s k.castSucc)
  exact Multiset.mem_map.mpr ⟨(⟨c.val,hc⟩ : Fin m), mem_univ_val _, rfl⟩

private theorem edge_step (s : Sym (Fin (m+1)) n) {c : Fin (m+1)}
    (hc : c ∈ s.1) (k : Fin m) :
    (above s c).val + 1 ≤ (above s k.castSucc).val ↔ k.val < c.val := by
  change s.1.countP (fun x => c.val+1 ≤ x.val) + 1 ≤
    s.1.countP (fun x => k.val+1 ≤ x.val) ↔ _
  constructor
  · intro h
    by_contra hn
    have := rows_anti s.1 (le_of_not_gt hn)
    omega
  · intro h
    obtain ⟨r, hr⟩ := Multiset.exists_cons_of_mem hc
    rw [hr, Multiset.countP_cons_of_neg _ (by omega),
      Multiset.countP_cons_of_pos (p := fun x : Fin (m+1) => k.val+1 ≤ x.val) r (a := c) h]
    exact Nat.succ_le_succ (rows_anti r h.le)

private theorem above_twice (s : Sym (Fin (m+1)) n) {c : Fin (m+1)}
    (h : c.val < m ∧ c ∈ s.1) : above (binaryTranspose s) (above s c) = c := by
  let z : Fin m := ⟨c.val,h.1⟩
  have hf : (univ.filter fun k : Fin m =>
      (above s c).val + 1 ≤ (above s k.castSucc).val) = Iio z := by
    ext k
    rw [mem_filter, mem_Iio, and_iff_right (mem_univ _)]
    exact edge_step s h.2 k
  apply Fin.ext
  change ((univ : Finset (Fin m)).val.map (fun k => above s k.castSucc)).countP
    (fun v => (above s c).val + 1 ≤ v.val) = c.val
  rw [Multiset.countP_map]
  exact (congrArg Finset.card hf).trans (by simp [z])

private def rectTranspose (x : MarkedRect m n j) : MarkedRect n m j :=
  ⟨(binaryTranspose x.val.1, x.val.2.image (above x.val.1)), by
    constructor
    · have hi : Set.InjOn (above x.val.1) (x.val.2 : Set (Fin (m+1))) := by
        intro c hc k hk he
        exact (above_twice x.val.1 (x.property.2 c hc)).symm.trans
          ((congrArg (above (binaryTranspose x.val.1)) he).trans
            (above_twice x.val.1 (x.property.2 k hk)))
      exact (card_image_of_injOn hi).trans x.property.1
    · intro k hk
      obtain ⟨c, hc, rfl⟩ := mem_image.mp hk
      have hv := x.property.2 c hc
      exact ⟨above_lt _ hv.2, above_mem _ hv.1⟩⟩

private theorem rectTranspose_twice (x : MarkedRect m n j) :
    rectTranspose (rectTranspose x) = x := by
  apply Subtype.ext
  refine Prod.ext (binaryTranspose_transpose x.val.1) ?_
  change (x.val.2.image (above x.val.1)).image (above (binaryTranspose x.val.1)) = x.val.2
  rw [image_image]
  refine Eq.trans ?_ (Finset.image_id (s := x.val.2))
  apply Finset.image_congr
  intro c hc
  exact above_twice _ (x.property.2 c hc)

/-- Attach the selected lengths and remember their positions on the boundary. -/
private def merge (hn : j ≤ n) (x : Trinary m n j) : MarkedRect m n j := by
  let M := x.2.val.map Fin.castSuccEmb
  have hc : M.card = j := (Finset.card_map _).trans x.2.property
  have hs : (x.1.1 + M.val).card = n := by
    rw [Multiset.card_add, x.1.2, Finset.card_val, hc, Nat.sub_add_cancel hn]
  refine ⟨(⟨x.1.1 + M.val, hs⟩, M), hc, ?_⟩
  intro c h
  refine ⟨?_, Multiset.mem_add.mpr (.inr h)⟩
  obtain ⟨i, _, rfl⟩ := Finset.mem_map.mp h
  exact i.isLt

private theorem merge_bijective (hn : j ≤ n) : Function.Bijective (merge (m := m) hn) := by
  constructor
  · intro x y e
    have ht : x.2.val.map Fin.castSuccEmb = y.2.val.map Fin.castSuccEmb :=
      congrArg (fun z : MarkedRect m n j => z.val.2) e
    have hs : x.1.1 + (x.2.val.map Fin.castSuccEmb).val =
        y.1.1 + (y.2.val.map Fin.castSuccEmb).val :=
      congrArg (fun z : MarkedRect m n j => z.val.1.1) e
    rw [ht] at hs
    exact Prod.ext (Sym.ext (add_right_cancel hs)) (Subtype.ext (Finset.map_injective _ ht))
  · intro x
    have hm : x.val.2 ⊆ univ.image (Fin.castSuccEmb : Fin m ↪ Fin (m+1)) := by
      intro c hc
      exact mem_image.mpr ⟨⟨c.val, (x.property.2 c hc).1⟩, mem_univ _, rfl⟩
    obtain ⟨t, ht⟩ := Finset.subset_univ_image_iff.mp hm
    have he : t.map Fin.castSuccEmb = x.val.2 := (Finset.map_eq_image _ _).trans ht
    have htc : t.card = j := (Finset.card_map _).symm.trans
      ((congrArg Finset.card he).trans x.property.1)
    have hle : x.val.2.val ≤ x.val.1.1 :=
      (Multiset.le_iff_subset x.val.2.nodup).mpr fun c hc => (x.property.2 c hc).2
    have hcard : (x.val.1.1 - x.val.2.val).card = n-j := by
      rw [Multiset.card_sub hle, x.val.1.2, Finset.card_val, x.property.1]
    refine ⟨(⟨x.val.1.1 - x.val.2.val, hcard⟩, ⟨t, htc⟩), ?_⟩
    apply Subtype.ext
    refine Prod.ext (Sym.ext ?_) he
    change x.val.1.1 - x.val.2.val + (t.map Fin.castSuccEmb).val = x.val.1.1
    rw [he, Multiset.sub_add_cancel hle]

private def mergeEquiv (hn : j ≤ n) : Trinary m n j ≃ MarkedRect m n j :=
  Equiv.ofBijective (merge hn) (merge_bijective hn)

private theorem merge_weight (hn : j ≤ n) (x : Trinary m n j) :
    binaryWeight (mergeEquiv hn x).val.1 = markedWeight x := by
  change ((x.1.1 + (x.2.val.map Fin.castSuccEmb).val).map Fin.val).sum = _
  rw [Multiset.map_add, Multiset.sum_add, Finset.map_val, Multiset.map_map]
  rfl

/-- The two orientations have equal binary multiplicities in every weight. -/
def trinaryEquiv (hm : j ≤ m) (hn : j ≤ n) : Trinary m n j ≃ Trinary n m j :=
  (mergeEquiv hn).trans
    ((⟨rectTranspose, rectTranspose, rectTranspose_twice, rectTranspose_twice⟩ :
      MarkedRect m n j ≃ MarkedRect n m j).trans (mergeEquiv hm).symm)

theorem trinaryEquiv_weight (hm : j ≤ m) (hn : j ≤ n) (x : Trinary m n j) :
    markedWeight (trinaryEquiv hm hn x) = markedWeight x := by
  have he : mergeEquiv hm (trinaryEquiv hm hn x) = rectTranspose (mergeEquiv hn x) :=
    (mergeEquiv hm).apply_symm_apply _
  rw [← merge_weight hm, he]
  exact (binaryWeight_transpose (mergeEquiv hn x).val.1).trans (merge_weight hn x)

end
end FixedRank.Hooks
