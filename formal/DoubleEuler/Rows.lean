import FirstStrip.Euler

/-! Estimate each row of a bivariate Euler product by a fractional
power of the one-variable product using concavity of log. -/
namespace FixedRank.DoubleEuler
open Finset
noncomputable section
variable {D : ℕ} {q : ℝ}

theorem split_log {x y : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y) (hy' : y < 1) :
    Real.log ((1-x*y)⁻¹) ≤ x * Real.log ((1-y)⁻¹) := by
  have hu : 0 < 1 - x*y := sub_pos.mpr ((mul_le_of_le_one_left hy hx').trans_lt hy')
  have hv : 0 < 1 - y := sub_pos.mpr hy'
  have h₁ := Real.log_le_sub_one_of_pos (div_pos hv hu)
  have h₂ := Real.log_le_sub_one_of_pos (div_pos zero_lt_one hu)
  rw [Real.log_div hv.ne' hu.ne'] at h₁
  rw [Real.log_div one_ne_zero hu.ne',Real.log_one] at h₂
  rw [Real.log_inv,Real.log_inv]
  have hh : x * ((1-y)/(1-x*y) - 1) + (1-x) * (1/(1-x*y) - 1) = 0 := by
    field_simp
    ring
  linarith only [hh,mul_le_mul_of_nonneg_left h₁ hx,
    mul_le_mul_of_nonneg_left h₂ (sub_nonneg.mpr hx')]

def row (q x : ℝ) (k : ℕ) := ∏ j ∈ range k, (1-x*q^(j+1))⁻¹

theorem row_pos (hq : 0 < q) (hu : q < 1) {x : ℝ} (hx : x ≤ 1) (k : ℕ) :
    0 < row q x k := by
  apply prod_pos
  intro j _
  exact inv_pos.mpr (sub_pos.mpr ((mul_le_of_le_one_left (pow_nonneg hq.le _) hx).trans_lt
    (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero j))))

theorem full (hD : 0 < (D:ℝ)) (he : q = Real.exp (-1/D)) (hu : q < 1) (k : ℕ) :
    row q 1 k ≤ Real.exp (4*D) := by
  have hq : 0 < q := he.symm ▸ Real.exp_pos _
  have hp (j : ℕ) : 0 < 1-q^(j+1) :=
    sub_pos.mpr (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero j))
  simp only [row,one_mul]
  calc
    _ ≤ ∏ j ∈ range (D+k), (1-q^(j+1))⁻¹ := by
      rw [Nat.add_comm D k,prod_range_add]
      apply le_mul_of_one_le_right (prod_nonneg fun j _ => (inv_pos.mpr (hp j)).le)
      exact one_le_prod₀ fun i _ =>
        (one_le_inv₀ (hp _)).mpr (sub_le_self _ (pow_nonneg hq.le _))
    _ ≤ _ := by
      rw [prod_range_add,show 4*(D:ℝ) = 2*D+2*D by ring,Real.exp_add]
      exact mul_le_mul (FirstStrip.head_bound hD he hu) (FirstStrip.tail_bound hD he hu k)
        (prod_nonneg fun j _ => (inv_pos.mpr (hp _)).le) (Real.exp_pos _).le

theorem row_le (hD : 0 < (D:ℝ)) (he : q = Real.exp (-1/D)) (hu : q < 1)
    {x : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) (k : ℕ) :
    row q x k ≤ Real.exp (x*(4*D)) := by
  have hq : 0 < q := he.symm ▸ Real.exp_pos _
  have hp := row_pos hq hu hx' k
  have h1 := row_pos hq hu le_rfl k
  rw [← Real.log_le_log_iff hp (Real.exp_pos _),Real.log_exp]
  refine le_trans (b := x * Real.log (row q 1 k)) ?_ ?_
  · rw [row,row,Real.log_prod (fun j _ => ?_),Real.log_prod (fun j _ => ?_),mul_sum]
    · refine sum_le_sum fun j _ => ?_
      rw [one_mul]
      exact split_log hx hx' (pow_nonneg hq.le _) (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero _))
    · rw [one_mul]
      exact inv_ne_zero (sub_pos.mpr (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero j))).ne'
    · exact inv_ne_zero (sub_pos.mpr ((mul_le_of_le_one_left (pow_nonneg hq.le _) hx').trans_lt
        (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero j)))).ne'
  · apply mul_le_mul_of_nonneg_left _ hx
    exact (Real.log_le_log h1 (full hD he hu k)).trans_eq (Real.log_exp _)

end
end FixedRank.DoubleEuler
