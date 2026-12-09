import Saddle.Alphabet
import Saddle.Minimum
import FixedRank.BulkUniformity
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases

/-! The homogeneous rank-three alphabet in the coordinates of the bulk
uniformity check. The third exponent zero indexes its line. -/
namespace FixedRank.Saddle
open Finset
noncomputable section
variable {a : ℕ}

theorem triangle_powers (x : Cell 3 a) : power x 0 + power x 1 + power x 2 = a := by
  simpa only [Fin.sum_univ_three] using power_sum x

theorem triangle_first (x : Cell 3 a) : power x 0 = a - power x 1 - power x 2 := by
  have h := triangle_powers x
  omega

private def triangleCell (k : Fin (a+1)) (i : Fin (a+1-k.val)) : Cell 3 a :=
  ⟨![⟨a-i.val-k.val, by omega⟩, ⟨i.val, by omega⟩, k], by
    rw [Fin.sum_univ_three]
    change a - i.val - k.val + i.val + k.val = a
    omega⟩

/-- The variable-length rows of the triangle, including its bottom edge. -/
def triangleEquiv (a : ℕ) : Cell 3 a ≃ Σ k : Fin (a+1), Fin (a+1-k.val) where
  toFun x := ⟨x.val 2, ⟨power x 1, by
    change power x 1 < a + 1 - power x 2
    have h := triangle_powers x
    omega⟩⟩
  invFun p := triangleCell p.1 p.2
  left_inv x := by
    apply Subtype.ext
    funext j
    apply Fin.ext
    fin_cases j
    · exact (triangle_first x).symm
    · rfl
    · rfl
  right_inv p := by
    obtain ⟨k,i⟩ := p
    rfl

/-- Degree zero contributes a single cell on the line, with no off-line cells. -/
theorem triangle_sum (a : ℕ) (F : ℕ → ℕ → ℝ) :
    (∑ x : Cell 3 a, F (power x 1) (power x 2)) =
      BulkCheck.line a F + BulkCheck.off a F := by
  calc
    _ = ∑ p : (Σ k : Fin (a+1), Fin (a+1-k.val)), F p.2.val p.1.val :=
      Equiv.sum_comp (triangleEquiv a) (fun p => F p.2.val p.1.val)
    _ = ∑ k : Fin (a+1), ∑ i ∈ range (a+1-k.val), F i k.val := by
      rw [Fintype.sum_sigma]
      refine sum_congr rfl fun k _ => ?_
      exact Fin.sum_univ_eq_sum_range (fun i => F i k.val) _
    _ = _ := by
      rw [Fin.sum_univ_succ, BulkCheck.line, BulkCheck.off]
      have hrow (k : Fin a) : a + 1 - k.succ.val = a - k.val :=
        Nat.succ_sub_succ_eq_sub a k.val
      simp_rw [hrow]
      exact congrArg ((∑ i ∈ range (a+1), F i 0) + ·)
        (Fin.sum_univ_eq_sum_range (fun k => ∑ i ∈ range (a-k), F i (k+1)) a)

/-- The common shift is the first coordinate cost and the two slopes are
the differences of the other coordinate costs from it, divided by the degree. -/
theorem triangle_cost (ha : 0 < a) (t : Fin 3 → ℝ) (x : Cell 3 a) :
    cost weight t x = t 0 + (power x 1 : ℝ) * ((t 1 - t 0) / (a : ℝ)) +
      (power x 2 : ℝ) * ((t 2 - t 0) / (a : ℝ)) := by
  have hw := weight_sum ha x
  rw [Fin.sum_univ_three] at hw
  rw [cost, Fin.sum_univ_three]
  calc
    _ = (weight x 0 + weight x 1 + weight x 2) * t 0 +
        weight x 1 * (t 1 - t 0) + weight x 2 * (t 2 - t 0) := by ring
    _ = _ := by
      rw [hw, one_mul]
      unfold weight
      ring

theorem triangle_occ (ha : 0 < a) (t : Fin 3 → ℝ) (x : Cell 3 a) :
    1 / (Real.exp (cost weight t x) - 1) =
      BulkCheck.occ (t 0) ((t 1-t 0)/a) ((t 2-t 0)/a) (power x 1) (power x 2) :=
  congrArg (fun u : ℝ => 1 / (Real.exp u - 1)) (triangle_cost ha t x)

end
end FixedRank.Saddle
