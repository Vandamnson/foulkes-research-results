import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring

/-! Two labelled cells for each pair of indices. Switching the
two right labels encodes one bit, preserving both degree totals. -/
namespace FixedRank.TripleCode
open Finset
abbrev Cells (L : ℕ) := (Fin L × Fin L) × Bool
abbrev Code (L : ℕ) := Fin L × Fin L → Bool
variable {L : ℕ}

def left (z : Cells L) : ℕ :=
  2 * (if z.2 then 4*L-z.1.1.val else z.1.1.val+1)

def right (e : Code L) (z : Cells L) : ℕ :=
  2 * (if xor z.2 (e z.1) then 3*L-z.1.2.val else L+z.1.2.val+1)

theorem cells_card (L : ℕ) : Fintype.card (Cells L) = 2*L^2 := by
  simp [Cells,Fintype.card_prod,sq,mul_comm]

theorem code_card (L : ℕ) : Fintype.card (Code L) = 2^(L^2) := by
  simp [Code,Fintype.card_prod,sq]

theorem left_even (z : Cells L) : Even (left z) := even_two_mul _

theorem right_even (e : Code L) (z : Cells L) : Even (right e z) := even_two_mul _

theorem left_pos (z : Cells L) : 0 < left z := by
  unfold left
  split <;> omega

theorem right_pos (e : Code L) (z : Cells L) : 0 < right e z := by
  unfold right
  split <;> omega

theorem left_le (z : Cells L) : left z ≤ 8*L := by
  unfold left
  split <;> omega

theorem right_le (e : Code L) (z : Cells L) : right e z ≤ 8*L := by
  unfold right
  split <;> omega

theorem left_ne_right (e : Code L) (z w : Cells L) : left z ≠ right e w := by
  unfold left right
  split_ifs <;> omega

private theorem sum_cells (p : Cells L → ℕ)
    (hp : ∀ ij, p (ij,true) + p (ij,false) = 2*(4*L+1)) :
    ∑ z, p z = (2*L^2)*(4*L+1) := by
  rw [Fintype.sum_prod_type]
  simp only [Fintype.sum_bool,hp,sum_const,card_univ,Fintype.card_prod,Fintype.card_fin]
  ring

theorem sum_left (L : ℕ) :
    ∑ z : Cells L, left z = (2*L^2)*(4*L+1) := by
  apply sum_cells
  intro ij
  simp [left]
  omega

theorem sum_right (e : Code L) :
    ∑ z : Cells L, right e z = (2*L^2)*(4*L+1) := by
  apply sum_cells
  intro ij
  cases h : e ij <;> simp [right,h] <;> omega

theorem decode {e f : Code L} (σ : Equiv.Perm (Cells L))
    (hx : ∀ z, left (σ z) = left z) (hy : ∀ z, right e (σ z) = right f z) : e = f := by
  funext ij
  obtain ⟨i,j⟩ := ij
  have hl := hx ((i,j),false)
  have hr := hy ((i,j),false)
  generalize σ ((i,j),false) = z at hl hr
  obtain ⟨⟨p,q⟩,b⟩ := z
  cases b with
  | true =>
    simp [left] at hl
    omega
  | false =>
    simp [left] at hl
    have hpi : p = i := Fin.ext (by omega)
    subst p
    have hq : q = j := by
      apply Fin.ext
      cases h : e (i,q) <;> cases h' : f (i,j) <;> simp [right,h,h'] at hr <;> omega
    subst q
    cases h : e (i,j) <;> cases h' : f (i,j) <;> simp [right,h,h'] at hr ⊢ <;> omega

end FixedRank.TripleCode
