import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity

/-!
# Saddle cells over an arbitrary finite homogeneous monomial alphabet

A `Cell n g` is an exponent vector `v : Fin n → Fin (g+1)` of total degree
`g`, i.e. a degree-`g` monomial in `n` letters. Its `power` at a coordinate
is the exponent there, and its `weight` is the normalized exponent
`power / g`, which lies on the standard simplex when `0 < g`.

We provide:
* `weight_nonneg`, and `weight_sum` (for `0 < g`);
* pure vertices `vertex g i` and `weight_vertices` (for `0 < g`; when
  `g = 0` every weight is `0 / 0 = 0`, so the hypothesis is necessary);
* coordinate permutations `permCell σ`, with the explicit convention
  `(permCell σ k).val i = k.val (σ i)`, and `power_permCell`,
  `weight_permCell`.
-/

namespace FixedRank.Saddle

noncomputable section

variable {n g : ℕ}

/-- Degree-`g` monomials in `n` letters, as bounded exponent vectors. -/
abbrev Cell (n g : ℕ) := {v : Fin n → Fin (g+1) // ∑ i, (v i).val = g}

/-- The exponent of letter `i` in the cell `k`. -/
def power (k : Cell n g) (i : Fin n) : ℕ := (k.val i).val

/-- The normalized exponent of letter `i` in the cell `k`. -/
def weight (k : Cell n g) (i : Fin n) : ℝ := (power k i : ℝ) / (g : ℝ)

theorem power_sum (k : Cell n g) : ∑ i, power k i = g := k.property

theorem power_le (k : Cell n g) (i : Fin n) : power k i ≤ g :=
  Nat.lt_succ_iff.mp (k.val i).isLt

theorem weight_nonneg (k : Cell n g) (i : Fin n) : 0 ≤ weight k i := by
  unfold weight
  positivity

theorem weight_sum (hg : 0 < g) (k : Cell n g) : ∑ i, weight k i = 1 := by
  have hg' : (g : ℝ) ≠ 0 := by exact_mod_cast hg.ne'
  have h : (∑ i, (power k i : ℝ)) = (g : ℝ) := by
    exact_mod_cast power_sum k
  calc ∑ i, weight k i = (∑ i, (power k i : ℝ)) / (g : ℝ) := by
        simp only [weight, Finset.sum_div]
    _ = (g : ℝ) / (g : ℝ) := by rw [h]
    _ = 1 := div_self hg'

/-! ### Pure vertices -/

/-- The pure monomial `x_i ^ g`. -/
def vertex (g : ℕ) (i : Fin n) : Cell n g :=
  ⟨fun j => ⟨if j = i then g else 0, by split_ifs <;> omega⟩, by simp⟩

theorem power_vertex (g : ℕ) (i j : Fin n) :
    power (vertex g i) j = if j = i then g else 0 := rfl

theorem weight_vertex (hg : 0 < g) (i j : Fin n) :
    weight (vertex g i) j = if j = i then 1 else 0 := by
  have hg' : (g : ℝ) ≠ 0 := by exact_mod_cast hg.ne'
  rw [weight, power_vertex]
  split_ifs
  · exact div_self hg'
  · simp

theorem weight_vertices (hg : 0 < g) :
    ∀ i : Fin n, ∃ k : Cell n g, ∀ j, weight k j = if j = i then 1 else 0 :=
  fun i => ⟨vertex g i, weight_vertex hg i⟩

/-! ### Coordinate permutations -/

/-- Underlying map of `permCell`: the new coordinate `i` reads the old
coordinate `σ i`. -/
def permFun (σ : Equiv.Perm (Fin n)) (k : Cell n g) : Cell n g :=
  ⟨fun i => k.val (σ i),
    (Equiv.sum_comp σ (fun i => (k.val i).val)).trans k.property⟩

/-- Permute the coordinates of a cell by `σ`, with the explicit convention
`(permCell σ k).val i = k.val (σ i)` (no inverse). -/
def permCell (σ : Equiv.Perm (Fin n)) : Cell n g ≃ Cell n g where
  toFun := permFun σ
  invFun := permFun σ.symm
  left_inv k := Subtype.ext (funext fun i => congrArg k.val (σ.apply_symm_apply i))
  right_inv k := Subtype.ext (funext fun i => congrArg k.val (σ.symm_apply_apply i))

@[simp] theorem permCell_val (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    (permCell σ k).val i = k.val (σ i) := rfl

@[simp] theorem permCell_symm_val (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    ((permCell σ).symm k).val i = k.val (σ.symm i) := rfl

@[simp] theorem power_permCell (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    power (permCell σ k) i = power k (σ i) := rfl

@[simp] theorem weight_permCell (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    weight (permCell σ k) i = weight k (σ i) := rfl

theorem power_permCell_symm (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    power ((permCell σ).symm k) i = power k (σ.symm i) := rfl

theorem weight_permCell_symm (σ : Equiv.Perm (Fin n)) (k : Cell n g) (i : Fin n) :
    weight ((permCell σ).symm k) i = weight k (σ.symm i) := rfl

end

end FixedRank.Saddle

