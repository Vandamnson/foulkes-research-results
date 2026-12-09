import Diagonal.Product
import Diagonal.Box
import Proxy.Frequency

/-! Integrating first in the free angles isolates all but one factor.
The remaining anchored factor controls the ends of the shift interval. -/
namespace FixedRank.Diagonal
open Finset Extraction
noncomputable section
variable {r n : ℕ}

def freeError (r : ℕ) (t : ℝ) : ℝ :=
  (r:ℝ) * err t (Real.pi/2) + 2 * Real.exp (-(t/2)*(Real.pi/2)^2) + err t Real.pi

theorem full_product (t μ : ℝ) (k : Fin n → ℤ) :
    (∏ i, full t ((k i : ℝ) - μ)) =
      (mass t : ℂ) ^ n * (Proxy.gauss k μ t : ℂ) := by
  unfold full Proxy.gauss
  rw [prod_mul_distrib, prod_const, card_univ, Fintype.card_fin, ← Complex.ofReal_prod,
    ← Real.exp_sum, ← sum_div, ← sum_neg_distrib]

theorem separate {t : ℝ} (ht : 1 ≤ t) (u : Fin (r+1) → ℝ) :
    ‖average r (fun θ => mean (fun s => box t u s θ)) - ∏ i, full t (u i)‖ ≤
      freeError r t := by
  let P := ∏ i : Fin r, full t (u i.succ)
  let F (s : ℝ) := atom t (u 0) s * ∏ i : Fin r, part t (u i.succ) s
  let G (s : ℝ) := atom t (u 0) s * P
  have hF : Continuous F := by
    apply (atom_continuous t (u 0)).mul
    exact continuous_finsetProd _ fun i _ => continuous_part _ _
  have hG : Continuous G := (atom_continuous t (u 0)).mul continuous_const
  have hm := mean_dist hF hG (product_bound ht u)
  have hP : ‖P‖ ≤ 1 := by
    exact norm_prod_fin_le_one r (fun i => full t (u i.succ)) fun _ => full_norm ht _
  have hg : mean G = part t (u 0) 0 * P := by
    simp only [G, part, mean, add_zero, intervalIntegral.integral_mul_const, div_mul_eq_mul_div]
  have ha : ‖mean G - full t (u 0) * P‖ ≤ err t Real.pi := by
    rw [hg, ← sub_mul, norm_mul]
    exact (mul_le_of_le_one_right (norm_nonneg _) hP).trans
      (part_bound (by linarith : 0 < t) Real.pi_pos.le (u 0) 0 (by simp))
  rw [box_average, Fin.prod_univ_succ]
  change ‖mean F - full t (u 0) * P‖ ≤ _
  have h := dist_triangle (mean F) (mean G) (full t (u 0) * P)
  simp only [dist_eq_norm_sub] at h
  exact h.trans (add_le_add hm ha)

end
end FixedRank.Diagonal
