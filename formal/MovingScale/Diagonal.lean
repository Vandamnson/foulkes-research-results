import MovingScale.Small
import Shells.Common

/-! When the count radius is small, all added diagonals have a uniform
bound, even when the transverse radius approaches one. -/
namespace FixedRank.MovingScale
open Tilt Shells Conditioned Finset
noncomputable section

theorem neg_log {p : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 1/2) :
    -Real.log (1-p) ≤ 2*p := by
  have h : 0 < 1-p := by linarith
  have hl := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
  rw [Real.log_inv] at hl
  refine hl.trans ?_
  rw [show (1-p)⁻¹-1 = p/(1-p) by field_simp; ring,div_le_iff₀ h]
  nlinarith only [mul_le_mul_of_nonneg_left hp1 hp]

theorem diagonal_bound {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (r : ℕ) :
    scalar z q t r ≤ z * Real.exp (2*(z*br t (r+1))) := by
  have hz1 : z < 1 := by linarith
  have hp := radius_bounds hz hz1 hq hq1 ht.le ht1 r
  have hd : 0 < ∏ j ∈ range (r+1), (1-radius z q t r j) :=
    prod_pos fun j _ => sub_pos.mpr (hp j).2
  rw [scalar, ← Real.log_le_log_iff (div_pos hz hd) (mul_pos hz (Real.exp_pos _)),
    Real.log_div hz.ne' hd.ne', Real.log_mul hz.ne' (Real.exp_pos _).ne',
    Real.log_exp, Real.log_prod (fun j _ => (sub_pos.mpr (hp j).2).ne'),
    sub_eq_add_neg, ← sum_neg_distrib, add_le_add_iff_left]
  unfold br
  rw [mul_sum, mul_sum]
  refine sum_le_sum fun j _ => ?_
  have hl : radius z q t r j ≤ z*t^j :=
    mul_le_of_le_one_left (by positivity) (pow_le_one₀ hq.le hq1)
  have hu := hl.trans ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1)).trans hz2)
  exact (neg_log (hp j).1 hu).trans (mul_le_mul_of_nonneg_left hl (by norm_num))

theorem extend_width {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1)
    {a r k : ℕ} (hk : 1 ≤ k) (hr : r ≤ k*a) :
    br t (r+1) ≤ (k:ℝ)*br t (a+1) := by
  have hr' : r+1 ≤ k*(a+1) := by rw [Nat.mul_succ]; omega
  exact (br_mono ht hr').trans (br_blocks ht ht1 _ _)

theorem multiplier_bound {a b : ℕ} (hab : a < b) {z : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    {δ : ℝ} (hd : 0 < δ) (hd1 : δ ≤ 1)
    (hsc : ∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ δ) (ψ : Fin 3 → ℝ) :
    ‖multiplier a b z x ψ‖ ≤ δ := by
  have hrad := radius_bounds hz hz1 (hx 1).1 (hx 1).2 (hx 2).1.le (hx 2).2
  rw [multiplier,extra,norm_prod]
  calc
    _ ≤ ∏ _r ∈ Ioc a b, δ := by
      refine prod_le_prod₀ (fun _ _ => norm_nonneg _) ?_
      intro r hr
      exact (diagonal_le hz (hrad r) (wave_norm _).le
        (fun j => (angles_norm _ _ r j).le)).trans (hsc r hr)
    _ ≤ δ := by
      rw [prod_const,Nat.card_Ioc]
      exact pow_le_of_le_one hd.le hd1 (by omega)

end
end FixedRank.MovingScale
