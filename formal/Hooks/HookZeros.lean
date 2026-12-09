import Hooks.Formula
import FixedRank.DropLast
import FixedRank.TwoRows

/-! Shapes whose third part is at most one are
reduced, by deleting trailing zero parts, either to the two-row case or
to a hook-like shape whose parts after the second are all equal to one. -/
namespace FixedRank.Hooks

theorem le_one_aux {a b : ℕ} (h : ∀ j x y, column a b j x y = column b a j x y) :
    ∀ (k : ℕ) (l : Shape (k+1)), IsShape a b l →
      (∀ i : Fin (k+1+1), 2 ≤ i.val → l i ≤ 1) → coeff a b l = coeff b a l := by
  intro k
  induction k with
  | zero =>
    intro l _ _
    apply two_rows_coeff
    intro i hi
    have := i.isLt
    omega
  | succ k ih =>
    intro l hl hu
    have hs : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
    by_cases hz : l (Fin.last (k+1+1)) = 0
    · rw [drop_last_coeff hl hz, drop_last_coeff hs hz]
      apply ih
      · refine ⟨fun i j hij => hl.1 (Fin.castSucc_le_castSucc_iff.mpr hij), ?_⟩
        have he := hl.2
        rw [Fin.sum_univ_castSucc, hz, Nat.add_zero] at he
        exact he
      · intro i hi
        exact hu i.castSucc hi
    · have hlast : l (Fin.last (k+1+1)) = 1 := by
        have := hu (Fin.last (k+1+1)) (by rw [Fin.val_last]; omega)
        omega
      apply hook_swap h hl
      intro i
      have h1 : l i.succ.succ ≤ 1 := hu _ (by simp only [Fin.val_succ]; omega)
      have h2 : l (Fin.last (k+1+1)) ≤ l i.succ.succ := hl.1 (Fin.le_last _)
      omega

theorem le_one_of_column {a b : ℕ} (h : ∀ j x y, column a b j x y = column b a j x y)
    {d : ℕ} {l : Shape (d+2)} (hl : IsShape a b l) (hu : l 2 ≤ 1) :
    coeff a b l = coeff b a l := by
  have hb : ∀ i : Fin (d+3), 2 ≤ i.val → l i ≤ 1 := by
    intro i hi
    have hle : (2 : Fin (d+3)) ≤ i := by
      change (2 : Fin (d+3)).val ≤ i.val
      simpa [Nat.mod_eq_of_lt (show 2 < d+3 by omega)] using hi
    exact (hl.1 hle).trans hu
  exact le_one_aux h (d+1) l hl hb

end FixedRank.Hooks

