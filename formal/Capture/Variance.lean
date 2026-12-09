import FixedRank.BulkUniformity

/-! The count variance on the high-occupancy line need not be bounded
by a universal constant times the square of the proposed count scale.
The argument only uses positivity and the three saddle equations. -/
namespace FixedRank.BulkCheck
open Finset
noncomputable section

def variance (a : ℕ) (u v w : ℝ) : ℝ :=
  line a (fun i j => occ u v w i j * (1 + occ u v w i j)) +
    off a (fun i j => occ u v w i j * (1 + occ u v w i j))

theorem Saddle.variance_lower {a B K m : ℕ} {u v w : ℝ} (s : Saddle a B u v w)
    (hk : 1 ≤ K) (hm : 1 ≤ m) (ha : a = K*m) (hb : B = 2*K+1) :
    (K : ℝ)^3 * a ≤ variance a u v w := by
  have hma : m ≤ a := by rw [ha]; exact Nat.le_mul_of_pos_left _ hk
  have hm' : 0 < (m : ℝ) := by exact_mod_cast (show 0 < m from hm)
  have ha' : (a : ℝ) = (K : ℝ)*m := by exact_mod_cast ha
  have hb' : (B : ℝ) = 2*(K : ℝ)+1 := by exact_mod_cast hb
  have hline : 2*(K : ℝ)*a ≤ line a (occ u v w) := by
    have h := s.line_count
    rw [hb',add_sub_cancel_right] at h
    exact h
  have hsecond : line a (fun i j => i * occ u v w i j) ≤ (a : ℝ)^2 := by
    rw [← s.second]
    apply le_add_of_nonneg_right
    exact sum_nonneg fun j _ => sum_nonneg fun i _ =>
      mul_nonneg (Nat.cast_nonneg _) (s.pos i (j+1)).le
  have hcut : (range (a+1)).filter (fun i => i < m) = range m := by
    ext i
    simp only [mem_filter,mem_range]
    omega
  have hsplit : (m : ℝ) * line a (occ u v w) ≤
      line a (fun i j => i * occ u v w i j) +
        (m : ℝ) * ∑ i ∈ range m, occ u v w i 0 := by
    unfold line
    rw [← hcut,mul_sum,mul_sum,sum_filter,← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    by_cases hi : i < m
    · rw [ite_eq_left hi]
      exact le_add_of_nonneg_left (mul_nonneg (Nat.cast_nonneg _) (s.pos i 0).le)
    · rw [ite_eq_right hi,add_zero]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (le_of_not_gt hi)) (s.pos i 0).le
  have hlow : (K : ℝ)*a ≤ ∑ i ∈ range m, occ u v w i 0 := by
    have hid : (a : ℝ)^2 = (m : ℝ)*((K : ℝ)*a) := by rw [ha']; ring
    apply le_of_mul_le_mul_left _ hm'
    linarith only [hid,hsecond,hsplit,mul_le_mul_of_nonneg_left hline hm'.le]
  have hvar (i j : ℕ) : 0 ≤ occ u v w i j * (1 + occ u v w i j) :=
    mul_nonneg (s.pos i j).le (add_nonneg zero_le_one (s.pos i j).le)
  calc
    (K : ℝ)^3 * a = 2*(K : ℝ)^2*((K : ℝ)*a) - (m : ℝ)*(K : ℝ)^4 := by
      rw [ha']
      ring
    _ ≤ 2*(K : ℝ)^2*(∑ i ∈ range m, occ u v w i 0) - (m : ℝ)*(K : ℝ)^4 :=
      sub_le_sub (mul_le_mul_of_nonneg_left hlow (by positivity)) le_rfl
    _ = ∑ i ∈ range m, (2*(K : ℝ)^2*occ u v w i 0 - (K : ℝ)^4) := by
      rw [sum_sub_distrib,← mul_sum,sum_const,card_range,nsmul_eq_mul]
    _ ≤ ∑ i ∈ range m, occ u v w i 0 * (1 + occ u v w i 0) := by
      refine sum_le_sum fun i _ => ?_
      nlinarith only [sq_nonneg (occ u v w i 0 - (K : ℝ)^2),s.pos i 0]
    _ ≤ line a (fun i j => occ u v w i j * (1 + occ u v w i j)) := by
      unfold line
      exact sum_le_sum_of_subset_of_nonneg (range_mono (hma.trans (Nat.le_succ a)))
        (fun i _ _ => hvar i 0)
    _ ≤ variance a u v w := by
      unfold variance off
      exact le_add_of_nonneg_right (sum_nonneg fun j _ => sum_nonneg fun i _ => hvar i (j+1))

end
end FixedRank.BulkCheck
