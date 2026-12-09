import Bulk.Family
import Capture.Variance
import Bulk.Harmonic

/-! On the rank-three family the count variance has a linear bound
in the total count for each fixed B. The constant is explicit. -/
namespace FixedRank.BulkCheck
open Finset
variable {a B : ℕ} {u v w : ℝ}

theorem Saddle.variance_upper (s : Saddle a B u v w) (ha : 1 ≤ a) (hb : 24 ≤ B) :
    variance a u v w ≤ (1 + Real.exp (3*((B:ℝ)+1))/3) * ((B:ℝ)*a) := by
  have h0 : countLine a u v = line a (occ u v w) := by
    simp [countLine, line, cells, occ]
  have hc : countLine a u v ≤ (B:ℝ)*a := by
    rw [h0, ← s.count]
    apply le_add_of_nonneg_right
    exact sum_nonneg fun j _ => sum_nonneg fun i _ => (s.pos i (j+1)).le
  have hf := line_floor (W := 3) ha s.hu s.hv (by norm_num) (s.repaired ha hb).2.2 hc
  let M := Real.exp (3*((B:ℝ)+1))/3
  have hM : 1 / u ≤ M := by
    unfold M
    apply (div_le_div_iff₀ s.hu (by norm_num : (0:ℝ) < 3)).mpr
    linarith only [hf]
  have hcell (i j : ℕ) : occ u v w i j ≤ M := by
    refine le_trans ?_ hM
    unfold occ
    apply one_div_le_one_div_of_le s.hu
    linarith only [Real.add_one_le_exp (u+(i:ℝ)*v+(j:ℝ)*w),
      mul_nonneg (Nat.cast_nonneg i) s.hv, mul_nonneg (Nat.cast_nonneg j) s.hw]
  have hvar (i j : ℕ) :
      occ u v w i j * (1 + occ u v w i j) ≤ (1+M) * occ u v w i j := by
    rw [mul_comm (1+M)]
    exact mul_le_mul_of_nonneg_left (add_le_add le_rfl (hcell i j)) (s.pos i j).le
  change variance a u v w ≤ (1+M) * ((B:ℝ)*a)
  rw [← s.count, mul_add]
  unfold variance line off
  simp only [mul_sum]
  exact add_le_add (sum_le_sum fun i _ => hvar i 0)
    (sum_le_sum fun j _ => sum_le_sum fun i _ => hvar i (j+1))

end FixedRank.BulkCheck
