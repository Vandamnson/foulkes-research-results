import Window.Logarithmic
import FixedRank

/-! Strict comparison in the logarithmic window, stated directly on
the Schur expansions of both ordinary plethysm characters. -/
namespace FixedRank

theorem schur_logarithmic_window (d A : ℕ) (hd : 1 ≤ d) :
    ∃ B : ℝ, 0 ≤ B ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ (S T : Finset (Shape (d+1))) (c e : Shape (d+1) → ℤ),
        SchurExpansion a b S c → SchurExpansion b a T e →
        ∀ l : Shape (d+1), IsShape a b l →
        (∑ i, ((l i:ℝ) - (a:ℝ)*b/((d+2:ℕ):ℝ))^2) ≤
          ((b:ℝ)*Moments.variance (d+2) a) * (Real.log a - B) →
        c l < e l := by
  obtain ⟨B,hB,N,hN⟩ := Window.logarithmic_window d A hd
  refine ⟨B,hB,N,?_⟩
  intro a b ha hab hb S T c e hc he l hl hw
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl, ← schur_extraction he hl']
  rw [mul_comm (a:ℝ) (b:ℝ)] at hw
  exact hN a b ha hab hb l hl hw

end FixedRank
