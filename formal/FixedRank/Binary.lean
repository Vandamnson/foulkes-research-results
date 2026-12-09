import Mathlib.Data.Fintype.Vector
import Mathlib.Data.Fintype.Fin
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Multiset.Filter

namespace FixedRank

/-- The total number of boxes in the diagram with the given row lengths. -/
def binaryWeight {a b : ℕ} (s : Sym (Fin (b + 1)) a) : ℕ :=
  ((s : Multiset (Fin (b + 1))).map Fin.val).sum

/-- Multisets of `outer` row lengths at most `inner` with the given total weight. -/
def binaryCount (outer inner weight : ℕ) : ℕ :=
  (Finset.univ.filter fun s : Sym (Fin (inner + 1)) outer =>
    binaryWeight s = weight).card

variable {a b : ℕ}

private def height (s : Multiset (Fin (b + 1))) (i : ℕ) : ℕ :=
  s.countP fun x => i ≤ x.val

private theorem height_zero (s : Multiset (Fin (b + 1))) : height s 0 = s.card := by
  simp [height]

private theorem height_le (s : Sym (Fin (b + 1)) a) (i : ℕ) : height s.1 i ≤ a :=
  (Multiset.countP_le_card _ _).trans_eq s.2

private theorem height_anti (s : Multiset (Fin (b + 1))) {i j : ℕ} (h : i ≤ j) :
    height s j ≤ height s i := by
  induction s using Multiset.induction_on with
  | empty => simp [height]
  | @cons x s ih =>
    unfold height at *
    rw [Multiset.countP_cons, Multiset.countP_cons]
    split <;> split <;> omega

private theorem height_step (s : Multiset (Fin (b + 1))) (x : Fin (b + 1)) :
    height s x.val = s.count x + height s (x.val + 1) := by
  induction s using Multiset.induction_on with
  | empty => simp [height]
  | @cons y s ih =>
    unfold height at *
    rw [Multiset.countP_cons, Multiset.countP_cons]
    by_cases h : x = y
    · subst y
      rw [Multiset.count_cons_self]
      split <;> split <;> omega
    · rw [Multiset.count_cons_of_ne h]
      have hn : x.val ≠ y.val := fun e => h (Fin.ext e)
      split <;> split <;> omega

private def column (s : Sym (Fin (b + 1)) a) (i : Fin b) : Fin (a + 1) :=
  ⟨height s.1 (i.val + 1), Nat.lt_succ_of_le (height_le s _)⟩

/-- Conjugate the diagram in an `a` by `b` rectangle, retaining its empty columns. -/
def binaryTranspose (s : Sym (Fin (b + 1)) a) : Sym (Fin (a + 1)) b :=
  ⟨Finset.univ.val.map (column s), by simp⟩

/-- The columns of height greater than `j` form an initial segment. -/
private theorem transpose_box (s : Sym (Fin (b + 1)) a) (i j : ℕ) :
    i < height (binaryTranspose s).1 (j + 1) ↔ j < height s.1 (i + 1) := by
  by_cases hi : i < b
  · let t : Fin b := ⟨i, hi⟩
    let F := Finset.univ.filter fun k : Fin b => j + 1 ≤ height s.1 (k.val + 1)
    have hc : height (binaryTranspose s).1 (j + 1) = F.card := by
      change ((Finset.univ : Finset (Fin b)).val.map (column s)).countP
        (fun x => j + 1 ≤ x.val) = _
      rw [Multiset.countP_map]
      rfl
    rw [hc]
    constructor
    · intro big
      by_contra h
      have sub : F ⊆ Finset.Iio t := by
        intro k hk
        have kh := (Finset.mem_filter.mp hk).2
        apply Finset.mem_Iio.mpr
        change k.val < i
        by_contra hi'
        have := height_anti s.1 (show i + 1 ≤ k.val + 1 by omega)
        omega
      have g := Finset.card_le_card sub
      rw [Fin.card_Iio] at g
      exact Nat.not_le_of_lt big g
    · intro big
      have sub : Finset.Iic t ⊆ F := by
        intro k hk
        have g := Finset.mem_Iic.mp hk
        change k.val ≤ i at g
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,
          Nat.le_trans big (height_anti s.1 (Nat.succ_le_succ g))⟩
      have g := Finset.card_le_card sub
      rw [Fin.card_Iic] at g
      exact g
  · have le := height_le (binaryTranspose s) (j + 1)
    have hz : height s.1 (i + 1) = 0 := by
      apply Multiset.countP_eq_zero.mpr
      intro y _
      have := y.isLt
      omega
    omega

@[simp] theorem binaryTranspose_transpose (s : Sym (Fin (b + 1)) a) :
    binaryTranspose (binaryTranspose s) = s := by
  have he : ∀ i : ℕ, height (binaryTranspose (binaryTranspose s)).1 i = height s.1 i := by
    intro i
    cases i with
    | zero => rw [height_zero, height_zero, (binaryTranspose (binaryTranspose s)).2, s.2]
    | succ i =>
      exact eq_of_forall_lt_iff (fun j =>
        (transpose_box (binaryTranspose s) j i).trans (transpose_box s i j))
  apply Sym.ext
  apply Multiset.ext.mpr
  intro x
  have ha := height_step (binaryTranspose (binaryTranspose s)).1 x
  have hb := height_step s.1 x
  rw [he, he] at ha
  exact Nat.add_right_cancel (ha.symm.trans hb)

private theorem sum_row (x : Fin (b + 1)) :
    (∑ i : Fin b, if i.val + 1 ≤ x.val then 1 else 0) = x.val := by
  rw [← Finset.sum_filter]
  by_cases h : x.val < b
  · let y : Fin b := ⟨x.val, h⟩
    have hF : (Finset.univ.filter fun i : Fin b => i.val + 1 ≤ x.val) = Finset.Iio y := by
      ext i
      simp [y, Fin.lt_def, Nat.succ_le_iff]
    rw [hF]
    simp [Fin.card_Iio, y]
  · have hF : (Finset.univ.filter fun i : Fin b => i.val + 1 ≤ x.val) = Finset.univ := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      exact (Nat.succ_le_of_lt i.isLt).trans (Nat.le_of_not_lt h)
    rw [hF]
    have g : x.val = b := by omega
    simp [g]

private theorem sum_height (s : Multiset (Fin (b + 1))) :
    (∑ i : Fin b, height s (i.val + 1)) = (s.map Fin.val).sum := by
  induction s using Multiset.induction_on with
  | empty => simp [height]
  | @cons x s ih =>
    simp only [height, Multiset.countP_cons] at *
    rw [Finset.sum_add_distrib, ih, sum_row, Multiset.map_cons, Multiset.sum_cons, Nat.add_comm]

@[simp] theorem binaryWeight_transpose (s : Sym (Fin (b + 1)) a) :
    binaryWeight (binaryTranspose s) = binaryWeight s := by
  change (((Finset.univ : Finset (Fin b)).val.map (column s)).map Fin.val).sum = _
  rw [Multiset.map_map]
  exact sum_height s.1

/-- Hermite reciprocity for binary weight multiplicities, by conjugating rectangles. -/
theorem binaryCount_swap (a b r : ℕ) : binaryCount a b r = binaryCount b a r := by
  unfold binaryCount
  refine Finset.card_bij' (fun s _ => binaryTranspose s) (fun t _ => binaryTranspose t)
    ?_ ?_ ?_ ?_ <;> simp

end FixedRank
