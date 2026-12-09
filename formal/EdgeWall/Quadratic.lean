import EdgeNormal.Joint

/-! Uniform bounds on the variance form in all three real directions. -/
namespace FixedRank.EdgeWall
open Finset CompactEdge EdgeNormal
noncomputable section

theorem lower {a : ℕ} (ha : 2 ≤ a) {z q t ε : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hqA : ε ≤ q^(a+1)) (hzt : ε ≤ z*t) (x y w : ℝ) :
    ε^2*((a:ℝ)/500*(x^2+((a:ℝ)*y)^2+w^2)) ≤ quad a z q t x y w := by
  let f (i j : ℕ) := variance (weight z q t i j) * (angle x y w i j)^2
  have hv (i j : ℕ) : 0 ≤ q^i*(z*t^j) ∧ q^i*(z*t^j) ≤ variance (weight z q t i j) := by
    have hp : 0 ≤ q^i*(z*t^j) := by positivity
    have h1 : q^i*(z*t^j) < 1 := (mul_le_of_le_one_left (by positivity : 0 ≤ z*t^j)
      (pow_le_one₀ hq.le hq1)).trans_lt ((mul_le_of_le_one_right hz.le
        (pow_le_one₀ ht.le ht1)).trans_lt hz1)
    have hm : q^i*(z*t^j) ≤ weight z q t i j :=
      (le_div_iff₀ (sub_pos.mpr h1)).mpr (mul_le_of_le_one_right hp (sub_le_self _ hp))
    exact ⟨hp,hm.trans (le_mul_of_one_le_right (hp.trans hm) (le_add_of_nonneg_right (hp.trans hm)))⟩
  have hp (i j : ℕ) : 0 ≤ f i j := mul_nonneg ((hv i j).1.trans (hv i j).2) (sq_nonneg _)
  have hline (j : ℕ) (hj : j ≤ 1) :
      ε^2 * (∑ i ∈ range a, (x+(i:ℝ)*y+(j:ℝ)*w)^2) ≤ ∑ i ∈ range (a+1-j), f i j := by
    have htj : ε ≤ z*t^j := hzt.trans (mul_le_mul_of_nonneg_left
      (by simpa only [pow_one] using pow_le_pow_of_le_one ht.le ht1 hj) hz.le)
    rw [mul_sum]
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg
      (range_mono (by omega : a ≤ a+1-j)) (fun i _ _ => hp i j))
    refine sum_le_sum fun i hi => ?_
    have hqi := hqA.trans (pow_le_pow_of_le_one hq.le hq1
      (show i ≤ a+1 from (mem_range.mp hi).le.trans (Nat.le_succ a)))
    rw [pow_two ε,add_right_comm x]
    exact mul_le_mul_of_nonneg_right
      ((mul_le_mul hqi htj hε.le (pow_nonneg hq.le _)).trans (hv i j).2) (sq_nonneg _)
  have h0 := hline 0 (by decide)
  have h1 := hline 1 (by decide)
  simp only [Nat.cast_zero,zero_mul,add_zero] at h0
  simp only [Nat.cast_one,one_mul] at h1
  have hsub : ({0,1} : Finset ℕ) ⊆ range (a+1) := by
    intro j hj
    simp only [mem_insert,mem_singleton] at hj
    exact mem_range.mpr (by omega)
  have h := sum_le_sum_of_subset_of_nonneg (f:=fun j => ∑ i ∈ range (a+1-j),f i j) hsub
    (fun j _ _ => sum_nonneg (fun i _ => hp i j))
  rw [sum_pair (by decide : (0:ℕ) ≠ 1)] at h
  have he := EdgeEnergy.energy_lower_pair a ha x y w
  rw [sum_add_distrib] at he
  refine (mul_le_mul_of_nonneg_left he (sq_nonneg ε)).trans ?_
  rw [mul_add]
  exact (add_le_add h0 h1).trans h

theorem upper {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ (a : ℕ) (z q t α y w : ℝ), 0 < z → z ≤ ρ →
      0 < q → q ≤ 1 → 0 ≤ t → t ≤ ρ →
      tri a (fun i j => variance (weight z q t i j) * (angle α y w i j)^2) ≤
        ((a:ℝ)+1)*K*(distance a α y w)^2 := by
  obtain ⟨K,hK,h⟩ := EdgeNormal.uniform hr hr1
  refine ⟨K,hK,?_⟩
  intro a z q t α y w hz hzr hq hq1 ht htr
  have hD : 0 ≤ distance a α y w := by unfold distance; positivity
  rw [tri_swap,tri]
  calc
    _ ≤ ∑ _i ∈ range (a+1), K*(distance a α y w)^2 := by
      apply sum_le_sum
      intro i hi
      have hp (j : ℕ) : 0 ≤ q^i*(z*t^j) ∧ q^i*(z*t^j) ≤ ρ ∧ q^i*(z*t^j) ≤ ρ^j := by
        have hle := mul_le_of_le_one_left (mul_nonneg hz.le (pow_nonneg ht j))
          (pow_le_one₀ hq.le hq1 (n:=i))
        exact ⟨mul_nonneg (pow_nonneg hq.le _) (mul_nonneg hz.le (pow_nonneg ht _)),
          hle.trans ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht
            (htr.trans hr1.le))).trans hzr),
          hle.trans ((mul_le_of_le_one_left (pow_nonneg ht j) (hzr.trans hr1.le)).trans
            (pow_le_pow_left₀ ht htr j))⟩
      refine le_trans ?_ (mul_le_mul_of_nonneg_right (h (a+1-i) _ hp) (pow_nonneg hD 2))
      rw [sum_mul]
      apply sum_le_sum
      intro j _
      have hm : 0 ≤ weight z q t i j :=
        div_nonneg (hp j).1 (sub_nonneg.mpr ((hp j).2.1.trans hr1.le))
      have hc : 0 ≤ cubic (weight z q t i j) := by unfold cubic; positivity
      have ha := angle_size (Nat.le_of_lt_succ (mem_range.mp hi)) j α y w
      have hv : variance (weight z q t i j) ≤ cubic (weight z q t i j) := by
        unfold variance cubic
        linarith only [pow_nonneg hm 3]
      have hb := pow_le_pow_left₀ (abs_nonneg _) ha 2
      rw [sq_abs,mul_pow] at hb
      have hp3 := pow_le_pow_right₀ (show (1:ℝ) ≤ 1+j by simp) (by decide : 2 ≤ 3)
      have he := mul_le_mul hv (hb.trans (mul_le_mul_of_nonneg_right hp3 (sq_nonneg _)))
        (sq_nonneg _) hc
      rw [← mul_assoc] at he
      exact he
    _ = _ := by rw [sum_const,card_range,nsmul_eq_mul, Nat.cast_add_one,mul_assoc]

end
end FixedRank.EdgeWall
