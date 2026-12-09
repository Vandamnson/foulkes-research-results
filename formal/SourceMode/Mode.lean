import SourceMode.Basic

/-! Tilting a positive log-concave sequence so that two consecutive
terms coincide makes those terms maximal in every finite prefix containing them. -/
namespace FixedRank.SourceMode

theorem ratio_mono {f : ℕ → ℝ} (hf : ∀ i, 0 < f i) (hl : LC f) :
    Monotone (fun i => f i / f (i + 1)) := by
  apply monotone_nat_of_le_succ
  intro i
  apply (div_le_div_iff₀ (hf (i + 1)) (hf (i + 1 + 1))).mpr
  simpa only [pow_two] using hl i

theorem mode_sum {f : ℕ → ℝ} (hf : ∀ i, 0 < f i) (hl : LC f) {a n : ℕ}
    (ha : 0 < a) (hn : a ≤ n) (z : ℝ) (hz : 0 < z) (he : z * f a = f (a - 1)) :
    (∑ i ∈ Finset.range (n + 1), z ^ i * f i) ≤ ((n : ℝ) + 1) * (z ^ a * f a) := by
  have heq : f (a - 1) / f (a - 1 + 1) = z := by
    rw [show a - 1 + 1 = a by omega]
    exact (div_eq_iff (hf a).ne').mpr he.symm
  apply Tilt.mode_bound (fun i => z ^ i * f i) hn
  · intro i hi
    have h : f i / f (i + 1) ≤ z :=
      (ratio_mono hf hl (show i ≤ a - 1 by omega)).trans heq.le
    change z ^ i * f i ≤ z ^ (i + 1) * f (i + 1)
    rw [pow_succ, mul_assoc]
    exact mul_le_mul_of_nonneg_left ((div_le_iff₀ (hf _)).mp h) (pow_nonneg hz.le _)
  · intro i hi _
    have h : z ≤ f i / f (i + 1) :=
      heq.ge.trans (ratio_mono hf hl (show a - 1 ≤ i by omega))
    change z ^ (i + 1) * f (i + 1) ≤ z ^ i * f i
    rw [pow_succ, mul_assoc]
    exact mul_le_mul_of_nonneg_left ((le_div_iff₀ (hf _)).mp h) (pow_nonneg hz.le _)

end FixedRank.SourceMode
