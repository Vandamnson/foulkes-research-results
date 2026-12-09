import Hooks.Match
import Hooks.CleanConfig
import Hooks.HookZeros

/-! The marked Ferrers involution exchanges the two orientations
at every supported binary weight. The other columns vanish. -/
namespace FixedRank.Hooks
noncomputable section
variable {a b k : ℕ} {x y : ℤ}

theorem survivors_empty (h : ¬ (k ≤ a ∧ k ≤ b)) : Nat.card (Survivors a b x y k) = 0 := by
  let _ : IsEmpty (Survivors a b x y k) := ⟨fun s =>
    let he := clean_bounds s.val s.property
    h ⟨he.1,he.2.1⟩⟩
  exact Nat.card_eq_zero.mpr (Or.inl inferInstance)

theorem survivors_swap (a b : ℕ) (x y : ℤ) (k : ℕ) :
    Nat.card (Survivors a b x y k) = Nat.card (Survivors b a x y k) := by
  by_cases h : k ≤ a ∧ k ≤ b
  · rw [Nat.card_congr (cleanEquiv a b x y k h.1), Nat.card_congr (cleanEquiv b a x y k h.2)]
    apply Nat.card_congr
    refine Equiv.subtypeEquiv (trinaryEquiv h.2 h.1) fun q => ?_
    rw [trinaryEquiv_weight,mul_comm (a : ℤ)]
  · rw [survivors_empty h,survivors_empty (fun he => h he.symm)]

theorem column_swap (a b k : ℕ) (x y : ℤ) : column a b k x y = column b a k x y := by
  rw [column_survivors,column_survivors,survivors_swap a b]

end
end FixedRank.Hooks

namespace FixedRank

theorem third_le_one {a b d : ℕ} {l : Shape (d+2)}
    (hl : IsShape a b l) (hu : l 2 ≤ 1) : coeff a b l = coeff b a l :=
  Hooks.le_one_of_column (Hooks.column_swap a b) hl hu

theorem schur_third_le_one {a b d : ℕ} {l : Shape (d+2)}
    {S T : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a T e)
    (hl : IsShape a b l) (hu : l 2 ≤ 1) : c l = e l := by
  have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact third_le_one hl hu

end FixedRank
