import Mathlib.Data.List.Sort
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace FixedRank.DegreePad
open Finset
variable {α : Type*} [BEq α] [LawfulBEq α]

theorem stubs [DecidableEq α] (κ : α → ℕ) (d : α → ℕ) (s : Finset α) :
    ∃ l : List α, l.length = ∑ i ∈ s, d i ∧
      (∀ i, l.count i = if i ∈ s then d i else 0) ∧
      (∀ c, (l.map κ).count c = ∑ i ∈ s, if c = κ i then d i else 0) := by
  induction s using Finset.induction_on with
  | empty => exact ⟨[],by simp⟩
  | @insert i s hi ih =>
    obtain ⟨l,hl,h1,h2⟩ := ih
    refine ⟨List.replicate (d i) i ++ l,by simp [hl,hi],?_,?_⟩
    · intro j
      rw [List.count_append,List.count_replicate,h1]
      by_cases h : j = i
      · subst j; simp [hi]
      · simp [h,Ne.symm h]
    · intro c
      rw [List.map_append,List.map_replicate,List.count_append,List.count_replicate,h2,
        sum_insert hi]
      by_cases h : c = κ i
      · simp [h]
      · simp [h,Ne.symm h]

theorem spread [Fintype α] (κ : α → ℕ) (d : α → ℕ) {t : ℕ}
    (ht : ∑ i, d i = 2*t) (hc : ∀ c, (∑ i, if c = κ i then d i else 0) ≤ t) :
    ∃ l : List α, l.Pairwise (fun x y => κ x ≤ κ y) ∧ l.length = 2*t ∧
      (∀ i, l.count i = d i) ∧ (∀ c, (l.map κ).count c ≤ t) := by
  classical
  obtain ⟨l,hl,h1,h2⟩ := stubs κ d univ
  let le := fun x y => decide (κ x ≤ κ y)
  have hperm := List.mergeSort_perm l le
  refine ⟨l.mergeSort le,?_,hperm.length_eq.trans (hl.trans ht),?_,?_⟩
  · have htrans : ∀ a b c, le a b → le b c → le a c := by
      simp only [le,decide_eq_true_eq]
      exact fun _ _ _ => Nat.le_trans
    have htotal : ∀ a b, le a b || le b a := by
      simp only [le,Bool.or_eq_true,decide_eq_true_eq]
      exact fun _ _ => Nat.le_total _ _
    simpa only [le,decide_eq_true_eq] using List.pairwise_mergeSort htrans htotal l
  · intro i
    rw [hperm.count_eq i,h1,ite_eq_left (mem_univ _)]
  · intro c
    rw [(hperm.map κ).count_eq c,h2]
    exact hc c

end FixedRank.DegreePad
