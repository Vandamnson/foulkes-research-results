import Walls.Expand
import Walls.Gap
import Conditioned.Shift
import Conditioned.Normalize

/-! Reversing the shifted row lengths around a common offset turns the
signed shift sum into a polynomial alternant up to a unit complex phase. -/
namespace FixedRank.Walls
open Finset Conditioned Extraction
noncomputable section
variable {n : ℕ}

def wallIndex (l : Fin n → ℕ) (i : Fin n) : ℕ := (∑ j, l j) + i.val - l i

private theorem row_le_sum (l : Fin n → ℕ) (i : Fin n) : l i ≤ ∑ j, l j :=
  single_le_sum (fun j _ => Nat.zero_le (l j)) (mem_univ i)

theorem wallIndex_strictMono (l : Fin n → ℕ) (hl : Antitone l) : StrictMono (wallIndex l) := by
  intro i j hij
  have hi := row_le_sum l i
  have hj := row_le_sum l j
  have hd := hl hij.le
  have hv : i.val < j.val := hij
  unfold wallIndex
  omega

theorem wallIndex_gap (l : Fin n → ℕ) (hl : Antitone l) {i j : Fin n} (hij : i < j) :
    wallIndex l j - wallIndex l i = l i - l j + (j.val - i.val) := by
  have hi := row_le_sum l i
  have hj := row_le_sum l j
  have hd := hl hij.le
  have hv : i.val < j.val := hij
  unfold wallIndex
  omega

theorem gaps_wallIndex (l : Fin n → ℕ) (hl : Antitone l) :
    gaps (wallIndex l) =
      ∏ j, ∏ i ∈ univ.filter (· < j), ((l i - l j + (j.val - i.val) : ℕ) : ℝ) := by
  refine prod_congr rfl fun j _ => prod_congr rfl fun i hi => ?_
  rw [wallIndex_gap l hl (mem_filter.mp hi).2]

theorem shift_eq_wallIndex (l : Fin n → ℕ) (π : Equiv.Perm (Fin n)) (i : Fin n) :
    shift l π i = (wallIndex l i : ℤ) - (wallIndex l (π i) : ℤ) := by
  have hi := row_le_sum l i
  have hj := row_le_sum l (π i)
  unfold shift wallIndex
  omega

theorem shiftMode_mul_phase (l : Fin n → ℕ) (π : Equiv.Perm (Fin n)) (φ : Fin n → ℝ) :
    shiftMode (shift l π) φ * phase φ (wallIndex l) =
      ∏ i, Complex.exp (Complex.I * (φ i : ℂ)) ^ wallIndex l (π i) := by
  rw [shiftMode, phase, ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  simp only [shift_eq_wallIndex, Int.cast_sub, Int.cast_natCast, ← Complex.exp_nat_mul,
    ← Complex.exp_add]
  apply congrArg Complex.exp
  ring

theorem shift_sum_mul_phase (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    (∑ π : Equiv.Perm (Fin n), ((Equiv.Perm.sign π : ℤ) : ℂ) * shiftMode (shift l π) φ) *
        phase φ (wallIndex l) =
      alternant (wallIndex l) (fun j => Complex.exp (Complex.I * (φ j : ℂ))) := by
  rw [sum_mul, alternant, Matrix.det_apply']
  refine sum_congr rfl fun π _ => ?_
  exact (mul_assoc _ _ _).trans (congrArg (fun v => ((Equiv.Perm.sign π : ℤ) : ℂ) * v)
    (shiftMode_mul_phase l π φ))

theorem norm_shift_sum (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    ‖∑ π : Equiv.Perm (Fin n), ((Equiv.Perm.sign π : ℤ) : ℂ) * shiftMode (shift l π) φ‖ =
      ‖alternant (wallIndex l) (fun j => Complex.exp (Complex.I * (φ j : ℂ)))‖ := by
  rw [← shift_sum_mul_phase, norm_mul, phase_norm, mul_one]

end
end FixedRank.Walls
