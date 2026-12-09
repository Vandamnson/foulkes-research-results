import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith

/-! Choosing an angle multiple.

Given an angle `t` with `|t| ≤ π` and a length `L ≥ 0`, there is a multiple
`h ≤ L` such that `h * t` has absolute value at least `min 1 (L * |t|)` and at
most `π`. If `L * |t| ≤ 1` one takes `h = L`; otherwise one takes the least `h`
with `1 ≤ h * |t|`, whose predecessor witnesses `|t| < 1` and `h * |t| < 2`
whenever `h > 1`. -/

namespace FixedRank.Decay

theorem exists_multiple {L : ℕ} (t : ℝ) (ht : |t| ≤ Real.pi) :
    ∃ h : ℕ, h ≤ L ∧ min 1 ((L:ℝ)*|t|) ≤ |(h:ℝ)*t| ∧ |(h:ℝ)*t| ≤ Real.pi := by
  have habs : ∀ n : ℕ, |(n:ℝ)*t| = (n:ℝ)*|t| := fun n => by
    rw [abs_mul, Nat.abs_cast]
  by_cases hsmall : (L:ℝ)*|t| ≤ 1
  · refine ⟨L, le_rfl, ?_, ?_⟩
    · rw [habs]
      exact min_le_right _ _
    · rw [habs]
      linarith [Real.pi_gt_three]
  · have hbig : 1 < (L:ℝ)*|t| := not_le.mp hsmall
    classical
    have hex : ∃ n : ℕ, 1 ≤ (n:ℝ)*|t| := ⟨L, hbig.le⟩
    have key : ∀ n : ℕ, 1 ≤ (n:ℝ)*|t| → (∀ m < n, ¬ 1 ≤ (m:ℝ)*|t|) →
        (n:ℝ)*|t| ≤ Real.pi := by
      intro n hn hmin
      have hn0 : n ≠ 0 := by
        rintro rfl
        rw [Nat.cast_zero, zero_mul] at hn
        linarith
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      have hk : (k:ℝ)*|t| < 1 := not_le.mp (hmin k (Nat.lt_add_one k))
      rw [Nat.cast_add, Nat.cast_one]
      rcases Nat.eq_zero_or_pos k with hk0 | hk0
      · subst hk0
        rw [Nat.cast_zero, zero_add, one_mul]
        exact ht
      · have hk1 : (1:ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k from hk0)
        have hle : 1 * |t| ≤ (k:ℝ) * |t| := mul_le_mul_of_nonneg_right hk1 (abs_nonneg t)
        rw [one_mul] at hle
        have htlt : |t| < 1 := lt_of_le_of_lt hle hk
        rw [add_mul, one_mul]
        linarith [Real.pi_gt_three]
    refine ⟨Nat.find hex, Nat.find_min' hex hbig.le, ?_, ?_⟩
    · rw [habs]
      exact le_trans (min_le_left _ _) (Nat.find_spec hex)
    · rw [habs]
      exact key (Nat.find hex) (Nat.find_spec hex) (fun m hm => Nat.find_min hex hm)

end FixedRank.Decay

