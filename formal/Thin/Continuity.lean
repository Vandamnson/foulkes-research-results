import Thin.Alphabet
import Mathlib.RingTheory.PowerSeries.Basic

/-! Coefficientwise agreement up to a fixed degree is preserved by
left multiplication and by the vertical strip operation `removeLetter`. -/
namespace FixedRank.Thin
open Finset

theorem coeff_left_mul_congr {r : ℕ} (c f g : PowerSeries ℤ)
    (h : ∀ i ≤ r, PowerSeries.coeff i f = PowerSeries.coeff i g) :
    PowerSeries.coeff r (c * f) = PowerSeries.coeff r (c * g) := by
  rw [PowerSeries.coeff_mul, PowerSeries.coeff_mul]
  refine Finset.sum_congr rfl fun p hp => ?_
  have hp' := Finset.mem_antidiagonal.mp hp
  rw [h p.2 (by omega)]

theorem remove_congr {d r : ℕ} {S : Finset (Shape d)} (z : PowerSeries ℤ)
    (f g : Shape d → PowerSeries ℤ)
    (h : ∀ m ∈ S, ∀ i ≤ r, PowerSeries.coeff i (f m) = PowerSeries.coeff i (g m))
    (l : Shape d) :
    PowerSeries.coeff r (removeLetter S z f l) = PowerSeries.coeff r (removeLetter S z g l) := by
  unfold removeLetter
  rw [map_sum, map_sum]
  refine Finset.sum_congr rfl fun t ht => ?_
  split_ifs
  · exact coeff_left_mul_congr _ _ _ (h t ht)
  · rfl

end FixedRank.Thin

