import EdgeWall.Swap
import CompactEdge.Calibrated

/-! The grouped calibration applies to the original integer shape,
including a first-row tie and a gap of just one box. -/
namespace FixedRank.EdgeWall
open Finset CompactEdge Shells Extraction
noncomputable section

theorem grouped_data {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ ε ρ κ : ℝ, 0 < ε ∧ 0 < ρ ∧ ρ < 1 ∧ 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ,
    N ≤ a → a < b → (b:ℝ) ≤ (1+κ)*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a →
    ∃ (z : ℝ) (x : Fin 3 → ℝ), 0 < z ∧ z ≤ ρ ∧ x 0 = 1 ∧ x 1 = 1 ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ x 2 ≤ ρ ∧ ε ≤ x 1^(a+1) ∧ ε ≤ z*x 2 ∧
      tri a (weight z (x 1) (x 2)) = b ∧
      tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 ∧
      tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 ∧
      (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) ∧
      (∀ ψ, ‖multiplier a b z x ψ‖ ≤ Real.exp (-κ * ((b-a:ℕ):ℝ))) ∧
      (Compare a b l ↔
        (average 3 (fun ψ => corrected a b l z x swaps ψ * multiplier a b z x ψ)).re ≤
          (average 3 (corrected a b l z x swaps)).re) := by
  obtain ⟨ε,ρ,κ,hε,hρ,hr,hκ,N,hN⟩ := comparison_data hc hC
  refine ⟨ε,ρ,κ,hε,hρ,hr,hκ,N+1,?_⟩
  intro a b ha hab hb l hl h1 h2 h3
  let m := ((l 0:ℝ)+l 1)/2
  let d : Fin 3 → ℝ := ![m,m,(l 2:ℝ)]
  have h01 : (l 1:ℝ) ≤ l 0 := by exact_mod_cast hl.1 (by decide : (0:Fin 3) ≤ 1)
  have h12 : (l 2:ℝ) ≤ l 1 := by exact_mod_cast hl.1 (by decide : (1:Fin 3) ≤ 2)
  have hm : (l 1:ℝ) ≤ m := by unfold m; linarith
  have hdm : (l 2:ℝ) ≤ m := h12.trans hm
  have hpos : 0 < (l 2:ℝ) := lt_of_lt_of_le (mul_pos hc
    (Nat.cast_pos.mpr (by omega : 0 < a))) h2
  have ho : Antitone d := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> first | exact le_rfl | exact hdm | exact False.elim (by revert hij; decide)
  have hp : ∀ i, 0 < d i := by
    intro i
    fin_cases i <;> first | exact hpos | exact hpos.trans_le hdm
  have hs : (∑ i, d i) = (b:ℝ)*a := by
    rw [Fin.sum_univ_three]
    change m + m + (l 2:ℝ) = _
    have he := hl.2
    rw [Fin.sum_univ_three] at he
    have he' : (l 0:ℝ)+l 1+l 2 = (a:ℝ)*b := by exact_mod_cast he
    unfold m
    linarith
  obtain ⟨z,x,hz,hzr,hx0,_,hx,htie,ht,hq,hzt,hcount,hi,hj,hsc,hmu,hcomp⟩ :=
    hN a b (by omega) hab hb d ho hp hs (h1.trans hm) h2 h3
  exact ⟨z,x,hz,hzr,hx0,(htie 1 0 rfl).trans hx0,hx,ht,hq,hzt,hcount,hi,hj,hsc,hmu,
    hcomp l hl swaps swaps_nonempty (swaps_fix (l:=d) rfl)⟩

end
end FixedRank.EdgeWall
