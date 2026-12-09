import Semigroup.Highest

/-! A common strict lower bound survives addition of a nonempty
family of highest weights with the same inner degree. -/
namespace FixedRank.Pieces
open Finset

theorem combine {a q d : ℕ} (hq : 0 < q) (c : Fin q → ℕ) (v : Fin q → Shape d)
    {R : ℝ} (hr : 0 ≤ R)
    (h : ∀ k, IsShape (c k) a (v k) ∧ R < (coeff (c k) a (v k) : ℝ)) :
    R < (coeff (∑ k, c k) a (∑ k, v k) : ℝ) := by
  have aux (s : Finset (Fin q)) : s.Nonempty →
      IsShape (∑ k ∈ s, c k) a (∑ k ∈ s, v k) ∧
        R < (coeff (∑ k ∈ s, c k) a (∑ k ∈ s, v k) : ℝ) := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert k s hk ih =>
      intro _
      by_cases hs : s.Nonempty
      · obtain ⟨hl,hkR⟩ := h k
        obtain ⟨hm,hsR⟩ := ih hs
        have hp : 0 < coeff (∑ j ∈ s, c j) a (∑ j ∈ s, v j) := by
          exact_mod_cast hr.trans_lt hsR
        rw [sum_insert hk, sum_insert hk]
        refine ⟨⟨fun i j hij => Nat.add_le_add (hl.1 hij) (hm.1 hij), ?_⟩, ?_⟩
        · simp only [Pi.add_apply, sum_add_distrib, hl.2, hm.2, Nat.add_mul]
        · exact hkR.trans_le (Int.cast_le.mpr (Radial.Words.add_highest hl hm hp))
      · rw [not_nonempty_iff_eq_empty.mp hs]
        simpa using h k
  exact (aux univ ⟨⟨0,hq⟩,mem_univ _⟩).2

end FixedRank.Pieces
