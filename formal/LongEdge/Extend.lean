import FixedRank.Narrow
import FixedRank.Schur

namespace FixedRank.LongEdge

theorem extend_target {a b m : ℕ} (hb : m ≤ b) (l : Shape 2) (hl : IsShape a b l)
    (hsize : 2*l 1 + l 2 ≤ m*a) :
    ∃ μ : Shape 2, IsShape m a μ ∧ tail μ = tail l ∧ μ 1 = l 1 ∧ μ 2 = l 2 ∧
      coeff m a μ ≤ coeff b a l := by
  let μ : Shape 2 := ![m*a-l 1-l 2, l 1, l 2]
  have ht : tail μ = tail l := by
    funext i
    fin_cases i <;> rfl
  have hm : IsShape m a μ := by
    constructor
    · have h01 : μ 1 ≤ μ 0 := by change l 1 ≤ m*a-l 1-l 2; omega
      have h12 : μ 2 ≤ μ 1 := hl.1 (show (1:Fin 3) ≤ 2 by decide)
      intro i j hij
      fin_cases i <;> fin_cases j <;>
        first | exact le_rfl | exact h01 | exact h12 | exact h12.trans h01 |
          exact False.elim (by revert hij; decide)
    · rw [Fin.sum_univ_three]
      change m*a-l 1-l 2+l 1+l 2 = m*a
      omega
  refine ⟨μ,hm,ht,rfl,rfl,?_⟩
  rw [← coeff_eq_of_tail b a ht]
  exact outer_mono hm hb

end FixedRank.LongEdge
