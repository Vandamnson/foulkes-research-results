import Tilt.Real
import Tilt.Brackets

/-! Changing the available scalar degree on one transverse vector
gives a finite product of ratios of geometric sums. -/
namespace FixedRank.Matched
open Tilt Finset

theorem line_product {q : ℝ} (hq : 0 < q) (m t : ℕ) :
    realG q m t * fac q m = ∏ j ∈ range m, br q (t + j + 1) := by
  apply mul_right_cancel₀ (fac_pos hq t).ne'
  calc
    realG q m t * fac q m * fac q t = fac q (m + t) :=
      gaussian_fac q (realG q) (realG_zero_left q) (realG_zero_right q) (realG_step q) m t
    _ = fac q t * ∏ j ∈ range m, br q (t + j + 1) := by
      rw [Nat.add_comm m t]
      exact prod_range_add (fun j => br q (j + 1)) t m
    _ = (∏ j ∈ range m, br q (t + j + 1)) * fac q t := mul_comm _ _

theorem line_ratio {q : ℝ} (hq : 0 < q) (m t D : ℕ) :
    realG q m t / realG q m (t + D) =
      ∏ j ∈ range m, (br q (t + j + 1) / br q (t + j + 1 + D)) := by
  have he : (∏ j ∈ range m, br q (t + j + 1 + D)) =
      ∏ j ∈ range m, br q (t + D + j + 1) := by
    refine prod_congr rfl (fun j _ => congrArg (br q) ?_)
    omega
  rw [prod_div_distrib, he, ← line_product hq m t, ← line_product hq m (t + D)]
  exact (mul_div_mul_right _ _ (fac_pos hq m).ne').symm

end FixedRank.Matched
