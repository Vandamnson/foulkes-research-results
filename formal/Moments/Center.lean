import Moments.Quadratic
import Cycles.Oscillation
import Cycles.Mean
import Conditioned.Cells
import Conditioned.Recurrence

/-! Subtracting the average angle leaves a zero-sum vector. On the
homogeneous alphabet this extracts the same phase from every letter. -/
namespace FixedRank.Moments
open Finset Saddle Conditioned Cycles
noncomputable section
variable {n g d : ℕ}

def avg (φ : Fin n → ℝ) : ℝ := (∑ i, φ i) / (n : ℝ)

def center (φ : Fin n → ℝ) (i : Fin n) : ℝ := φ i - avg φ

theorem sum_center (φ : Fin n → ℝ) [NeZero n] : ∑ i, center φ i = 0 := by
  have hn : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  unfold center avg
  rw [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_div_cancel₀ _ hn, sub_self]

theorem center_le (φ : Fin n → ℝ) {δ : ℝ} (h : ∀ i, |φ i| ≤ δ) :
    ∀ i, |center φ i| ≤ 2 * δ := by
  intro i
  have hn : (0 : ℝ) < n := Nat.cast_pos.mpr ((Nat.zero_le i.val).trans_lt i.isLt)
  have hm : |avg φ| ≤ δ := by
    rw [avg, abs_div, abs_of_pos hn, div_le_iff₀ hn]
    calc
      _ ≤ ∑ j, |φ j| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ _j : Fin n, δ := sum_le_sum fun j _ => h j
      _ = _ := by rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_comm]
  rw [center, two_mul]
  exact (abs_sub _ _).trans (add_le_add (h i) hm)

theorem evaluation_center (k : Cell n g) (φ : Fin n → ℝ) :
    evaluation k (center φ) = evaluation k φ - (g : ℝ) * avg φ := by
  simp only [evaluation, center, mul_sub, sum_sub_distrib]
  rw [← sum_mul, ← Nat.cast_sum, power_sum]

theorem phase_evaluation (k : Cell n g) (φ : Fin n → ℝ) :
    Extraction.phase φ (power k) = wave (evaluation k φ) := by
  rw [Extraction.phase, wave, evaluation, Complex.ofReal_sum, mul_sum, Complex.exp_sum]
  refine prod_congr rfl fun i _ => ?_
  rw [← Complex.exp_nat_mul, Complex.ofReal_mul, Complex.ofReal_natCast]
  apply congrArg Complex.exp
  ring

theorem single_center (g : ℕ) (φ : Fin (d+2) → ℝ) :
    single (letterWave g φ) = wave ((g : ℝ) * avg φ) *
      single (fun k : Cell (d+2) g => wave (evaluation k (center φ))) := by
  unfold single
  rw [Fintype.card_congr (cellEquiv d g), ← mul_div_assoc, mul_sum]
  refine congrArg (fun z : ℂ => z / (Fintype.card (Cell (d+2) g) : ℂ)) ?_
  apply Fintype.sum_equiv (cellEquiv d g)
  intro v
  rw [letterWave, ← power_cellEquiv v, phase_evaluation, evaluation_center]
  unfold wave
  rw [← Complex.exp_add, ← mul_add, ← Complex.ofReal_add, ← add_sub_assoc, add_sub_cancel_left]

end
end FixedRank.Moments
