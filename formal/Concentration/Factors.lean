import Concentration.Marked
import Concentration.Shrink

/-! The total marked weight controls the change in the finite product.
The tilt z is kept fixed on both alphabets. -/
namespace FixedRank.Concentration
open SourceMode Finset Real
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {z : ℝ} {a : ℕ}

theorem geom_nn {s : ℝ} (hs : 0 ≤ s) (a : ℕ) : 0 ≤ geom a s :=
  sum_nonneg fun _ _ => pow_nonneg hs _

theorem partition_half (P : Finset ι) (w : ι → ℝ) (ha : 0 < a)
    (hw : ∀ i, 0 ≤ z*w i ∧ z*w i ≤ 1) :
    (∏ i, geom a (z * markedWeight P w i)) ≤
      exp (-(z * ∑ i ∈ P, w i)/4) * ∏ i, geom a (z*w i) := by
  classical
  let d (i : ι) := if i ∈ P then -(z*w i)/4 else 0
  have hsum : ∑ i, d i = -(z * ∑ i ∈ P, w i)/4 := by
    unfold d
    rw [← sum_filter]
    simp only [filter_mem_eq_inter, univ_inter, div_eq_mul_inv, ← sum_mul]
    rw [sum_neg_distrib, mul_sum]
  rw [← hsum, exp_sum, ← prod_mul_distrib]
  refine prod_le_prod₀ (fun i _ => geom_nn (s := z * markedWeight P w i) ?_ a)
    (fun i _ => ?_)
  · by_cases hi : i ∈ P
    · rw [markedWeight, ite_eq_left hi, ← mul_div_assoc]
      exact div_nonneg (hw i).1 (by norm_num)
    · simpa only [markedWeight, ite_eq_right hi] using (hw i).1
  · by_cases hi : i ∈ P
    · simp only [d, markedWeight, ite_eq_left hi, ← mul_div_assoc]
      exact geom_half ha (hw i).1 (hw i).2
    · simp only [d, markedWeight, ite_eq_right hi, exp_zero, one_mul, le_refl]

end FixedRank.Concentration
