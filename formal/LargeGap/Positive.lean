import LargeGap.Support
import Separator.Occurrence
import FixedRank.Schur

/-! For large degrees, a fixed lower bound on the second row guarantees
occurrence. Smaller second rows fall under the narrow comparison. -/
namespace FixedRank.Universal
open Finset

theorem positive_second (d : ℕ) :
    ∃ L N : ℕ, ∀ a b : ℕ, N ≤ a → N ≤ b → ∀ l : Shape (d+1),
      IsShape b a l → L ≤ l 1 → 0 < coeff b a l := by
  obtain ⟨K,B,h⟩ := Radial.Words.outer_support (d+1)
  exact support d K B h

theorem schur_occurs (d : ℕ) :
    ∃ L N : ℕ, ∀ a b : ℕ, N ≤ a → N ≤ b →
      ∀ (S : Finset (Shape (d+1))) (c : Shape (d+1) → ℤ),
        SchurExpansion b a S c → ∀ l : Shape (d+1), IsShape b a l → L ≤ l 1 → 0 < c l := by
  obtain ⟨L,N,h⟩ := positive_second d
  refine ⟨L,N,?_⟩
  intro a b ha hb S c hc l hl hr
  rw [← schur_extraction hc hl]
  exact h a b ha hb l hl hr

theorem support_comparison (d : ℕ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
      ∀ l : Shape (d+1), IsShape a b l → 0 < coeff a b l → 0 < coeff b a l := by
  obtain ⟨L,N,h⟩ := positive_second d
  refine ⟨L+N+d+2,?_⟩
  intro a b ha hab l hl hp
  by_cases hr : L ≤ l 1
  · exact h a b (by omega) (by omega) l ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩ hr
  have ht : Antitone (tail l) := fun _ _ hij => hl.1 (Fin.succ_le_succ_iff.mpr hij)
  have he : tail l 0 = l 1 := rfl
  exact hp.trans_le (narrow_rank ht (by omega) (by omega) hab)

end FixedRank.Universal
