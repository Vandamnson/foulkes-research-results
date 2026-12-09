import FixedRank.Weights
import FixedRank.Binary
import BinaryBridge.Path
import Mathlib.Data.List.Sort
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Tactic.FinCases

/-! Encode a three-letter configuration by its second-coordinate
partition and an ordered composition of the third coordinate. Sort
by the second coordinate alone. Ties cause no ambiguity in decoding. -/
namespace FixedRank.BinarySource
open BinaryBridge
variable {a b : ℕ} {l : Shape 2}

def pick (b : ℕ) (v : Shape 2) : Fin (b+1) :=
  ⟨min (v 1) b,Nat.lt_succ_of_le (min_le_right _ _)⟩

theorem pick_eq {v : Shape 2} (h : mass v = b) : (pick b v).val = v 1 :=
  min_eq_left ((slot_le_mass v 1).trans_eq h)

theorem recover_row {v w : Shape 2} (hv : mass v = b) (hw : mass w = b)
    (h1 : pick b v = pick b w) (h2 : v 2 = w 2) : v = w := by
  have he := congrArg Fin.val h1
  rw [pick_eq hv,pick_eq hw] at he
  rw [mass,Fin.sum_univ_three] at hv hw
  funext i
  fin_cases i
  · change v 0 = w 0; omega
  · exact he
  · exact h2

theorem ordered (b : ℕ) (s : Multiset (Shape 2)) :
    ∃ w : List (Shape 2), (w : Multiset (Shape 2)) = s ∧
      (w.map (pick b)).Pairwise (· ≤ ·) := by
  let le := fun x y => decide (pick b x ≤ pick b y)
  have htrans : ∀ x y z, le x y → le y z → le x z := by
    simp only [le,decide_eq_true_eq]
    exact fun _ _ _ => le_trans
  have htotal : ∀ x y, le x y || le y x := by
    simp only [le,Bool.or_eq_true,decide_eq_true_eq]
    exact fun _ _ => le_total _ _
  refine ⟨s.toList.mergeSort le, (Multiset.coe_eq_coe.mpr
    (List.mergeSort_perm _ _)).trans (Multiset.coe_toList s),?_⟩
  rw [List.pairwise_map]
  simpa only [le,decide_eq_true_eq] using List.pairwise_mergeSort htrans htotal s.toList

theorem component_sum (s : Multiset (Shape 2)) (i : Fin 3) :
    (s.map (fun v => v i)).sum = s.sum i := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons x xs ih => simp [ih]

abbrev Config3 (a b : ℕ) (l : Shape 2) := {s : Multiset (Shape 2) //
  s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ ∀ i, (s.sum i : ℤ) = l i}

abbrev Bin (a b r : ℕ) := {u : Sym (Fin (b+1)) a // binaryWeight u = r}

theorem binary_record (s : Config3 a b l) :
    ∃ u : Bin a b (l 1), u.val.val = s.val.map (pick b) := by
  let u : Sym (Fin (b+1)) a := Sym.mk (s.val.map (pick b))
    ((Multiset.card_map _ _).trans s.property.1)
  refine ⟨⟨u,?_⟩,rfl⟩
  change ((s.val.map (pick b)).map Fin.val).sum = l 1
  have he : (s.val.map (pick b)).map Fin.val = s.val.map (fun v => v 1) := by
    rw [Multiset.map_map]
    exact Multiset.map_congr rfl fun v hv => pick_eq (s.property.2.1 v hv)
  rw [he,component_sum]
  exact Nat.cast_injective (s.property.2.2 1)

theorem ordered_record (s : Config3 a b l) (w : List (Shape 2))
    (hw : (w : Multiset (Shape 2)) = s.val) :
    ∃ y : Word (l 2) a (l 2), y.val = w.map (fun v => v 2) := by
  have hs : (w.map (fun v => v 2)).sum = l 2 := by
    have he : s.val.sum 2 = l 2 := Nat.cast_injective (s.property.2.2 2)
    rw [← component_sum,← hw,Multiset.map_coe] at he
    exact he
  refine ⟨⟨_,?_,?_,hs⟩,rfl⟩
  · rw [List.length_map,← Multiset.coe_card,hw,s.property.1]
  · intro x hx
    exact (List.le_sum_of_mem hx).trans_eq hs

theorem recover_list {w z : List (Shape 2)}
    (hw : ∀ v ∈ w, mass v = b) (hz : ∀ v ∈ z, mass v = b)
    (h1 : w.map (pick b) = z.map (pick b))
    (h2 : w.map (fun v => v 2) = z.map (fun v => v 2)) : w = z := by
  induction w generalizing z with
  | nil => simpa using h1.symm
  | cons v w ih =>
    cases z with
    | nil => simp at h1
    | cons u z =>
      obtain ⟨hv,hw⟩ := List.forall_mem_cons.mp hw
      obtain ⟨hu,hz⟩ := List.forall_mem_cons.mp hz
      obtain ⟨hv1,h1⟩ := List.cons.inj h1
      obtain ⟨hv2,h2⟩ := List.cons.inj h2
      exact congrArg₂ List.cons (recover_row hv hu hv1 hv2) (ih hw hz h1 h2)

theorem source (a b : ℕ) (l : Shape 2) :
    weightCount a b (d:=2) (fun i => l i) ≤
      binaryCount a b (l 1) * Nat.card (Word (l 2) a (l 2)) := by
  choose w hw hsort using fun s : Config3 a b l => ordered b s.val
  choose u hu using fun s : Config3 a b l => binary_record s
  choose y hy using fun s : Config3 a b l => ordered_record s (w s) (hw s)
  let f := fun s : Config3 a b l => (u s,y s)
  have hinj : Function.Injective f := by
    intro s t he
    have h₁ : u s = u t := congrArg Prod.fst he
    have h₂ : y s = y t := congrArg Prod.snd he
    have hp : ((w s).map (pick b)).Perm ((w t).map (pick b)) := by
      apply Multiset.coe_eq_coe.mp
      rw [← Multiset.map_coe,← Multiset.map_coe,hw,hw,← hu,← hu,h₁]
    have ht : (w s).map (fun v => v 2) = (w t).map (fun v => v 2) := by
      rw [← hy,← hy,h₂]
    have hm (s : Config3 a b l) (v : Shape 2) (hv : v ∈ w s) : mass v = b :=
      s.property.2.1 v (by rw [← hw]; exact Multiset.mem_coe.mpr hv)
    have heq := recover_list (hm s) (hm t) (hp.eq_of_pairwise' (hsort s) (hsort t)) ht
    exact Subtype.ext (by rw [← hw s,← hw t,heq])
  have hc : Nat.card (Bin a b (l 1)) = binaryCount a b (l 1) := by
    unfold Bin binaryCount
    rw [Nat.card_eq_fintype_card,Fintype.card_subtype]
  have h := Nat.card_le_card_of_injective f hinj
  rw [Nat.card_prod,hc] at h
  exact h

end FixedRank.BinarySource
