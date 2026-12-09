import LongEdge.First
import MovingScale.Weight
import WideEdge.Transverse

/-! Remove the j=0 line before estimating the two transverse radii.
On the rest of the triangle, every cell contributes to the last moment. -/
namespace FixedRank.LongEdge
open Finset Margin CompactEdge Tilt
noncomputable section

theorem shift (n : ℕ) (z q t : ℝ) :
    tri (n+1) (weight z q t) = tri n (weight (z*t) q t) + total q z (n+1+1) ∧
    tri (n+1) (fun i j => (j:ℝ)*weight z q t i j) =
      tri n (fun i j => (j:ℝ)*weight (z*t) q t i j) + tri n (weight (z*t) q t) := by
  have hs (i j : ℕ) : weight z q t i (j+1) = weight (z*t) q t i j := by
    rw [weight,weight,pow_succ',← mul_assoc z]
  constructor
  · rw [tri,tri,sum_range_succ']
    simp only [hs,Nat.succ_sub_succ_eq_sub,Nat.sub_zero]
    simp only [total,weight,pow_zero,mul_one]
  · rw [tri,tri,tri,sum_range_succ']
    simp only [hs,Nat.succ_sub_succ_eq_sub,Nat.cast_zero,zero_mul,sum_const_zero,add_zero,
      Nat.cast_add_one,add_mul,one_mul,sum_add_distrib]

theorem shifted_le {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (n : ℕ) :
    tri n (weight (z*t) q t) ≤ tri (n+1) (fun i j => (j:ℝ)*weight z q t i j) := by
  rw [(shift n z q t).2,← lines_last]
  refine le_add_of_nonneg_left (sum_nonneg fun j _ => mul_nonneg (Nat.cast_nonneg _) ?_)
  exact (line_bounds (mul_pos hz ht) ((mul_le_of_le_one_right hz.le ht1).trans_lt hz1)
    hq hq1 ht ht1 n j).1

theorem small_t {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht2 : t ≤ 1/2) (n : ℕ) :
    tri (n+1) (fun i j => (j:ℝ)*weight z q t i j) ≤ 8*((n:ℝ)+1)*(z*t) := by
  have ht1 : t ≤ 1 := by linarith
  have hu := mul_pos hz ht
  have hu2 := (mul_le_of_le_one_left ht.le hz1.le).trans ht2
  have hm := last_moment hu (by linarith) hq hq1 ht ht1 n
  have h0 := shifted_le hz hz1 hq hq1 ht ht1 n
  have hg : br t (n+1) ≤ 2 := by
    apply le_of_mul_le_mul_right _ (by linarith : 0 < 1-t)
    rw [br,geom_sum_mul_neg]
    linarith only [ht2,pow_nonneg ht.le (n+1)]
  have hsum : tri n (weight (z*t) q t) ≤ ((n:ℝ)+1)*(2*(z*t)*br t (n+1)) := by
    unfold tri br
    rw [mul_sum, mul_sum]
    refine sum_le_sum fun j _ => ?_
    calc
      _ ≤ ∑ _i ∈ range (n+1-j), 2*(z*t)*t^j :=
        sum_le_sum fun i _ => (MovingScale.weight_bounds hu hu2 hq hq1 ht ht1 i j).2
      _ ≤ _ := by
        rw [sum_const,card_range,nsmul_eq_mul]
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact_mod_cast Nat.sub_le (n+1) j
  have hnn : 0 ≤ tri n (weight (z*t) q t) := by
    unfold tri
    exact sum_nonneg fun j _ => (line_bounds hu (by linarith) hq hq1 ht ht1 n j).1
  rw [(shift n z q t).2] at h0 ⊢
  have hnon : 0 ≤ tri n (fun i j => (j:ℝ)*weight (z*t) q t i j) := by linarith only [h0]
  linarith only [hm,hsum,mul_le_mul_of_nonneg_right ht2 hnon,
    mul_le_mul_of_nonneg_right ht2 hnn,
    mul_le_mul_of_nonneg_left hg (by positivity : 0 ≤ ((n:ℝ)+1)*(z*t))]

theorem force_z {a : ℕ} (ha : 0 < a) {z q t C σ : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hσ1 : σ < 1)
    (hm : (C+2/(1-σ))*(a:ℝ) ≤ tri a (weight z q t))
    (hs : tri a (fun i j => (j:ℝ)*weight z q t i j) ≤ C*a) : σ ≤ z := by
  by_contra! hl
  cases a with
  | zero => omega
  | succ n =>
    have hh := (shifted_le hz hz1 hq hq1 ht ht1 n).trans hs
    rw [(shift n z q t).1] at hm
    have h := (line_bounds hz hz1 hq hq1 ht ht1 (n+1) 0).2
    rw [pow_zero,mul_one,Nat.sub_zero] at h
    have hlt : occ z < 1/(1-σ) :=
      (div_lt_div_of_pos_right hz1 (sub_pos.mpr hz1)).trans_le
        (div_le_div_of_nonneg_left zero_le_one (sub_pos.mpr hσ1) (sub_le_sub_left hl.le _))
    have hn : (1:ℝ) ≤ (n+1:ℕ) := by simp
    have he := mul_lt_mul_of_pos_left hlt (by positivity : 0 < ((n+1:ℕ):ℝ)+1)
    rw [show (2:ℝ)/(1-σ) = 2*(1/(1-σ)) by ring] at hm
    linarith only [he,h,hm,hh,mul_le_mul_of_nonneg_right hn (one_div_pos.mpr (sub_pos.mpr hσ1)).le]

end
end FixedRank.LongEdge
