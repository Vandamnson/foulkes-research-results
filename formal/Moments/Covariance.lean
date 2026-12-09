import Moments.Transfer
import Moments.Symmetry
import Mathlib.Tactic.Linarith

/-! Exact first and second moments of a uniformly chosen degree-g monomial.
The diagonal correction is the covariance eigenvalue on the hyperplane
where the coordinates sum to zero. -/
namespace FixedRank.Moments
open Saddle
noncomputable section
variable {n : ℕ}

def variance (n g : ℕ) : ℝ := (g : ℝ) * ((g : ℝ) + n) / ((n : ℝ) * (n+1))
def common (n g : ℕ) : ℝ := (g : ℝ) * ((g : ℝ) - 1) / ((n : ℝ) * (n+1))

theorem first_formula (g : ℕ) (hn : 2 ≤ n) (i : Fin n) :
    first g i = (Fintype.card (Cell n g) : ℝ) * ((g : ℝ) / n) := by
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  rw [← mul_div_assoc]
  apply (eq_div_iff hn').mpr
  rw [mul_comm, first_total]

private theorem diagonal_transfer (g : ℕ) {i j : Fin n} (hij : i ≠ j) :
    second g i i = first g i + 2 * second g i j := by
  simpa only [first, second, pow_two] using power_square_sum g hij

theorem second_off_formula (g : ℕ) (hn : 2 ≤ n) {i j : Fin n} (hij : i ≠ j) :
    second g i j = (Fintype.card (Cell n g) : ℝ) * common n g := by
  have ht := second_total g hij
  rw [diagonal_transfer g hij] at ht
  have hs : second g i j * ((n : ℝ) + 1) = first g i * ((g : ℝ) - 1) := by
    linarith only [ht]
  have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr (by omega)
  have hd : (n : ℝ) * (n+1) ≠ 0 := by positivity
  rw [common, ← mul_div_assoc]
  apply (eq_div_iff hd).mpr
  calc
    _ = (n : ℝ) * (second g i j * ((n : ℝ) + 1)) := by ring
    _ = _ := by rw [hs, ← mul_assoc, first_total, mul_assoc]

theorem common_add_variance (n g : ℕ) :
    common n g + variance n g = (g : ℝ) / n + 2 * common n g := by
  have h : (n : ℝ) + 1 ≠ 0 := by positivity
  rw [← mul_div_mul_right (g : ℝ) (n : ℝ) h]
  unfold common variance
  ring

theorem second_formula (g : ℕ) (hn : 2 ≤ n) (i j : Fin n) :
    second g i j = (Fintype.card (Cell n g) : ℝ) *
      (common n g + (if i = j then variance n g else 0)) := by
  by_cases h : i = j
  · subst j
    let : Nontrivial (Fin n) := Fin.nontrivial_iff_two_le.mpr hn
    obtain ⟨k, hk⟩ := exists_ne i
    rw [ite_eq_left (rfl : i = i), common_add_variance,
      diagonal_transfer g hk.symm, first_formula g hn i, second_off_formula g hn hk.symm]
    ring
  · rw [ite_eq_right h, add_zero, second_off_formula g hn h]

end
end FixedRank.Moments
