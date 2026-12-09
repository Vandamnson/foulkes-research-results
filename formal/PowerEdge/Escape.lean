import PowerEdge.Dense

/-! A failing sequence in the rank-three bulk branch must have its
third part small compared with every fixed power above linear growth. -/
namespace FixedRank.PowerEdge
open Sample Finset

theorem cap {a b : ℕ} {l : Shape 2} (hl : IsShape a b l) (ha : 1 ≤ a)
    (hb : 1 ≤ b) (hbad : ¬ Compare a b l) : (l 1:ℝ)/(a:ℝ)^2 ≤ a := by
  have hsmall : b ≤ a^2 := by
    have h := lt_of_not_ge (fun h => hbad (Radial.Words.quadratic_compare hl ha hb h))
    rw [sq]
    exact h.le.trans (Nat.mul_le_mul_left _ (Nat.sub_le _ _))
  have he := hl.2
  rw [Fin.sum_univ_three] at he
  have h : l 1 ≤ a*a^2 := le_trans (by omega : l 1 ≤ a*b) (Nat.mul_le_mul_left a hsmall)
  exact (div_le_iff₀ (by positivity : 0 < (a:ℝ)^2)).mpr (by exact_mod_cast h)

theorem high (p : ℕ) {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 →
      (a:ℝ) ≤ C*((l 2:ℝ)/a)^p → Compare a b l := by
  obtain ⟨N,hN⟩ := dense p hc hC
  refine ⟨N+1,?_⟩
  intro a b ha hab l hl hr hs hp
  by_contra h
  exact h (hN a b (by omega) hab l hl hr hs ((cap hl (by omega) (by omega) h).trans hp))

theorem bulk_escape {k l : ℕ} (hk : 0 < k) (hl : 0 < l) (x : ℕ → Sample 0)
    (hx : ∀ n, (x n).Bad ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      (x n).a^2 ≤ l * (x n).r) :
    ∀ (p : ℕ) (B : ℝ), ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      B*((x n).s/((x n).a:ℝ))^p < (x n).r/((x n).a:ℝ)^2 ∧
      (x n).r/((x n).a:ℝ)^2 ≤ (x n).a := by
  intro p B
  have hk0 : 0 < (k:ℝ) := Nat.cast_pos.mpr hk
  have hl0 : 0 < (l:ℝ) := Nat.cast_pos.mpr hl
  let c := min (1/(k:ℝ)) (1/(l:ℝ))
  have hc : 0 < c := lt_min (by positivity) (by positivity)
  obtain ⟨N,hN⟩ := dense p hc (zero_lt_one.trans_le (le_max_left 1 B))
  refine ⟨N,?_⟩
  intro n hn
  obtain ⟨⟨had,hbad⟩,ha,hs,hr⟩ := hx n
  have hab := had.2.1.le
  have hfail : ¬ Compare (x n).a (x n).b (x n).l :=
    fun h => hbad ((compare_iff_increment hab (x n).l).mp h)
  have ha1 : 1 ≤ (x n).a := le_trans (by decide : 1 ≤ 3) had.1
  refine ⟨?_,cap had.2.2.1 ha1 (ha1.trans hab) hfail⟩
  by_contra! h
  apply hfail
  refine hN (x n).a (x n).b (hn.trans ha) hab
    (x n).l had.2.2.1 ?_ ?_
    (h.trans (mul_le_mul_of_nonneg_right (le_max_right 1 B) (by positivity)))
  · refine (mul_le_mul_of_nonneg_right (min_le_right _ _) (sq_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hl0]
    exact_mod_cast hr
  · refine (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hk0]
    exact_mod_cast hs

end FixedRank.PowerEdge
