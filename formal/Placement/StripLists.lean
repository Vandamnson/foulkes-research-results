import Errors.Control
import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.Data.Fintype.Sigma

/-! Strip tests of bounded total degree reduce to a finite family of
compositions, since zero strips act as the identity. -/
namespace FixedRank.Placement
open Errors Finset
noncomputable section

theorem timesH_zero {d : ℕ} (F : Exponent d → ℤ) : timesH 0 F = F := by
  funext p
  unfold timesH
  have hz : (0 : Shape d) ∈ monomials d 0 := (mem_monomials _).mpr (by simp [mass])
  rw [sum_eq_single_of_mem _ hz]
  · simp
  · intro w hw hne
    have he := (mem_monomials w).mp hw
    exact (hne (funext fun i => Nat.eq_zero_of_le_zero ((slot_le_mass w i).trans_eq he))).elim

theorem strips_filter (d : ℕ) (L : List ℕ) :
    strips d (L.filter (fun j => decide (0 < j))) = strips d L := by
  induction L with
  | nil => rfl
  | cons j L ih =>
    cases j with
    | zero => rw [List.filter_cons_of_neg (by simp), ih, strips, timesH_zero]
    | succ j =>
      rw [List.filter_cons_of_pos (by simp)]
      exact congrArg (timesH (j+1)) ih

theorem sum_filter_pos (L : List ℕ) :
    (L.filter (fun j => decide (0 < j))).sum = L.sum := by
  induction L with
  | nil => rfl
  | cons j L ih =>
    cases j with
    | zero => rw [List.filter_cons_of_neg (by simp), ih, List.sum_cons, Nat.zero_add]
    | succ j =>
      rw [List.filter_cons_of_pos (by simp), List.sum_cons, List.sum_cons, ih]

def shortLists (N : ℕ) : Finset (List ℕ) :=
  univ.image (fun z : Σ i : Fin (N+1), Composition i.val => z.2.blocks)

theorem mem_shortLists (N : ℕ) (L : List ℕ) :
    L ∈ shortLists N ↔ L.sum ≤ N ∧ ∀ j ∈ L, 0 < j := by
  rw [shortLists, mem_image]
  constructor
  · rintro ⟨⟨i,c⟩, _, rfl⟩
    exact ⟨c.blocks_sum.le.trans (Nat.le_of_lt_succ i.isLt), fun _ hj => c.blocks_pos hj⟩
  · rintro ⟨hs, hp⟩
    let i : Fin (N+1) := ⟨L.sum, Nat.lt_succ_of_le hs⟩
    let c : Composition i.val := ⟨L, fun hj => hp _ hj, rfl⟩
    exact ⟨⟨i,c⟩, mem_univ _, rfl⟩

@[simp] theorem nil_mem_shortLists (N : ℕ) : [] ∈ shortLists N := by
  simp [mem_shortLists]

theorem filter_mem_shortLists {N : ℕ} {L : List ℕ} (h : L.sum ≤ N) :
    L.filter (fun j => decide (0 < j)) ∈ shortLists N := by
  rw [mem_shortLists, sum_filter_pos]
  exact ⟨h, fun _ hj => of_decide_eq_true (List.mem_filter.mp hj).2⟩

end
end FixedRank.Placement
