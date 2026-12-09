import Series.Convolution
import Series.Branch
import FixedRank.GridWeight

/-! The structural hypotheses of the series lemmas for the actual
multiset character. These include nonnegative Schur coefficients. -/
namespace FixedRank.Series
open Finset Radial.Words
noncomputable section
variable {a b d : ℕ}

def weights (a b : ℕ) (p : Exponent d) : ℤ := weightCount a b p

theorem weights_symmetric (a b d : ℕ) : Symmetric (d := d) (weights a b) :=
  fun p τ => congrArg Nat.cast (weightCount_perm a b p τ)

theorem weights_homogeneous (a b d : ℕ) : Homogeneous (d := d) (a*b) (weights a b) := by
  intro p hp
  have hn : weightCount a b p ≠ 0 := fun h => hp (by simp [weights,h])
  obtain ⟨s,hcard,hsum,he⟩ := (weight_positive_iff a b p).mp (Nat.pos_of_ne_zero hn)
  refine ⟨fun i => (he i) ▸ Int.natCast_nonneg _,?_⟩
  have ht := total_mass hsum
  rw [hcard] at ht
  rw [← show (fun i => (s.sum i : ℤ)) = p from funext he,← Nat.cast_sum]
  exact congrArg Nat.cast ht

theorem schur_nonneg {S : Finset (Shape d)} {c : Shape d → ℤ}
    (hex : SchurExpansion a b S c) (l : Shape d) : 0 ≤ c l := by
  by_cases h : l ∈ S
  · have hl := hex.1 l h
    rw [← schur_extraction hex hl,grid_highest_coeff _ _ _ hl]
    exact Int.natCast_nonneg _
  · exact (hex.2.1 l h).ge

theorem cleared_nonneg (a b : ℕ) (l : Shape d) (hl : Antitone l) :
    0 ≤ cleared a b (shifted l) := by
  by_cases h : IsShape a b l
  · rw [cleared_dominant, ← coeff_eq_alternant h,grid_highest_coeff _ _ _ h]
    exact Int.natCast_nonneg _
  · suffices cleared a b (shifted l) = 0 from this.ge
    by_contra hn
    obtain ⟨m,hm,he⟩ := dominant_support (shifted_strict hl) hn
    exact h (((shifted_orbit hm.1 hl 1).mp he).1 ▸ hm)

theorem timesH_plethysm_nonneg (j a b : ℕ) (l : Shape d) (hl : Antitone l) :
    0 ≤ timesH j (cleared a b) (shifted l) :=
  timesH_nonneg j l hl (weights a b) (weights_symmetric a b d)
    (weights_homogeneous a b d) (cleared_nonneg a b)

end
end FixedRank.Series
