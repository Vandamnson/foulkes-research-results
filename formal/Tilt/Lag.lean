import Tilt.Block

/-! A finite lag argument gives a uniform cosine deficit without
taking limits or dividing by a sine. -/
namespace FixedRank.Tilt
open Finset Real
variable {L : ℕ} {φ η : ℝ}

theorem lag (hL : 2 ≤ L) (hη : 0 < η) (hπ : 2*η ≤ π)
    (hsize : 3*η ≤ (L:ℝ)*|φ|) (hφ : |φ| ≤ π) :
    ∃ h : ℕ, 2*h ≤ L ∧ η ≤ (h:ℝ)*|φ| ∧ (h:ℝ)*|φ| ≤ π := by
  classical
  by_cases h : η ≤ |φ|
  · exact ⟨1, hL, by simpa using h, by simpa using hφ⟩
  have ht : (L:ℝ) ≤ 3*((L/2:ℕ):ℝ) := by
    exact_mod_cast (show L ≤ 3*(L/2) by omega)
  have hl : η ≤ ((L/2:ℕ):ℝ)*|φ| := by
    linarith [mul_le_mul_of_nonneg_right ht (abs_nonneg φ)]
  have ex : ∃ k : ℕ, η ≤ (k:ℝ)*|φ| := ⟨L/2, hl⟩
  have hle := Nat.find_min' ex hl
  have hlow := Nat.find_spec ex
  refine ⟨Nat.find ex, by omega, hlow, ?_⟩
  have hp : 0 < Nat.find ex := by
    by_contra! hz
    rw [Nat.eq_zero_of_le_zero hz, Nat.cast_zero, zero_mul] at hlow
    exact hη.not_ge hlow
  have hs := Nat.find_min ex (show Nat.find ex-1 < Nat.find ex by omega)
  rw [Nat.cast_sub hp, Nat.cast_one] at hs
  linarith

theorem deficit (hL : 2 ≤ L) (hη : 0 < η) (hπ : 2*η ≤ π)
    (hsize : 3*η ≤ (L:ℝ)*|φ|) (hφ : |φ| ≤ π) (x : ℝ) :
    (L:ℝ) * (1 - cos η) ≤ 8 * ∑ i ∈ range L, (1 - cos (x + (i:ℝ)*φ)) := by
  obtain ⟨h,hh,hl,hu⟩ := lag hL hη hπ hsize hφ
  apply le_trans _ (block_cost hh x φ)
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  apply sub_le_sub_left
  have he : |(h:ℝ)*φ| = (h:ℝ)*|φ| := by rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg h)]
  have hc := cos_le_cos_of_nonneg_of_le_pi hη.le hu hl
  rwa [← he, cos_abs] at hc

end FixedRank.Tilt
