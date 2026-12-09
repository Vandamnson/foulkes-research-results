import TiltIntegral.Envelope

/-! Express the linear and cubic remainders as a single polynomial
on the natural angular scale. -/
namespace FixedRank.TiltIntegral
open Decay Weighted
noncomputable section
variable {d a g : ℕ}

def charge (d : ℕ) (K : ℝ) : ℝ :=
  (2 * (factor d:ℝ)) * Real.exp K + 6 * (2 * (factor d:ℝ))^3 * Real.exp 1

theorem charge_nonneg (d : ℕ) (K : ℝ) : 0 ≤ charge d K := by unfold charge; positivity

theorem scaled_remainder (a : ℕ) (K : ℝ) (hg : d+2 ≤ g) {t : ℝ} (ht : 0 ≤ t) :
    let B := 2 * ((g:ℝ)*t)
    (B * Real.exp K + (a:ℝ) * (6*B^3) * Real.exp 1) * Real.sqrt a ≤
      charge d K * poly 3 (scale d a g * t) := by
  intro B
  let Y := scale d a g * t
  let L := 2 * (factor d:ℝ)
  have hY : 0 ≤ Y := by unfold Y scale; positivity
  have hB : 0 ≤ B := by unfold B; positivity
  have hL : 0 ≤ L := by unfold L; positivity
  have hg' : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg)
  have h : B * Real.sqrt a ≤ L * poly 1 Y := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (poly_one Y) hL)
    unfold B L Y scale
    calc
      _ ≤ 2 * (((factor d:ℝ) * (width d g:ℝ))*t) * Real.sqrt a := by gcongr
      _ = _ := by ring
  have h3 := pow_le_pow_left₀ (mul_nonneg hB (Real.sqrt_nonneg _)) h 3
  rw [mul_pow L, show poly 1 Y ^ 3 = poly 3 Y by rw [poly, pow_one, poly]] at h3
  have h1 := h.trans (mul_le_mul_of_nonneg_left (poly_mono (by decide : 1 ≤ 3) Y) hL)
  calc
    _ = (B * Real.sqrt a) * Real.exp K + 6 * (B * Real.sqrt a)^3 * Real.exp 1 := by
      rw [mul_pow B (Real.sqrt a), pow_succ (Real.sqrt a) 2, Real.sq_sqrt (Nat.cast_nonneg _)]
      ring
    _ ≤ (L * poly 3 Y) * Real.exp K + 6 * (L^3 * poly 3 Y) * Real.exp 1 :=
      add_le_add (mul_le_mul_of_nonneg_right h1 (Real.exp_pos _).le)
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h3 (by norm_num)) (Real.exp_pos _).le)
    _ = _ := by unfold charge L Y; ring

end
end FixedRank.TiltIntegral
