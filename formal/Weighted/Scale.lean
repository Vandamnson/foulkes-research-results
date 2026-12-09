import Decay.Uniform
import Mathlib.Analysis.Real.Sqrt

/-! Express the angular cutoff in coordinates scaled by the square
root of count times the box width. -/
namespace FixedRank.Weighted
open Decay
noncomputable section
variable {d a g A : ℕ}

def scale (d a g : ℕ) : ℝ := (width d g : ℝ) * Real.sqrt a

theorem scale_pos (ha : 1 ≤ a) (hg : d+2 ≤ g) : 0 < scale d a g :=
  mul_pos (Nat.cast_pos.mpr (width_pos hg)) (Real.sqrt_pos.mpr (Nat.cast_pos.mpr ha))

theorem scaled_loss (d a g : ℕ) (t : ℝ) (ht : 0 ≤ t) :
    (a:ℝ) * loss d g t =
      rate d * (min (scale d a g * t) (Real.sqrt a))^2 := by
  have he : min (scale d a g * t) (Real.sqrt a) =
      Real.sqrt a * min 1 ((width d g:ℝ) * t) := by
    rw [mul_min_of_nonneg _ _ (Real.sqrt_nonneg _), mul_one, min_comm]
    unfold scale
    rw [mul_comm (width d g : ℝ), mul_assoc]
  rw [he, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), loss, abs_of_nonneg ht]
  ring

theorem scaled_clip (hga : g ≤ A*a) {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ Real.pi) :
    scale d a g * t ≤ (1+(A:ℝ)*Real.pi) *
      (1 + (min (scale d a g * t) (Real.sqrt a))^2)^2 := by
  let x := scale d a g * t
  have hA : 0 ≤ (A:ℝ) * Real.pi := by positivity
  rcases le_total x (Real.sqrt a) with h | h
  · rw [min_eq_left h]
    have hb : x ≤ 1+x^2 := by nlinarith [sq_nonneg (x-1)]
    exact hb.trans ((le_self_pow₀ (by nlinarith : 1 ≤ 1+x^2) (by norm_num : 2 ≠ 0)).trans
      (le_mul_of_one_le_left (sq_nonneg _) (le_add_of_nonneg_right hA)))
  · rw [min_eq_right h, Real.sq_sqrt (Nat.cast_nonneg _)]
    have hg : (width d g : ℝ) ≤ (A:ℝ)*a := by
      exact_mod_cast (Nat.div_le_self g (d+2)).trans hga
    have hsq : Real.sqrt a ≤ 1+(a:ℝ) := by
      nlinarith [Real.sq_sqrt (Nat.cast_nonneg a : 0 ≤ (a:ℝ)), sq_nonneg (Real.sqrt a - 1)]
    calc
      _ ≤ ((A:ℝ)*a) * (1+(a:ℝ)) * Real.pi :=
        mul_le_mul (mul_le_mul hg hsq (Real.sqrt_nonneg _) (by positivity)) ht' ht (by positivity)
      _ = ((A:ℝ)*Real.pi) * ((a:ℝ) * (1+(a:ℝ))) := by ring
      _ ≤ _ := mul_le_mul (le_add_of_nonneg_left zero_le_one)
        (by nlinarith [Nat.cast_nonneg (α := ℝ) a]) (by positivity) (by positivity)

end
end FixedRank.Weighted
