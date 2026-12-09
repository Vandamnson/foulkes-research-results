import ScaleWeyl.Dense
import FixedRank.WideReduction

/-! A rank-three sequence violating the bulk obligation must have
unbounded degree ratio, in fact the ratio must tend to infinity. -/
namespace FixedRank.ScaleWeyl
open Sample

theorem bulk_escape {k l : ℕ} (hk : 0 < k) (hl : 0 < l) (x : ℕ → Sample 0)
    (hx : ∀ n, (x n).Bad ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      (x n).a^2 ≤ l * (x n).r) :
    ∀ B : ℝ, ∃ N : ℕ, ∀ n : ℕ, N ≤ n → B*(x n).a < (x n).b := by
  intro B
  have hk0 : 0 < (k:ℝ) := Nat.cast_pos.mpr hk
  have hl0 : 0 < (l:ℝ) := Nat.cast_pos.mpr hl
  let c := min (1/(k:ℝ)) (1/(l:ℝ))
  have hc : 0 < c := lt_min (by positivity) (by positivity)
  obtain ⟨N,hN⟩ := dense (zero_lt_one.trans_le (le_max_left 1 B)) hc
  refine ⟨N,?_⟩
  intro n hn
  obtain ⟨⟨had,hbad⟩,ha,hs,hr⟩ := hx n
  have hab := had.2.1.le
  by_contra! hb
  apply hbad
  apply (compare_iff_increment hab (x n).l).mp
  refine hN (x n).a (x n).b (hn.trans ha) hab
    (hb.trans (mul_le_mul_of_nonneg_right (le_max_right 1 B) (Nat.cast_nonneg _)))
    (x n).l had.2.2.1 ?_ ?_
  · refine (mul_le_mul_of_nonneg_right (min_le_right _ _) (sq_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hl0]
    exact_mod_cast hr
  · refine (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hk0]
    exact_mod_cast hs

end FixedRank.ScaleWeyl
