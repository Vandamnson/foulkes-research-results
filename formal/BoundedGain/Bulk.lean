import BoundedGain.Short
import BinaryGain.Dense

/-! Close the full bulk alternative in dimension three. The constant
in the last-row lower bound can now be arbitrarily small, independently
of the ratio of the two degrees. -/
namespace FixedRank.BoundedGain
open Finset Sample

theorem bounded {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → Compare a b l := by
  obtain ⟨J,hJ,δ,hδ,M,hM⟩ := short hc hC
  apply BinaryGain.reduce (fun a s => (s:ℝ) ≤ C*a) (M:=M) hc hδ zero_lt_one le_rfl hJ
  intro a m ha hm hm' μ hμ hgap hl _ hs
  exact hM a m ha hm hm' μ hμ hgap hl hs

theorem dense {c : ℝ} (hc : 0 < c) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → Compare a b l := by
  obtain ⟨D,hD,h⟩ := BinaryGain.moving
  obtain ⟨N,hN⟩ := h c hc
  obtain ⟨M,hM⟩ := bounded hc hD
  refine ⟨N+M,?_⟩
  intro a b ha hab l hl hr hs
  rcases le_total (D*a) (l 2:ℝ) with hh|hh
  · exact hN a b (by omega) hab l hl hr hh
  · exact hM a b (by omega) hab l hl hr hs hh

theorem schur_dense {c : ℝ} (hc : 0 < c) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense hc
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl hr hs
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab l hl hr hs

theorem bulk (k l : ℕ) (hk : 0 < k) (hl : 0 < l) (x : ℕ → Sample 0)
    (hx : ∀ n, (x n).Wide ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      (x n).a^2 ≤ l * (x n).r) : ∃ n, (x n).Gain := by
  have hk0 : 0 < (k:ℝ) := Nat.cast_pos.mpr hk
  have hl0 : 0 < (l:ℝ) := Nat.cast_pos.mpr hl
  let c := min (1/(k:ℝ)) (1/(l:ℝ))
  have hc : 0 < c := lt_min (by positivity) (by positivity)
  obtain ⟨N,hN⟩ := dense hc
  obtain ⟨⟨had,_⟩,ha,hs,hr⟩ := hx N
  have hab := had.2.1.le
  refine ⟨N,(compare_iff_increment hab (x N).l).mp
    (hN (x N).a (x N).b ha hab (x N).l had.2.2.1 ?_ ?_)⟩
  · refine (mul_le_mul_of_nonneg_right (min_le_right _ _) (sq_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hl0]
    exact_mod_cast hr
  · refine (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg _)).trans ?_
    rw [one_div,inv_mul_le_iff₀ hk0]
    exact_mod_cast hs

end FixedRank.BoundedGain
