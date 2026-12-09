import BinarySource.Margin
import Mathlib.Data.Nat.Choose.Sum

namespace FixedRank.BoundedGain
open Finset
variable {a m s : ℕ} {z t δ P M : ℝ}

theorem binomial (a m : ℕ) (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    (1-z)^a * z^m * ((a+m).choose a : ℝ) ≤ 1 := by
  have h : 0 ≤ 1-z := sub_nonneg.mpr hz1
  have hs := single_le_sum
    (f:=fun k : ℕ => (1-z)^k * z^(a+m-k) * ((a+m).choose k : ℝ))
    (fun k _ => by positivity) (show a ∈ range (a+m+1) by simp)
  rw [← add_pow,sub_add_cancel,one_pow,Nat.add_sub_cancel_left] at hs
  exact hs

theorem marked (ha : 1 ≤ a) (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1) :
    (1-z*t)^a * (z*t)^s * ((s+a-1).choose (a-1) : ℝ) ≤ 1 := by
  have hlt := (mul_le_of_le_one_right hz.le ht1).trans hz1.le
  have he : (s+a-1).choose (a-1) ≤ (a+s).choose a := by
    rw [Nat.add_comm a s]
    exact BinarySource.choose_bound a s ha
  exact (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr he)
    (mul_nonneg (pow_nonneg (sub_nonneg.mpr hlt) _) (by positivity))).trans
      (binomial a s (by positivity) hlt)

theorem normalized (ha : 1 ≤ a) (hz : 0 < z) (hz1 : z < 1)
    (ht : 0 < t) (ht1 : t ≤ 1) (hp : 0 < P)
    (hprod : P ≤ (1-z)^a * (1-z*t)^a * (1-z*t^2)^(a-1))
    (hsave : Real.exp (2*δ*a) * (1-z*t^2)^(a-1) ≤ z^s)
    (hl : Real.exp (-δ*a) ≤ P * z^m * (t^s * M)) :
    Real.exp (δ*a) * ((a+m).choose a : ℝ) * ((s+a-1).choose (a-1) : ℝ) ≤ M := by
  have hb := binomial a m hz.le hz1.le
  have hc := marked (s:=s) ha hz hz1 ht ht1
  have htn := sub_nonneg.mpr ((mul_le_of_le_one_right hz.le ht1).trans hz1.le)
  have htc := sub_nonneg.mpr ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1 (n:=2))).trans hz1.le)
  have h0 := sub_nonneg.mpr hz1.le
  have h1 := mul_le_mul hb hc (by positivity) zero_le_one
  have h2 := mul_le_mul h1 hsave (by positivity) (by positivity)
  apply le_of_mul_le_mul_left _ (by positivity : 0 < P * z^m * t^s)
  rw [← mul_assoc] at hl
  refine le_trans ?_ hl
  apply le_of_mul_le_mul_left _ (by positivity : 0 < z^s * Real.exp (δ*a))
  calc
    _ ≤ z^s * Real.exp (δ*a) *
        ((1-z)^a * (1-z*t)^a * (1-z*t^2)^(a-1) * z^m * t^s *
         (Real.exp (δ*a) * ((a+m).choose a : ℝ) * ((s+a-1).choose (a-1) : ℝ))) := by gcongr
    _ = ((1-z)^a * z^m * ((a+m).choose a : ℝ) *
         ((1-z*t)^a * (z*t)^s * ((s+a-1).choose (a-1) : ℝ))) *
         (Real.exp (2*δ*a) * (1-z*t^2)^(a-1)) := by
      rw [show 2*δ*(a:ℝ) = δ*a+δ*a by ring,Real.exp_add,mul_pow z]
      ring
    _ ≤ 1*1*z^s := h2
    _ = _ := by rw [mul_assoc (z^s),← Real.exp_add,show δ*(a:ℝ)+ -δ*a = 0 by ring,
                      Real.exp_zero,mul_one,one_mul,mul_one]

end FixedRank.BoundedGain
