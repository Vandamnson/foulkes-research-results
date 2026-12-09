import Bulk.Rates

/-! Testing just the lines along one transverse coordinate bounds its
cost away from zero. The number of test lines is independent of B. -/
namespace FixedRank.BulkCheck
open Finset Real
noncomputable section

theorem third_lower {a M : ℕ} {u v w D U : ℝ}
    (ha : 1 ≤ a) (hM : 2*M ≤ a) (hu : 0 < u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hU : u + (a:ℝ)*v ≤ U)
    (hm : 2*D*exp (U+1) < M)
    (hoff : (∑ k ∈ range M, countLine (a-(k+1)) (u+((k:ℝ)+1)*w) v) ≤ D*a) :
    1 < (M:ℝ)*w := by
  by_contra! hc
  have he := exp_pos (U+1)
  have ht (k : ℕ) (hk : k ∈ range M) :
      (a:ℝ) ≤ 2*exp (U+1)*countLine (a-(k+1)) (u+((k:ℝ)+1)*w) v := by
    have hk' : k < M := mem_range.mp hk
    have hkw : ((k:ℝ)+1)*w ≤ 1 := by
      apply le_trans _ hc
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast show k+1 ≤ M from hk') hw
    have ht' : (a:ℝ) ≤ 2*(((a-(k+1)+1:ℕ):ℝ)) := by
      exact_mod_cast (show a ≤ 2*(a-(k+1)+1) by omega)
    apply le_trans ht'
    rw [mul_assoc]
    apply mul_le_mul_of_nonneg_left _ zero_le_two
    unfold countLine
    rw [mul_sum]
    calc
      _ = ∑ _i ∈ range (a-(k+1)+1), (1:ℝ) := by simp
      _ ≤ _ := by
        refine sum_le_sum fun i hi => ?_
        have hi' : (i:ℝ) ≤ a := by
          have hil := mem_range.mp hi
          exact_mod_cast (show i ≤ a by omega)
        rw [cells, mul_one_div]
        apply (one_le_div (sub_pos.mpr (one_lt_exp_iff.mpr (by positivity)))).mpr
        have hle : u + ((k:ℝ)+1)*w + i*v ≤ U+1 := by
          linarith [mul_le_mul_of_nonneg_right hi' hv]
        linarith [exp_le_exp.mpr hle]
  have hs := sum_le_sum ht
  rw [sum_const,card_range,nsmul_eq_mul,← mul_sum] at hs
  have hp : 0 < (a:ℝ) := by exact_mod_cast ha
  linarith only [hs, mul_le_mul_of_nonneg_left hoff (by positivity : 0 ≤ 2*exp (U+1)),
    mul_lt_mul_of_pos_right hm hp]

end
end FixedRank.BulkCheck
