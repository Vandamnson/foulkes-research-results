import DoubleEuler.Rows
import DoubleEuler.Record

/-! Sum the row estimates. The row with last entry zero is
one-dimensional apart from its constant factor. -/
namespace FixedRank.DoubleEuler
open Finset
noncomputable section

def geom (a : ℕ) (x : ℝ) := ∑ j : Fin (a+1), x ^ j.val

theorem geom_le {x : ℝ} (hx : 0 ≤ x) (hu : x < 1) (a : ℕ) :
    geom a x ≤ (1-x)⁻¹ := by
  rw [geom,Fin.sum_univ_eq_sum_range (fun n => x^n),← one_div,le_div_iff₀ (sub_pos.mpr hu),
    geom_sum_mul_neg]
  exact sub_le_self _ (pow_nonneg hx _)

theorem geom_nonneg {x : ℝ} (hx : 0 ≤ x) (a : ℕ) : 0 ≤ geom a x :=
  sum_nonneg fun _ _ => pow_nonneg hx _

theorem powers {D : ℕ} {q : ℝ} (hd : 0 < (D:ℝ)) (he : q = Real.exp (-1/D)) (k : ℕ) :
    ∑ i : Fin (k+1), q^i.val ≤ D+1 := by
  have hu : q < 1 := he.symm ▸ Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) hd)
  refine (geom_le (he.symm ▸ (Real.exp_pos _).le) hu k).trans ?_
  rw [inv_le_iff_one_le_mul₀ (sub_pos.mpr hu)]
  have h := FirstStrip.ratio hd he 0
  simp only [Nat.cast_zero,zero_add,pow_one] at h
  linarith

theorem geom_row {v x : ℝ} (hv : 0 < v) (hu : v < 1) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (a k : ℕ) : ∏ j : Fin (k+1), geom a (x*v^j.val) ≤ geom a x * row v x k := by
  rw [Fin.prod_univ_succ,Fin.val_zero,pow_zero,mul_one]
  apply mul_le_mul_of_nonneg_left _ (geom_nonneg hx _)
  simp only [Fin.val_succ]
  rw [Fin.prod_univ_eq_prod_range (fun j => geom a (x*v^(j+1)))]
  exact prod_le_prod₀ (fun _ _ => geom_nonneg (by positivity) _) fun i _ =>
    geom_le (by positivity) ((mul_le_of_le_one_left (by positivity) hx').trans_lt
      (pow_lt_one₀ hv.le hu (Nat.succ_ne_zero i))) a

theorem rectangular {D E : ℕ} {q v : ℝ} (hd : 0 < (D:ℝ)) (he : 0 < (E:ℝ))
    (hq : q = Real.exp (-1/D)) (hv : v = Real.exp (-1/E)) (a k : ℕ) :
    ∏ z : Box k, geom a (value q v z) ≤
      (a+1:ℝ) * Real.exp (4*D + (D+1)*(4*E)) := by
  have qp : 0 < q := hq.symm ▸ Real.exp_pos _
  have vp : 0 < v := hv.symm ▸ Real.exp_pos _
  have qu : q < 1 := hq.symm ▸ Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) hd)
  have vu : v < 1 := hv.symm ▸ Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) he)
  rw [Fintype.prod_prod_type]
  refine le_trans (prod_le_prod₀ (fun _ _ => prod_nonneg fun _ _ =>
    geom_nonneg (by unfold value; positivity) _) (fun i _ =>
      geom_row vp vu (pow_nonneg qp.le i.val) (pow_le_one₀ qp.le qu.le) a k)) ?_
  rw [prod_mul_distrib,Real.exp_add,← mul_assoc]
  refine mul_le_mul ?_ ?_ (prod_nonneg fun i _ =>
    (row_pos vp vu (pow_le_one₀ qp.le qu.le) _).le) (by positivity)
  · have hz := geom_row qp qu (by norm_num : (0:ℝ) ≤ 1) le_rfl a k
    simp only [one_mul] at hz
    have h1 : geom a 1 = (a+1:ℝ) := by simp [geom]
    rw [h1] at hz
    exact hz.trans (mul_le_mul_of_nonneg_left (full hd hq qu k) (by positivity))
  · refine le_trans (prod_le_prod₀ (fun i _ =>
      (row_pos vp vu (pow_le_one₀ qp.le qu.le) _).le)
      (fun i _ => row_le he hv vu (pow_nonneg qp.le i.val) (pow_le_one₀ qp.le qu.le) k)) ?_
    rw [← Real.exp_sum,← sum_mul,Real.exp_le_exp]
    exact mul_le_mul_of_nonneg_right (powers hd hq k) (by positivity)

end
end FixedRank.DoubleEuler
