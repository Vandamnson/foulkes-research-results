import Saddle.Alphabet
import Saddle.Minimum
import Saddle.Unique

/-! Real radii for calibrated homogeneous cell parameters.

For `t : Fin (n+1) → ℝ` put `z = exp (-t 0)` and `x_i = exp (-(t i - t 0)/g)`.
For every degree-`g` cell `k` the monomial `z * ∏ i, x_i ^ k_i` is exactly
`exp (-cost weight t k)`. The product runs over all coordinates, including
the zeroth one, where `x_0 = 1`. -/

namespace FixedRank.Saddle

noncomputable section

variable {n : ℕ}

/-- The radius attached to the zeroth parameter. -/
def zOf (t : Fin (n+1) → ℝ) : ℝ := Real.exp (-t 0)

/-- The letter radii attached to the calibrated parameters. -/
def xOf (g : ℕ) (t : Fin (n+1) → ℝ) (i : Fin (n+1)) : ℝ :=
  Real.exp (-(t i - t 0) / (g : ℝ))

theorem radii_fin_zero_le (i : Fin (n+1)) : (0 : Fin (n+1)) ≤ i :=
  Fin.le_iff_val_le_val.mpr (by simp)

/-! ### The exact identity -/

theorem radii_identity {g : ℕ} (hg : 0 < g) (t : Fin (n+1) → ℝ) (k : Cell (n+1) g) :
    zOf t * ∏ i, xOf g t i ^ power k i = Real.exp (-cost weight t k) := by
  have hexp : ∀ i, xOf g t i ^ power k i
      = Real.exp ((power k i : ℝ) * (-(t i - t 0) / (g : ℝ))) := by
    intro i
    show Real.exp (-(t i - t 0) / (g : ℝ)) ^ power k i = _
    rw [← Real.exp_nat_mul]
  have key : ∑ i, (power k i : ℝ) * (-(t i - t 0) / (g : ℝ))
      = -(∑ i, weight k i * t i) + t 0 * ∑ i, weight k i := by
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold weight
    ring
  have hw := weight_sum hg k
  rw [hw, mul_one] at key
  simp only [hexp]
  unfold zOf
  rw [← Real.exp_sum, ← Real.exp_add]
  congr 1
  unfold cost
  linarith

/-! ### Bounds on the radii -/

theorem zOf_pos (t : Fin (n+1) → ℝ) : 0 < zOf t := Real.exp_pos _

theorem zOf_lt_one {t : Fin (n+1) → ℝ} (ht : 0 < t 0) : zOf t < 1 := by
  have h := Real.exp_lt_exp.mpr (show -t 0 < 0 by linarith)
  rw [Real.exp_zero] at h
  exact h

theorem xOf_pos (g : ℕ) (t : Fin (n+1) → ℝ) (i : Fin (n+1)) : 0 < xOf g t i :=
  Real.exp_pos _

theorem xOf_le_one {g : ℕ} {t : Fin (n+1) → ℝ} (hmono : Monotone t) (i : Fin (n+1)) :
    xOf g t i ≤ 1 := by
  have h0 : t 0 ≤ t i := hmono (radii_fin_zero_le i)
  have h1 : 0 ≤ (t i - t 0) / (g : ℝ) := div_nonneg (by linarith) (by positivity)
  have h2 : -(t i - t 0) / (g : ℝ) ≤ 0 := by
    rw [neg_div]
    linarith
  have h := Real.exp_le_exp.mpr h2
  rw [Real.exp_zero] at h
  exact h

theorem xOf_zero (g : ℕ) (t : Fin (n+1) → ℝ) : xOf g t 0 = 1 := by
  simp [xOf]

theorem radii_bounds {g : ℕ} {t : Fin (n+1) → ℝ} (hpos : ∀ i, 0 < t i)
    (hmono : Monotone t) :
    (0 < zOf t ∧ zOf t < 1) ∧ (∀ i, 0 < xOf g t i ∧ xOf g t i ≤ 1) ∧ xOf g t 0 = 1 :=
  ⟨⟨zOf_pos t, zOf_lt_one (hpos 0)⟩, fun i => ⟨xOf_pos g t i, xOf_le_one hmono i⟩,
    xOf_zero g t⟩

/-! ### Geometric ratio and occupation -/

theorem radii_geom_ratio (u : ℝ) :
    Real.exp (-u) / (1 - Real.exp (-u)) = occupation u := by
  have h1 : Real.exp (-u) * Real.exp u = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have h2 : (1 - Real.exp (-u)) * Real.exp u = Real.exp u - 1 := by
    linear_combination -h1
  unfold occupation
  rw [← mul_div_mul_right (Real.exp (-u)) (1 - Real.exp (-u)) (Real.exp_pos u).ne', h1, h2]

theorem radii_exp_neg_lt_one {u : ℝ} (hu : 0 < u) : Real.exp (-u) < 1 := by
  have h := Real.exp_lt_exp.mpr (show -u < 0 by linarith)
  rw [Real.exp_zero] at h
  exact h

theorem radii_occupation_pos {u : ℝ} (hu : 0 < u) : 0 < occupation u := by
  have h := Real.exp_lt_exp.mpr hu
  rw [Real.exp_zero] at h
  unfold occupation
  exact one_div_pos.mpr (sub_pos.mpr h)

theorem radii_cost_pos {g : ℕ} (hg : 0 < g) {t : Fin (n+1) → ℝ} (hpos : ∀ i, 0 < t i)
    (hmono : Monotone t) (k : Cell (n+1) g) : 0 < cost weight t k := by
  have h : ∑ i, weight k i * t 0 ≤ cost weight t k := by
    unfold cost
    exact Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (hmono (radii_fin_zero_le i)) (weight_nonneg k i)
  have h2 : ∑ i, weight k i * t 0 = t 0 := by
    rw [← Finset.sum_mul, weight_sum hg k, one_mul]
  linarith [hpos 0]

theorem radii_occupation {g : ℕ} (hg : 0 < g) (t : Fin (n+1) → ℝ) (k : Cell (n+1) g) :
    (zOf t * ∏ i, xOf g t i ^ power k i) / (1 - zOf t * ∏ i, xOf g t i ^ power k i)
      = occupation (cost weight t k) := by
  rw [radii_identity hg t k]
  exact radii_geom_ratio _

theorem radii_occupation_strict {g : ℕ} (hg : 0 < g) {t : Fin (n+1) → ℝ}
    (hpos : ∀ i, 0 < t i) (hmono : Monotone t) (k : Cell (n+1) g) :
    0 < zOf t * ∏ i, xOf g t i ^ power k i ∧
    zOf t * ∏ i, xOf g t i ^ power k i < 1 ∧
    0 < 1 - zOf t * ∏ i, xOf g t i ^ power k i ∧
    (zOf t * ∏ i, xOf g t i ^ power k i) / (1 - zOf t * ∏ i, xOf g t i ^ power k i)
      = occupation (cost weight t k) ∧
    0 < occupation (cost weight t k) := by
  have hc := radii_cost_pos hg hpos hmono k
  refine ⟨?_, ?_, ?_, radii_occupation hg t k, radii_occupation_pos hc⟩ <;>
    rw [radii_identity hg t k]
  · exact Real.exp_pos _
  · exact radii_exp_neg_lt_one hc
  · exact sub_pos.mpr (radii_exp_neg_lt_one hc)

end

end FixedRank.Saddle

