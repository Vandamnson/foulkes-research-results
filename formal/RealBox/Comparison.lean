import FixedRank.Schur
import RealBox.Lower
import EdgeError.Comparison

/-! A three-row comparison with no analytic hypotheses. -/
namespace FixedRank.RealBox
open EdgeWall

theorem grouped_compare {c C : ℝ} (hc : 0 < c) (hC : 0 < C) (D : ℝ) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ (1+κ)*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a →
      ((l 0:ℝ) - l 1 + 1)^2 ≤ D*(a:ℝ)^3 → Compare a b l := by
  obtain ⟨ε,ρ,κ,hε,hr,hr1,hk,N,hN⟩ := grouped_data hc hC
  obtain ⟨B,hB,M,hM⟩ := lower hε hr.le hr1 D
  obtain ⟨T,hT⟩ := EdgeError.sufficient hε hr.le hr1 hk hB
  refine ⟨min κ 1,lt_min hk zero_lt_one,N+M+T,?_⟩
  intro a b ha hab hb l hl h1 h2 h3 hD
  rcases hab.eq_or_lt with rfl|hab
  · exact le_rfl
  have hb' : (b:ℝ) ≤ (1+κ)*a := hb.trans (mul_le_mul_of_nonneg_right
    (add_le_add le_rfl (min_le_left _ _)) (Nat.cast_nonneg _))
  have hb2 : b ≤ 2*a := by
    have hle : (b:ℝ) ≤ 2*a := hb.trans (mul_le_mul_of_nonneg_right
      (by linarith only [min_le_right κ (1:ℝ)]) (Nat.cast_nonneg _))
    exact_mod_cast hle
  obtain ⟨z,x,hz,hzr,hx0,hx1,hx,ht,hq,hzt,hm,hi,hj,hsc,_,_⟩ :=
    hN a b (by omega) hab hb' l hl h1 h2 h3
  exact hT a b (by omega) hab hb2 l hl z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj hsc
    (hM a (by omega) z (x 2) (width l) hz hzr (hx 2).1 ht hzt (width_ge l hl.1) hD)


theorem schur_grouped {c C : ℝ} (hc : 0 < c) (hC : 0 < C) (D : ℝ) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ (1+κ)*a →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a →
      ((l 0:ℝ) - l 1 + 1)^2 ≤ D*(a:ℝ)^3 → m l ≤ n l := by
  obtain ⟨κ,hκ,N,hN⟩ := grouped_compare hc hC D
  refine ⟨κ,hκ,N,?_⟩
  intro a b ha hab hb S T m n hm hn l hl h1 h2 h3 hD
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab hb l hl h1 h2 h3 hD

end FixedRank.RealBox
