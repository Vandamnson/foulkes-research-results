import Concentration.Error
import Mathlib.Algebra.Order.Floor.Ring

namespace FixedRank.Concentration

open Filter

theorem cutoff_bounds {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ a : ℕ in atTop,
      ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) ≤ ε * (a : ℝ) / 16 ∧
      ε * (a : ℝ) / 64 ≤ ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) ∧
      (ε / 64) ^ 2 * (a : ℝ) ^ 2 ≤
        ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) *
          (((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) + 1) := by
  obtain ⟨N, hN⟩ := exists_nat_ge (64 / ε)
  filter_upwards [eventually_ge_atTop N] with a ha
  have haR : 64 / ε ≤ (a : ℝ) := hN.trans (by exact_mod_cast ha)
  have hx0 : 0 ≤ ε * (a : ℝ) / 32 := by positivity
  have hεa : 64 ≤ ε * (a : ℝ) := by
    have h64 : 64 ≤ (a : ℝ) * ε := (div_le_iff₀ hε).1 haR
    linarith [mul_comm (a : ℝ) ε]
  have h1 : ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) ≤ ε * (a : ℝ) / 32 :=
    Nat.floor_le hx0
  have h2 : ε * (a : ℝ) / 32 < ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) + 1 :=
    Nat.lt_floor_add_one _
  have h0 : (0 : ℝ) ≤ ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) := Nat.cast_nonneg _
  have hpos : 0 ≤ ε * (a : ℝ) / 64 := by positivity
  have hlow : ε * (a : ℝ) / 64 ≤ ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) := by
    linarith
  refine ⟨by linarith, hlow, ?_⟩
  calc (ε / 64) ^ 2 * (a : ℝ) ^ 2
        = (ε * (a : ℝ) / 64) * (ε * (a : ℝ) / 64) := by ring
    _ ≤ ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) * ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) :=
        mul_le_mul hlow hlow hpos h0
    _ ≤ ((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) *
          (((⌊ε * (a : ℝ) / 32⌋₊ : ℕ) : ℝ) + 1) :=
        mul_le_mul_of_nonneg_left (by linarith) h0

end FixedRank.Concentration
