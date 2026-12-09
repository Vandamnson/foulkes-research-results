import WideEdge.Slopes

/-! A bound independent of the calibrated count. Only the j=0 line
can carry large mass without contributing to the last moment. -/
namespace FixedRank.LongEdge
open Finset Margin CompactEdge
noncomputable section

theorem point {q z : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hz : 0 < z) (hz1 : z < 1)
    (i : ℕ) : (1-q) * ((i:ℝ) * occ (q^i*z)) ≤ q := by
  have h1 := (mul_le_of_le_one_left hz.le (pow_le_one₀ hq.le hq1 (n:=i))).trans_lt hz1
  rw [occ,← mul_div_assoc,← mul_div_assoc,div_le_iff₀ (sub_pos.mpr h1)]
  have hg : (i:ℝ)*q^i ≤ q*∑ j ∈ range i, q^j := by
    rw [mul_sum]
    calc
      _ = ∑ _j ∈ range i, q^i := by rw [sum_const,card_range,nsmul_eq_mul]
      _ ≤ _ := sum_le_sum fun j hj => by
        rw [← pow_succ']
        exact pow_le_pow_of_le_one hq.le hq1 (mem_range.mp hj)
  have hh := mul_le_mul_of_nonneg_right hg (mul_nonneg (sub_nonneg.mpr hq1) hz.le)
  have he := geom_sum_mul_neg q i
  linarith only [hh,congrArg (fun x : ℝ => q*z*x) he,mul_le_of_le_one_right hq.le hz1.le]

theorem count_free {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1)
    (ht : 0 < t) (ht1 : t ≤ 1) (a : ℕ) :
    (1-q)*tri a (fun i j => (i:ℝ)*weight z q t i j) ≤
      q*((a:ℝ)+1+tri a (fun i j => (j:ℝ)*weight z q t i j)) := by
  rw [← lines_last,tri,sum_range_succ',sum_range_succ']
  simp only [Nat.cast_zero,zero_mul,add_zero,Nat.sub_zero,pow_zero,mul_one]
  rw [mul_add (1-q),mul_add q,add_comm (q*((a:ℝ)+1))]
  have hh : (1-q)*(∑ i ∈ range (a+1), (i:ℝ)*weight z q t i 0) ≤ q*((a:ℝ)+1) := by
    rw [mul_sum]
    refine (sum_le_sum (s:=range (a+1)) (fun i _ =>
      show (1-q)*((i:ℝ)*weight z q t i 0) ≤ q by
        simpa only [weight,pow_zero,mul_one] using point hq hq1 hz hz1 i)).trans_eq ?_
    rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_add_one,mul_comm]
  refine add_le_add ?_ hh
  · rw [mul_sum,mul_sum]
    refine sum_le_sum fun j _ => ?_
    have hu : 0 ≤ z*t^(j+1) := by positivity
    have hu1 := (mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1 (n:=j+1))).trans_lt hz1
    refine (line_moment hq hq1 hu hu1 _).trans ?_
    exact mul_le_mul_of_nonneg_left (le_mul_of_one_le_left
      (line_bounds hz hz1 hq hq1 ht ht1 a (j+1)).1 (by simp)) hq.le

end
end FixedRank.LongEdge
