import Extraction.Gaussian
import Extraction.GaussianBounds

/-! An exact tolerance for the shifted Gaussian model. The tolerance
shrinks as row gaps become small compared with the variance. -/
namespace FixedRank.Extraction
open Finset
variable {n : ℕ}

theorem gaussian_model (l : Fin n → ℝ) (μ t : ℝ) :
    (∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) * gaussShift l μ t σ) =
      gaussShift l μ t 1 * gaussianProduct l t := by
  rw [alternating_gaussian_sum, gaussianProduct]
  congr 1
  refine prod_congr rfl fun j _ => ?_
  simp only [filter_gt_eq_Iio, gaussianGap, neg_div]

theorem gaussian_model_lower {l : Fin n → ℝ} (hl : Antitone l) (μ : ℝ) {t B : ℝ}
    (ht : 0 < t) (hg : ∀ i j, i < j → gaussianGap l i j ≤ B*t) :
    gaussShift l μ t 1 * gaussianFloor l t B ≤
      ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) * gaussShift l μ t σ := by
  rw [gaussian_model]
  exact mul_le_mul_of_nonneg_left (gaussian_product_bounds hl ht hg).1 (Real.exp_pos _).le

end FixedRank.Extraction
