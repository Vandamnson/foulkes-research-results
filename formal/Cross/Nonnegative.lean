import Cross.Unsigned
import Cross.Profile

/-! The rectangle factor is constant on each profile. Grouping before
taking signs therefore leaves a sum of products of nonnegative integers. -/
namespace FixedRank.Cross
open Thin Finset

theorem rect_coeff_nonneg {n g d : ℕ} (p : Pool n g d) (r : ℕ) :
    0 ≤ PowerSeries.coeff r (rectSeries p) := by
  rw [rectSeries, PowerSeries.coeff_X_pow_mul']
  split
  · rw [gaussian_coeff]
    exact Nat.cast_nonneg _
  · exact le_rfl

theorem rect_eq_of_profile {n g d : ℕ} {p q : Pool n g d} (h : profile p = profile q) :
    rectSeries p = rectSeries q := by
  obtain ⟨hc,hw⟩ := profile_preserves h
  rw [rectSeries, rectSeries, hc, hw]

theorem raw_nonneg (n g r : ℕ) {d : ℕ} (t : Shape d) (ht : Antitone t) :
    0 ≤ PowerSeries.coeff r (rawSeries n g t) := by
  have hm : ∀ p ∈ (univ : Finset (Pool n g d)),
      profile p ∈ (univ : Finset (Pool n g d)).image profile :=
    fun p hp => mem_image_of_mem _ hp
  rw [raw_coeff, ← sum_fiberwise_of_maps_to hm]
  refine sum_nonneg fun u hu => ?_
  obtain ⟨p,_,rfl⟩ := mem_image.mp hu
  refine le_of_le_of_eq (mul_nonneg (profile_sum p t ht) (rect_coeff_nonneg p r)) ?_
  rw [sum_mul]
  refine sum_congr rfl fun q hq => ?_
  rw [rect_eq_of_profile (mem_filter.mp hq).2]

end FixedRank.Cross
