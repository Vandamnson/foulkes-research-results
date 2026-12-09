import Hooks.Newton
import Hooks.Palette
import Hooks.ChoosePoly
import Hooks.Extrapolate

/-! Evaluate the ordinary column Weyl sum by continuing a finite
palette count to minus one. All variables have natural total degree. -/
namespace FixedRank.Hooks
open Polynomial Finset
noncomputable section
variable {F : Family}

theorem transform_palette (hr : Regular F) (k t N : ℕ) (hN : k ≤ N) :
    transform F k t N = palette F k t := by
  induction t generalizing F k N with
  | zero => rw [transform_zero,palette_zero]
  | succ t ih =>
    rw [palette_step hr]
    cases N with
    | zero =>
      obtain rfl : k = 0 := by omega
      rw [← ih hr 0 0 le_rfl]
      simp [transform]
    | succ N =>
      rw [transform_step,ih hr k (N+1) hN]
      congr 1
      apply sum_congr rfl
      intro i hi
      rw [mem_Icc] at hi
      exact ih (hr.fix_reg i) _ _ (by omega)

def palettePoly (F : Family) (k : ℕ) : ℚ[X] :=
  ∑ j ∈ range (k+1), binomPoly j * C (used F k j : ℚ)

theorem palettePoly_nat (hr : Regular F) (k t : ℕ) :
    (palettePoly F k).eval (t : ℚ) = (palette F k t : ℚ) := by
  rw [← transform_palette hr k t k le_rfl]
  simp only [palettePoly,eval_finsetSum,eval_mul,eval_C,binomPoly_nat,
    transform,Int.cast_sum,Int.cast_mul,Int.cast_natCast]

theorem col_zero (F : Family) : col F 0 = F 0 (fun _ => 0) := by
  unfold col
  rw [sum_eq_single_of_mem (1 : Equiv.Perm (Fin 0)) (mem_univ _)]
  · rw [Equiv.Perm.sign_one,Units.val_one,one_mul]
    exact congrArg (F 0) (Subsingleton.elim _ _)
  · exact fun _ _ h => (h (Subsingleton.elim _ _)).elim

theorem column_continuation (hr : Regular F) (k : ℕ) :
    (col F k : ℚ) = (-1 : ℚ)^k * (palettePoly F k).eval (-1) := by
  induction k using Nat.strong_induction_on generalizing F with
  | h k ih =>
    cases k with
    | zero => simp [col_zero,palettePoly,used,binomPoly]
    | succ k =>
      rw [col_sum hr]
      refine extrapolate_signed (palettePoly F (k+1))
        (fun i => palettePoly (fix F i) (k+1-i)) (k+1) ?_ ?_
        (fun i => col (fix F i) (k+1-i)) ?_
      · intro t
        rw [← Nat.cast_succ,palettePoly_nat hr,palette_step hr,palettePoly_nat hr,
          Int.cast_add,Int.cast_sum]
        congr 1
        exact sum_congr rfl fun i _ => (palettePoly_nat (hr.fix_reg i) _ _).symm
      · simpa [palette_zero] using palettePoly_nat hr (k+1) 0
      · intro i hi
        rw [mem_Icc] at hi
        exact ih _ (by omega) (hr.fix_reg i)

theorem column_from_polynomial {P : ℚ[X]} (hr : Regular F) (k : ℕ)
    (h : ∀ t : ℕ, P.eval (t : ℚ) = (palette F k t : ℚ)) :
    (col F k : ℚ) = (-1 : ℚ)^k * P.eval (-1) := by
  have he : palettePoly F k = P :=
    eq_of_eval_nat _ _ fun t => (palettePoly_nat hr k t).trans (h t).symm
  rw [column_continuation hr,he]

end
end FixedRank.Hooks
