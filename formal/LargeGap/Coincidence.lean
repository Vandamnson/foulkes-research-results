import LargeGap.Positive
import FixedRank.FirstBoundary

/-! The two supports eventually coincide. A disagreement of multiplicities
must involve constituents present on both sides. -/
namespace FixedRank.Universal
open Finset

theorem equal_or_positive (d : ℕ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape (d+1), IsShape a b l →
      coeff a b l = coeff b a l ∨ (0 < coeff a b l ∧ 0 < coeff b a l) := by
  obtain ⟨L,N,h⟩ := positive_second d
  refine ⟨(d+1)*L+N+1,?_⟩
  intro a b ha hab l hl
  by_cases hr : L ≤ l 1
  · exact Or.inr ⟨h b a (by omega) (by omega) l hl hr,
      h a b (by omega) (by omega) l ⟨hl.1, hl.2.trans (Nat.mul_comm _ _)⟩ hr⟩
  left
  refine first_boundary_coeff (by omega) hab ?_
  calc
    mass (tail l) ≤ ∑ _i : Fin (d+1), L := by
      exact sum_le_sum fun i _ => (hl.1 (Fin.succ_le_succ_iff.mpr
        (show (0 : Fin (d+1)) ≤ i from Fin.zero_le _))).trans (le_of_not_ge hr)
    _ = (d+1)*L := by simp
    _ ≤ a+1 := by omega

theorem same_support (d : ℕ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape (d+1), IsShape a b l →
      (0 < coeff a b l ↔ 0 < coeff b a l) := by
  obtain ⟨N,h⟩ := equal_or_positive d
  refine ⟨N,?_⟩
  intro a b ha hab l hl
  rcases h a b ha hab l hl with he | ⟨hp,hq⟩
  · rw [he]
  · exact iff_of_true hp hq

end FixedRank.Universal
