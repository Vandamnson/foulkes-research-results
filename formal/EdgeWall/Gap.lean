import EdgeWall.LineGap

/-! Relate the first two demands to the distance of their calibrated radius from one. -/
namespace FixedRank.EdgeWall
open Finset CompactEdge

theorem gap {a : ℕ} (ha : 1 ≤ a) {z q t ρ : ℝ}
    (hz : 0 < z) (hzr : z ≤ ρ) (hq : 0 < q) (hq1 : q ≤ 1)
    (ht : 0 ≤ t) (htr : t ≤ ρ) (hr : ρ < 1) {b r s : ℝ}
    (hb : tri a (weight z q t) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z q t i j) = r)
    (hj : tri a (fun i j => (j:ℝ)*weight z q t i j) = s) :
    (a:ℝ)*b - s - 2*r ≤ 2*(a:ℝ)^3*(1-q)/(1-ρ)^3 := by
  let K := 2*(a:ℝ)^3*(1-q)/(1-ρ)^2
  have hd := sub_pos.mpr hr
  have hq' := sub_nonneg.mpr hq1
  have hK : 0 ≤ K := by unfold K; positivity
  have hr0 := ht.trans htr
  have hgeo : (∑ j ∈ range (a+1), ρ^j) ≤ 1/(1-ρ) := by
    rw [le_div_iff₀ hd, geom_sum_mul_neg]
    exact sub_le_self _ (pow_nonneg hr0 _)
  rw [← hb,← hi,← hj]
  unfold tri
  simp only [mul_sum,← sum_sub_distrib]
  calc
    _ ≤ ∑ j ∈ range (a+1), K * ρ^j := by
      refine sum_le_sum fun j hj' => ?_
      have hja := Nat.le_of_lt_succ (mem_range.mp hj')
      have hu := mul_nonneg hz.le (pow_nonneg ht j)
      have hur : z*t^j ≤ ρ :=
        (mul_le_of_le_one_right hz.le (pow_le_one₀ ht (htr.trans hr.le))).trans hzr
      have hpow : z*t^j ≤ ρ^j :=
        (mul_le_of_le_one_left (pow_nonneg ht _) (hzr.trans hr.le)).trans
          (pow_le_pow_left₀ ht htr _)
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
        _ ≤ _ := line hq hq1 hu hur hr (a-j)
        _ ≤ K * ρ^j := by
          unfold K
          rw [div_mul_eq_mul_div]
          exact div_le_div_of_nonneg_right (mul_le_mul
            (mul_le_mul_of_nonneg_right hc hq') hpow hu (by positivity)) (sq_nonneg _)
    _ ≤ K * (1/(1-ρ)) := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left hgeo hK
    _ = _ := by unfold K; rw [div_mul_div_comm, mul_one, ← pow_succ]

end FixedRank.EdgeWall
