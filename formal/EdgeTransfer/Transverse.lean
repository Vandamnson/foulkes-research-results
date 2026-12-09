import EdgeWall.Grouped
import Variation.Bounds

/-! Uniform bounds for the two factors involving the third row. -/
namespace FixedRank.EdgeTransfer
open EdgeWall Conditioned

theorem root_bound {t : ℝ} (ht : 0 ≤ t) (ht1 : t ≤ 1) (w : ℝ) :
    ‖1 - (t:ℂ)*wave w‖ ≤ 2 ∧ ‖1 - (t:ℂ)*wave w - (1-t:ℂ)‖ ≤ |w| := by
  have he : ‖(t:ℂ)‖ = t := by rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg ht]
  constructor
  · refine (norm_sub_le _ _).trans ?_
    rw [norm_mul,he,wave_norm,norm_one,mul_one]
    linarith
  · rw [show 1 - (t:ℂ)*wave w - (1-t:ℂ) = -(t:ℂ)*(wave w - 1) by ring,norm_mul,norm_neg,he]
    exact (mul_le_of_le_one_left (norm_nonneg _) ht1).trans (Variation.wave_bound w)

theorem transverse_bound {t : ℝ} (ht : 0 ≤ t) (ht1 : t ≤ 1) (y w : ℝ) :
    ‖transverse t y w‖ ≤ 4 ∧
    ‖transverse t y w - ((1-t:ℝ):ℂ)^2‖ ≤ 4*(|y|+|w|) := by
  have hdiv : (t:ℂ)*wave w/wave y = (t:ℂ)*wave (w-y) := by
    rw [mul_div_assoc,wave,wave,wave,← Complex.exp_sub]
    push_cast
    rw [mul_sub]
  rw [transverse,hdiv]
  obtain ⟨h1,h1'⟩ := root_bound ht ht1 w
  obtain ⟨h2,h2'⟩ := root_bound ht ht1 (w-y)
  constructor
  · rw [norm_mul]
    exact (mul_le_mul h1 h2 (norm_nonneg _) (by norm_num)).trans (by norm_num)
  · have hk : ‖(1-t:ℂ)‖ ≤ 1 := by
      rw [← Complex.ofReal_one, ← Complex.ofReal_sub, Complex.norm_real,Real.norm_eq_abs,
        abs_of_nonneg (sub_nonneg.mpr ht1)]
      exact sub_le_self _ ht
    have he (u v r : ℂ) : u*v-r^2 = (u-r)*v+r*(v-r) := by ring
    rw [Complex.ofReal_sub,Complex.ofReal_one,he]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul,norm_mul]
    refine (add_le_add (mul_le_mul h1' h2 (norm_nonneg _) (abs_nonneg _))
      (mul_le_mul hk h2' (norm_nonneg _) zero_le_one)).trans ?_
    linarith [abs_sub w y,abs_nonneg y,abs_nonneg w]

end FixedRank.EdgeTransfer
