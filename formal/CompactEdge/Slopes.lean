import Margin.Ternary

/-! The first moment of a truncated line controls its tilt, without
a bound on the occupancy of its initial cell. -/
namespace FixedRank.CompactEdge
open Finset Margin

theorem line_moment {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) (h : ℕ) :
    (1-q) * (∑ i ∈ range h, (i:ℝ) * occ (q^i*u)) ≤ q * total q u h := by
  have hx (i : ℕ) : 0 ≤ q^i*u ∧ q^i*u < 1 :=
    ⟨mul_nonneg (pow_nonneg hq.le _) hu,
      (mul_le_of_le_one_left hu (pow_le_one₀ hq.le hq1)).trans_lt hu1⟩
  have hstep (i : ℕ) : occ (q^(i+1)*u) ≤ q * occ (q^i*u) := by
    rw [occ, occ, pow_succ', mul_assoc, ← mul_div_assoc]
    exact div_le_div_of_nonneg_left (mul_nonneg hq.le (hx i).1) (sub_pos.mpr (hx i).2)
      (sub_le_sub_left (mul_le_of_le_one_left (hx i).1 hq1) _)
  have hs : (∑ i ∈ range h, (i:ℝ) * occ (q^i*u)) ≤
      q * ((∑ i ∈ range h, (i:ℝ) * occ (q^i*u)) + total q u h) := by
    calc
      _ ≤ ∑ i ∈ range (h+1), (i:ℝ) * occ (q^i*u) := by
        rw [sum_range_succ]
        exact le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg _)
          (div_nonneg (hx h).1 (sub_nonneg.mpr (hx h).2.le)))
      _ = ∑ i ∈ range h, ((i:ℝ)+1) * occ (q^(i+1)*u) := by
        rw [sum_range_succ']
        simp only [Nat.cast_zero, zero_mul, add_zero, Nat.cast_add, Nat.cast_one]
      _ ≤ _ := by
        rw [total, ← sum_add_distrib, mul_sum]
        refine sum_le_sum fun i _ => ?_
        refine (mul_le_mul_of_nonneg_left (hstep i) (by positivity : 0 ≤ (i:ℝ)+1)).trans_eq ?_
        ring
  linarith only [hs]

/-- The reciprocal form of the log bound keeps the factor q from
the right side of the moment inequality. -/
theorem power_lower_of_pos {a b : ℕ} {c q : ℝ}
    (hc : 0 < c) (hq : 0 < q) (hq1 : q ≤ 1)
    (hs : (1-q)*(c*(a:ℝ)^2) ≤ q*(b:ℝ)) (hb : b ≤ 2*a) (ha : 0 < a) :
    Real.exp (-4/c) ≤ q^(a+1) := by
  have ha' : (1:ℝ) ≤ a := Nat.one_le_cast.mpr ha
  have hb' : (b:ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast hb
  have hscale : (1-q)*c*(a:ℝ) ≤ 2*q := by
    apply (mul_le_mul_iff_left₀ (Nat.cast_pos.mpr ha : (0:ℝ) < a)).mp
    linarith only [hs, mul_le_mul_of_nonneg_left hb' hq.le]
  have hprod : ((a:ℝ)+1) * ((1-q)*c) ≤ 4*q := by
    have haux := mul_le_mul_of_nonneg_right (show (a:ℝ)+1 ≤ 2*a by linarith only [ha'])
      (mul_nonneg (sub_nonneg.mpr hq1) hc.le)
    linarith only [haux,hscale]
  rw [← Real.le_log_iff_exp_le (pow_pos hq _), Real.log_pow, Nat.cast_add, Nat.cast_one]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.one_sub_inv_le_log_of_pos hq)
    (by positivity : 0 ≤ (a:ℝ)+1))
  have he : 1-q⁻¹ = (q-1)/q := by rw [sub_div, div_self hq.ne', one_div]
  rw [he, ← mul_div_assoc, div_le_div_iff₀ hc hq]
  linarith only [hprod]

theorem power_lower {a b : ℕ} {c q : ℝ}
    (hc : 0 < c) (hq : 0 < q) (hq1 : q ≤ 1)
    (hs : (1-q)*(c*(a:ℝ)^2) ≤ q*(b:ℝ)) (hb : b ≤ 2*a) (ha : 4/c ≤ (a:ℝ)) :
    Real.exp (-8/c) ≤ q^(a+1) := by
  have ha' : 0 < a := Nat.cast_pos.mp (lt_of_lt_of_le (by positivity : 0 < 4/c) ha)
  refine le_trans (Real.exp_le_exp.mpr ?_) (power_lower_of_pos hc hq hq1 hs hb ha')
  exact div_le_div_of_nonneg_right (by norm_num) hc.le

end FixedRank.CompactEdge
