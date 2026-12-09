import Bulk.Off

namespace FixedRank.BulkCheck

open Real Finset

theorem line_cost_lower {a : ℕ} {K u v : ℝ} (ha : 1 ≤ a) (hK : 0 < K) (hu : 0 < u)
    (hv : 0 ≤ v)
    (hm : (∑ i ∈ range (a+1), (i:ℝ) * cells u v i) ≤ K*(a:ℝ)^2) :
    1 ≤ (2*K+1)*(u+(a:ℝ)*v) := by
  have ha' : (1 : ℝ) ≤ a := by exact_mod_cast ha
  have hapos : (0 : ℝ) < a := by linarith
  have hx : 0 < u + (a:ℝ)*v := by positivity
  have hE1 : 1 < Real.exp (u + (a:ℝ)*v) := Real.one_lt_exp_iff.mpr hx
  have hEm : 0 < Real.exp (u + (a:ℝ)*v) - 1 := sub_pos.mpr hE1
  have hEpos : 0 < Real.exp (u + (a:ℝ)*v) := Real.exp_pos _
  have hc (i : ℕ) (hi : i ∈ range (a+1)) :
      1 / (Real.exp (u + (a:ℝ)*v) - 1) ≤ cells u v i := by
    have hi' : (i : ℝ) ≤ a := by exact_mod_cast Nat.le_of_lt_succ (mem_range.mp hi)
    have hxi : 0 < u + (i:ℝ)*v := by positivity
    have hle : u + (i:ℝ)*v ≤ u + (a:ℝ)*v := by
      linarith [mul_le_mul_of_nonneg_right hi' hv]
    have hexp : Real.exp (u + (i:ℝ)*v) ≤ Real.exp (u + (a:ℝ)*v) :=
      Real.exp_le_exp.mpr hle
    show 1 / (Real.exp (u + (a:ℝ)*v) - 1) ≤ 1 / (Real.exp (u + (i:ℝ)*v) - 1)
    apply one_div_le_one_div_of_le
    · exact sub_pos.mpr (Real.one_lt_exp_iff.mpr hxi)
    · linarith
  have hsum : (∑ i ∈ range (a+1), (i : ℝ)) * (1 / (Real.exp (u + (a:ℝ)*v) - 1)) ≤
      ∑ i ∈ range (a+1), (i:ℝ) * cells u v i := by
    rw [sum_mul]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hc i hi) (Nat.cast_nonneg _)
  have hid : (∑ i ∈ range (a+1), (i : ℝ)) * 2 = ((a : ℝ)+1) * a := by
    have ht := congrArg (Nat.cast : ℕ → ℝ) (Finset.sum_range_id_mul_two (a+1))
    simpa [Nat.cast_sum] using ht
  have hcpos : 0 < 1 / (Real.exp (u + (a:ℝ)*v) - 1) := one_div_pos.mpr hEm
  have hcE : 1 / (Real.exp (u + (a:ℝ)*v) - 1) * (Real.exp (u + (a:ℝ)*v) - 1) = 1 :=
    one_div_mul_cancel hEm.ne'
  have h1 : ((a:ℝ)+1) * a * (1 / (Real.exp (u + (a:ℝ)*v) - 1)) ≤ 2 * K * (a:ℝ)^2 := by
    have heq : ((a:ℝ)+1) * a * (1 / (Real.exp (u + (a:ℝ)*v) - 1)) =
        2 * ((∑ i ∈ range (a+1), (i : ℝ)) * (1 / (Real.exp (u + (a:ℝ)*v) - 1))) := by
      rw [← hid]; ring
    rw [heq]
    linarith
  have h2 : ((a:ℝ)+1) * (1 / (Real.exp (u + (a:ℝ)*v) - 1)) ≤ 2 * K * a := by
    apply (mul_le_mul_iff_right₀ hapos).mp
    calc (a:ℝ) * (((a:ℝ)+1) * (1 / (Real.exp (u + (a:ℝ)*v) - 1)))
        = ((a:ℝ)+1) * a * (1 / (Real.exp (u + (a:ℝ)*v) - 1)) := by ring
      _ ≤ 2 * K * (a:ℝ)^2 := h1
      _ = (a:ℝ) * (2 * K * a) := by ring
  have h4 : 1 / (Real.exp (u + (a:ℝ)*v) - 1) ≤ 2 * K := by
    apply (mul_le_mul_iff_right₀ hapos).mp
    nlinarith [h2, hcpos]
  have h5 : 1 ≤ 2 * K * (Real.exp (u + (a:ℝ)*v) - 1) := by
    have hmul := mul_le_mul_of_nonneg_right h4 hEm.le
    rw [hcE] at hmul
    exact hmul
  have hneg : 1 - (u + (a:ℝ)*v) ≤ Real.exp (-(u + (a:ℝ)*v)) := by
    linarith [Real.add_one_le_exp (-(u + (a:ℝ)*v))]
  have hprod : Real.exp (-(u + (a:ℝ)*v)) * Real.exp (u + (a:ℝ)*v) = 1 := by
    rw [← Real.exp_add]
    simp
  have hxE : Real.exp (u + (a:ℝ)*v) - 1 ≤ (u + (a:ℝ)*v) * Real.exp (u + (a:ℝ)*v) := by
    have hmul := mul_le_mul_of_nonneg_right hneg hEpos.le
    rw [hprod] at hmul
    linarith
  apply (mul_le_mul_iff_left₀ hEpos).mp
  linarith only [h5, mul_le_mul_of_nonneg_left hxE (by linarith : 0 ≤ 2*K+1)]

end FixedRank.BulkCheck
