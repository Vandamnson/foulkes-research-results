import MovingScale.Small

/-! Bounds independent of how close the transverse radius is to one. -/
namespace FixedRank.MovingScale
open CompactEdge Tilt Margin Finset
noncomputable section

theorem weight_bounds {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (i j : ℕ) :
    q^i*(z*t^j) ≤ weight z q t i j ∧ weight z q t i j ≤ 2*z*t^j := by
  have hp := mul_le_of_le_one_left (show 0 ≤ z*t^j by positivity) (pow_le_one₀ hq.le hq1 (n:=i))
  have hu := hp.trans ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1)).trans hz2)
  have hd : 0 < 1-q^i*(z*t^j) := by linarith only [hu]
  unfold weight occ
  constructor
  · rw [le_div_iff₀ hd]
    exact mul_le_of_le_one_right (by positivity) (sub_le_self _ (by positivity))
  · rw [div_le_iff₀ hd]
    linarith only [hp,mul_le_mul_of_nonneg_left hu (show 0 ≤ z*t^j by positivity)]

theorem lower_budget {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    {a : ℕ} (ha : 0 < a) (hb : (a:ℝ) ≤ tri a (weight z q t)) :
    1/4 ≤ z*br t (a+1) := by
  have ha' : (1:ℝ) ≤ a := Nat.one_le_cast.mpr ha
  have hh : tri a (weight z q t) ≤ ((a:ℝ)+1)*(2*z*br t (a+1)) := by
    unfold tri br
    rw [mul_sum, mul_sum]
    refine sum_le_sum fun j _ => ?_
    calc
      _ ≤ ∑ _i ∈ range (a+1-j), 2*z*t^j :=
        sum_le_sum fun i _ => (weight_bounds hz hz2 hq hq1 ht ht1 i j).2
      _ ≤ _ := by
        rw [sum_const, card_range, nsmul_eq_mul]
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact_mod_cast Nat.sub_le (a+1) j
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr ha : (0:ℝ) < a)
  linarith only [hb,hh,mul_le_mul_of_nonneg_right ha'
    (mul_nonneg hz.le (br_nonneg ht (a+1)))]

theorem swap_moment {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (ht : 0 < t) (htq : t ≤ q) (hq1 : q ≤ 1) (a : ℕ) :
    t^a * tri a (fun i j => (i:ℝ)*weight z q t i j) ≤
      2 * tri a (fun i j => (j:ℝ)*weight z q t i j) := by
  have ht1 := htq.trans hq1
  have hw := weight_bounds hz hz2 (ht.trans_le htq) hq1 ht ht1
  rw [tri_swap a (fun i j => (j:ℝ)*weight z q t i j)]
  unfold tri
  simp only [mul_sum]
  refine sum_le_sum fun j hj => sum_le_sum fun i hi => ?_
  have hij : i+j ≤ a := by have := mem_range.mp hi; omega
  have hpow : t^a ≤ t^i*q^j := by
    refine (pow_le_pow_of_le_one ht.le ht1 hij).trans ?_
    rw [pow_add]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ht.le htq j) (by positivity)
  have h1 := (hw i j).2.trans (mul_le_of_le_one_right (by positivity)
    (pow_le_one₀ ht.le ht1))
  have h2 : z*t^a ≤ weight z q t j i := by
    refine (mul_le_mul_of_nonneg_left hpow hz.le).trans ?_
    linarith only [(hw j i).1]
  rw [mul_left_comm, mul_left_comm (2:ℝ)]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  linarith only [h2,mul_le_mul_of_nonneg_left h1 (pow_nonneg ht.le a)]

end
end FixedRank.MovingScale
