import Boundary.Perm
import Boundary.Support
import Boundary.Erase

/-! The surviving boundary equations, after deleting positions 0 and 2
and values 1 and 0, are the ordinary shifted weight equations for the
smaller quadratic plethysm. -/

namespace FixedRank.Boundary
open Layers
variable {d a : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}
  {ρ : Equiv.Perm (Fin (d+1))}

def edgeShape (l : Shape (d+2)) : Shape d :=
  Fin.cons (l 1 + 1) (tail (tail (tail l)))

def edgeDegree (a : ℕ) (l : Shape (d+2)) : ℕ := a + 2 - l 2

@[simp] theorem edgeShape_zero (l : Shape (d+2)) : edgeShape l 0 = l 1 + 1 := by
  simp [edgeShape]

@[simp] theorem edgeShape_succ (l : Shape (d+2)) (i : Fin d) :
    edgeShape l i.succ = l i.succ.succ.succ := by
  simp [edgeShape, tail]

theorem edgeShape_antitone (hl : Antitone l) : Antitone (edgeShape l) := by
  intro i j hij
  cases i using Fin.cases with
  | zero =>
    cases j using Fin.cases with
    | zero => exact le_rfl
    | succ j =>
      rw [edgeShape_succ, edgeShape_zero]
      have hj : (1 : Fin (d+3)) ≤ j.succ.succ.succ := by
        rw [← Fin.succ_zero_eq_one]
        exact Fin.succ_le_succ_iff.mpr (Fin.zero_le _)
      exact (hl hj).trans (Nat.le_succ _)
  | succ i =>
    cases j using Fin.cases with
    | zero => exact (Nat.not_succ_le_zero i.val hij).elim
    | succ j =>
      rw [edgeShape_succ, edgeShape_succ]
      exact hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr hij))

private theorem edge_tail_mass (l : Shape (d+2)) :
    mass (tail l) = l 1 + (l 2 + mass (tail (tail (tail l)))) := by
  have h₁ : tail l 0 = l 1 := by rw [tail, Fin.succ_zero_eq_one]
  have h₂ : tail (tail l) 0 = l 2 := by
    simp only [tail, Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
  rw [mass_tail (tail l), mass_tail (tail (tail l)), h₁, h₂]

theorem edgeDegree_add (ht : mass (tail l) + l 2 = 2*a+3) :
    edgeDegree a l + l 2 = a+2 := by
  have := edge_tail_mass l
  unfold edgeDegree
  omega

theorem edge_isShape (hl : Antitone l) (ht : mass (tail l) + l 2 = 2*a+3) :
    IsShape (edgeDegree a l) 2 (edgeShape l) := by
  refine ⟨edgeShape_antitone hl, ?_⟩
  have htail : tail (edgeShape l) = tail (tail (tail l)) := funext (edgeShape_succ l)
  change mass (edgeShape l) = edgeDegree a l * 2
  rw [mass_tail (edgeShape l), edgeShape_zero, htail]
  have := edgeDegree_add ht
  have := edge_tail_mass l
  omega

theorem hit_edge_iff (hmin : ∀ v ∈ s, 2 ≤ mass v) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) :
    Hit a l s (edgePerm ρ) ↔
      s.sum 1 = 0 ∧ s.card = edgeDegree a l ∧ (∀ v ∈ s, mass v = 2) ∧
      ∀ i : Fin (d+1), cut s.sum i + i.val = edgeShape l i + (ρ i).val := by
  constructor
  · intro h
    have h₀ : edgePerm ρ 0 ≠ 0 := by simp
    have h₁ : edgePerm ρ 1 ≠ 0 := by rw [edgePerm_one]; exact Fin.succ_ne_zero _
    obtain ⟨_, _, hz, hc, hm⟩ := edge_support hmin hl ht h h₀ h₁
    refine ⟨hz, by unfold edgeDegree; omega, hm, ?_⟩
    intro i
    cases i using Fin.cases with
    | zero =>
      have he := h.pos (i := (0 : Fin (d+2)).succ) h₁
      rw [bounds_succ, Fin.succ_zero_eq_one, edgePerm_one, Fin.val_one] at he
      simp only [Fin.val_succ] at he
      rw [cut_zero, edgeShape_zero, Fin.val_zero]
      omega
    | succ i =>
      have hp : edgePerm ρ i.succ.succ.succ ≠ 0 := by
        rw [edgePerm_later]
        exact Fin.succ_ne_zero _
      have he := h.pos hp
      rw [bounds_succ, edgePerm_later] at he
      simp only [Fin.val_succ] at he
      rw [cut_succ, edgeShape_succ, Fin.val_succ]
      omega
  · rintro ⟨hz, hc, hm, he⟩ i
    cases i using Fin.cases with
    | zero =>
      rw [bounds_zero, edgePerm_zero, Fin.val_one]
      have hmass : mass s.sum = s.card * 2 := total_mass (d := d+1) (s := s) hm
      have := edgeDegree_add ht
      omega
    | succ i =>
      rw [bounds_succ]
      cases i using Fin.cases with
      | zero =>
        have h := he 0
        rw [cut_zero, edgeShape_zero, Fin.val_zero] at h
        rw [Fin.succ_zero_eq_one, edgePerm_one, Fin.val_one]
        simp only [Fin.val_succ]
        omega
      | succ i =>
        cases i using Fin.cases with
        | zero =>
          rw [Fin.succ_zero_eq_one, Fin.succ_one_eq_two, edgePerm_two, Fin.val_zero, hz,
            show (2 : Fin (d+3)).val = 2 by rfl]
          omega
        | succ i =>
          have h := he i.succ
          rw [cut_succ, edgeShape_succ, Fin.val_succ] at h
          rw [edgePerm_later]
          simp only [Fin.val_succ]
          omega

end FixedRank.Boundary
