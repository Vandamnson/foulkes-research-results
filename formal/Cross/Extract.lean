import Cross.Double
import Cross.Unsigned
import Series.Weight

/-! Extract the minor at fixed binary exponents. Every shifted transverse
exponent has the required total degree, so the same pool indexes each term. -/
namespace FixedRank.Cross
open Finset

theorem minor_eq {n g d x r : ℕ} (v : Shape d) (h : x+r+mass v = n*g) :
    minor (Series.weights n g) x r v = PowerSeries.coeff r (rawSeries n g v) := by
  rw [minor, Series.clear, raw_coeff]
  simp_rw [Layers.weightTerm, sum_mul]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun σ _ => ?_
  have hm : (x : ℤ) + r + ∑ i, (shifted v i + (σ i).val) = (n : ℤ)*g := by
    rw [sum_add_distrib, shift_sum, Equiv.sum_comp σ (fun i => (i.val : ℤ)),
      sub_add_cancel]
    exact_mod_cast h
  rw [Series.weights, slice_weight r (fun i => shifted v i + (σ i).val) x hm,
    Nat.cast_sum, mul_sum]
  refine sum_congr rfl fun p _ => ?_
  rw [rect_count]
  by_cases he : ∀ i : Fin (d+1), (Thin.posSum p.val i.succ : ℤ) = shifted v i + (σ i).val
  · simp [tail,he]
  · simp [tail,he]

end FixedRank.Cross
