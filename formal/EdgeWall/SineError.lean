import EdgeNormal.Joint
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace FixedRank.EdgeWall

lemma abs_sin_le (x : ℝ) : |Real.sin x| ≤ |x| := by
  exact Real.abs_sin_le_abs

theorem sine_cubic (x : ℝ) : |Real.sin x - x| ≤ 8 * |x| ^ 3 := by
  have h := (Complex.abs_im_le_norm _).trans (Moments.wave_taylor x)
  simp [Conditioned.wave, Complex.exp_im, pow_two, Complex.div_ofNat_im] at h
  exact h.trans (mul_le_mul_of_nonneg_right (by norm_num) (by positivity))

theorem part1
    (L t : ℝ) (hL : 0 ≤ L) :
    |2 * Real.sin (t / 2) * Real.sin (L * t / 2) - t * Real.sin (L * t / 2)|
      ≤ L * |t| ^ 4 := by
  have ht2 : |t / 2| = |t| / 2 := by rw [abs_div, abs_two]
  have hLt : |L * t / 2| = L * |t| / 2 := by
    rw [abs_div, abs_mul, abs_of_nonneg hL, abs_two]
  have h1 : |2 * Real.sin (t / 2) - t| ≤ 2 * |t| ^ 3 := by
    have h' := sine_cubic (t / 2)
    rw [ht2] at h'
    have e : 2 * Real.sin (t / 2) - t = 2 * (Real.sin (t / 2) - t / 2) := by ring
    rw [e, abs_mul, abs_two]
    have : 8 * (|t| / 2) ^ 3 = |t| ^ 3 := by ring
    linarith
  have h2 : |Real.sin (L * t / 2)| ≤ L * |t| / 2 := by
    have := abs_sin_le (L * t / 2)
    rwa [hLt] at this
  have e : 2 * Real.sin (t / 2) * Real.sin (L * t / 2) - t * Real.sin (L * t / 2)
      = (2 * Real.sin (t / 2) - t) * Real.sin (L * t / 2) := by ring
  rw [e, abs_mul]
  calc |2 * Real.sin (t / 2) - t| * |Real.sin (L * t / 2)|
      ≤ 2 * |t| ^ 3 * (L * |t| / 2) :=
        mul_le_mul h1 h2 (abs_nonneg _) (by positivity)
    _ = L * |t| ^ 4 := by ring

theorem part2
    (L t : ℝ) (hL : 0 ≤ L) :
    |2 * Real.sin (t / 2) * Real.sin (L * t / 2) - L * t ^ 2 / 2|
      ≤ (L + L ^ 3) * |t| ^ 4 := by
  have hLt : |L * t / 2| = L * |t| / 2 := by
    rw [abs_div, abs_mul, abs_of_nonneg hL, abs_two]
  have hA := part1 L t hL
  have hB : |t * (Real.sin (L * t / 2) - L * t / 2)| ≤ L ^ 3 * |t| ^ 4 := by
    rw [abs_mul]
    have h' := sine_cubic (L * t / 2)
    rw [hLt] at h'
    calc |t| * |Real.sin (L * t / 2) - L * t / 2|
        ≤ |t| * (8 * (L * |t| / 2) ^ 3) :=
          mul_le_mul_of_nonneg_left h' (abs_nonneg _)
      _ = L ^ 3 * |t| ^ 4 := by ring
  have e : 2 * Real.sin (t / 2) * Real.sin (L * t / 2) - L * t ^ 2 / 2
      = (2 * Real.sin (t / 2) * Real.sin (L * t / 2) - t * Real.sin (L * t / 2))
        + t * (Real.sin (L * t / 2) - L * t / 2) := by ring
  rw [e]
  calc _ ≤ |2 * Real.sin (t / 2) * Real.sin (L * t / 2) - t * Real.sin (L * t / 2)|
          + |t * (Real.sin (L * t / 2) - L * t / 2)| := abs_add_le _ _
    _ ≤ L * |t| ^ 4 + L ^ 3 * |t| ^ 4 := add_le_add hA hB
    _ ≤ (L + L ^ 3) * |t| ^ 4 := by rw [add_mul]

end FixedRank.EdgeWall
