import Walls.Estimate
import Decay.Uniform

/-! Each of the two angular products contributes one factor for each
unordered pair of coordinates, including the coordinate fixed at zero. -/
namespace FixedRank.Weighted
open Finset

def pairs (n : ℕ) : ℕ := ∑ j : Fin n, j.val

theorem angular_bound {n : ℕ} (φ : Fin n → ℝ) {δ : ℝ} (hd : 0 ≤ δ)
    (hφ : ∀ i, |φ i| ≤ δ) :
    Walls.angularProduct φ ^ 2 ≤ (2 * δ) ^ (2 * pairs n) := by
  have h : Walls.angularProduct φ ≤ (2 * δ) ^ pairs n := by
    calc
      _ ≤ ∏ j : Fin n, ∏ _i ∈ univ.filter (· < j), 2 * δ := by
        unfold Walls.angularProduct
        refine prod_le_prod₀ (fun _ _ => prod_nonneg fun _ _ => abs_nonneg _) ?_
        intro j _
        refine prod_le_prod₀ (fun _ _ => abs_nonneg _) fun i _ => ?_
        rw [two_mul]
        exact (abs_sub _ _).trans (add_le_add (hφ j) (hφ i))
      _ = _ := by
        simp only [prod_const, filter_gt_eq_Iio, Fin.card_Iio]
        exact prod_pow_eq_pow_sum _ _ _
  have hp : 0 ≤ Walls.angularProduct φ := by
    unfold Walls.angularProduct
    exact prod_nonneg fun _ _ => prod_nonneg fun _ _ => abs_nonneg _
  rw [Nat.mul_comm 2 (pairs n), pow_mul, pow_two, pow_two]
  exact mul_le_mul h h hp (pow_nonneg (mul_nonneg (by norm_num) hd) _)

theorem angular_radius {d : ℕ} (θ : Fin (d+1) → ℝ) :
    Walls.angularProduct (Fin.cons 0 θ : Fin (d+2) → ℝ) ^ 2 ≤
      (2 * Decay.radius θ) ^ (2 * pairs (d+2)) := by
  apply angular_bound _ (Decay.radius_nonneg θ)
  intro i
  refine Fin.cases ?_ (fun k => ?_) i
  · simpa only [Fin.cons_zero, abs_zero] using Decay.radius_nonneg θ
  · simpa only [Fin.cons_succ] using Decay.radius_le θ k

end FixedRank.Weighted
