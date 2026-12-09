import EdgeWall.LineGap
import MovingScale.Weight

/-! Relate the first two demands to the distance of their calibrated radius from one. -/
namespace FixedRank.ScaleBox
open Finset CompactEdge Tilt

theorem gap {a : ℕ} (ha : 1 ≤ a) {z q t U : ℝ}
    (hz : 0 < z) (hzr : z ≤ 1/2) (hq : 0 < q) (hq1 : q ≤ 1)
    (ht : 0 ≤ t) (htr : t ≤ 1) (hU : z*br t (a+1) ≤ U) {b r s : ℝ}
    (hb : tri a (weight z q t) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z q t i j) = r)
    (hj : tri a (fun i j => (j:ℝ)*weight z q t i j) = s) :
    (a:ℝ)*b - s - 2*r ≤ 8*(a:ℝ)^3*(1-q)*U := by
  let K := 2*(a:ℝ)^3*(1-q)/(1-(1:ℝ)/2)^2
  have hq' := sub_nonneg.mpr hq1
  have hK : 0 ≤ K := by unfold K; positivity
  rw [← hb,← hi,← hj]
  unfold tri
  simp only [mul_sum,← sum_sub_distrib]
  calc
    _ ≤ ∑ j ∈ range (a+1), K * (z*t^j) := by
      refine sum_le_sum fun j hj' => ?_
      have hja := Nat.le_of_lt_succ (mem_range.mp hj')
      have hu := mul_nonneg hz.le (pow_nonneg ht j)
      have hur : z*t^j ≤ 1/2 :=
        (mul_le_of_le_one_right hz.le (pow_le_one₀ ht htr)).trans hzr
      have hn : ((a-j:ℕ):ℝ) ≤ a := by exact_mod_cast Nat.sub_le a j
      have ha' : (1:ℝ) ≤ a := by exact_mod_cast ha
      have hc : (((a-j:ℕ):ℝ)+1)*((a-j:ℕ):ℝ)^2 ≤ 2*(a:ℝ)^3 := by
        rw [show 2*(a:ℝ)^3 = (2*a)*(a:ℝ)^2 by ring]
        exact mul_le_mul (by linarith) (pow_le_pow_left₀ (by positivity) hn 2)
          (sq_nonneg _) (by positivity)
      calc
        _ = ∑ i ∈ range (a-j+1), (((a-j:ℕ):ℝ)-2*(i:ℝ)) * (q^i*(z*t^j)/(1-q^i*(z*t^j))) := by
          rw [show a+1-j = a-j+1 by omega]
          refine sum_congr rfl fun i _ => ?_
          rw [Nat.cast_sub hja]
          unfold weight Margin.occ
          ring
        _ ≤ _ := EdgeWall.line hq hq1 hu hur (by norm_num) (a-j)
        _ ≤ K * (z*t^j) := by
          unfold K
          rw [div_mul_eq_mul_div]
          exact div_le_div_of_nonneg_right (mul_le_mul
            (mul_le_mul_of_nonneg_right hc hq') le_rfl hu (by positivity)) (sq_nonneg _)
    _ ≤ K * U := by
      rw [← mul_sum,← mul_sum]
      exact mul_le_mul_of_nonneg_left hU hK
    _ = _ := by unfold K; ring

end FixedRank.ScaleBox
