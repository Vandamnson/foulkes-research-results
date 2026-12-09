import CompactEdge.Means

/-! Bounds in terms of an arbitrary upper bound for the ratio b/a. -/
namespace FixedRank.WideEdge

/-- The reciprocal form of the log bound keeps the factor q from
the right side of the moment inequality. -/
theorem power_lower_of_pos {a b : ℕ} {c q B : ℝ}
    (hc : 0 < c) (hq : 0 < q) (hq1 : q ≤ 1)
    (hs : (1-q)*(c*(a:ℝ)^2) ≤ q*(b:ℝ)) (hb' : (b:ℝ) ≤ B*a) (ha : 0 < a) :
    Real.exp (-(2*B)/c) ≤ q^(a+1) := by
  have ha' : (1:ℝ) ≤ a := Nat.one_le_cast.mpr ha
  have hscale : (1-q)*c*(a:ℝ) ≤ B*q := by
    apply (mul_le_mul_iff_left₀ (Nat.cast_pos.mpr ha : (0:ℝ) < a)).mp
    linarith only [hs, mul_le_mul_of_nonneg_left hb' hq.le]
  have hprod : ((a:ℝ)+1) * ((1-q)*c) ≤ 2*B*q := by
    have haux := mul_le_mul_of_nonneg_right (show (a:ℝ)+1 ≤ 2*a by linarith only [ha'])
      (mul_nonneg (sub_nonneg.mpr hq1) hc.le)
    linarith only [haux,hscale]
  rw [← Real.le_log_iff_exp_le (pow_pos hq _), Real.log_pow, Nat.cast_add, Nat.cast_one]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.one_sub_inv_le_log_of_pos hq)
    (by positivity : 0 ≤ (a:ℝ)+1))
  have he : 1-q⁻¹ = (q-1)/q := by rw [sub_div, div_self hq.ne', one_div]
  rw [he, ← mul_div_assoc, div_le_div_iff₀ hc hq]
  linarith only [hprod]

theorem slope_upper {a b : ℕ} {c q : ℝ} (ha : 0 < a) {B : ℝ} (hB : 0 < B) (hb' : (b:ℝ) ≤ B*a)
    (hc : 0 < c) (hq : 0 < q) (hq1 : q ≤ 1)
    (hm : (1-q)*(c*(a:ℝ)^2) ≤ q*b) : (a:ℝ)*(1-q) ≤ B/c := by
  rw [le_div_iff₀ hc]
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr ha : (0:ℝ) < a)
  linarith only [hm,(mul_le_mul_of_nonneg_left hb' hq.le).trans
    (mul_le_of_le_one_left (by positivity : 0 ≤ B*(a:ℝ)) hq1)]

theorem transverse_lower {a b : ℕ} {c t : ℝ} (ha : 0 < a) {B : ℝ} (hB : 0 < B) (hb' : (b:ℝ) ≤ B*a)
    (hc : 0 < c) (ht : 0 < t) (hm : (1-t)*(c*(a:ℝ)) ≤ t*b) : c/(c+B) ≤ t := by
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr ha : (0:ℝ) < a)
  linarith only [hm,mul_le_mul_of_nonneg_left hb' ht.le]

end FixedRank.WideEdge
