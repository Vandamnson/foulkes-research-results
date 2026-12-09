import TripleChart.Flip
import TripleChart.Stable
import TripleCode.Extract
import FreeLayer.View
import Mathlib.Tactic.FinCases

/-! The signed chart evaluation of a function supported on grids with
a pure first-letter row is constant in the chart parameter. -/
namespace FixedRank.TripleChart
open Finset TripleCode Radial Radial.Words
open scoped Classical
noncomputable section
variable {ι : Type} [Fintype ι] {a b : ℕ} {p : Exponent 2}

def gridTerm (u : Pos ι ≃ Fin a) (w : Grid a b 2) (x Y : ι → ℂ) (T : ℂ) : ℂ :=
  ∏ j : Fin a × Fin b, chart x Y T (u.symm j.1) (w j)

omit [Fintype ι] in
private theorem same_grid (u : Pos ι ≃ Fin a) (w : Grid a b 2)
    (r : Pos ι) (hr : ∀ j, w (u r,j) = 0)
    (x Y Y' : ι → ℂ) (t t' : ℂ)
    (hz : chart x Y t r 0 = chart x Y' t' r 0)
    (he : ∀ i, i ≠ r → chart x Y t i = chart x Y' t' i) :
    gridTerm u w x Y t = gridTerm u w x Y' t' := by
  unfold gridTerm
  apply prod_congr rfl
  rintro ⟨i,j⟩ _
  change chart x Y t (u.symm i) (w (i,j)) = chart x Y' t' (u.symm i) (w (i,j))
  by_cases hi : u.symm i = r
  · have hw : w (i,j) = 0 := by
      have h := hr j
      rw [← hi,u.apply_symm_apply] at h
      exact h
    rw [hi,hw,hz]
  · rw [he _ hi]

omit [Fintype ι] in
private theorem zero_grid (u : Pos ι ≃ Fin a) (hb : 0 < b) (w : Grid a b 2)
    (r : Pos ι) (hr : ∀ j, w (u r,j) = 0)
    (x Y : ι → ℂ) (t : ℂ) (hz : chart x Y t r 0 = 0) :
    gridTerm u w x Y t = 0 := by
  unfold gridTerm
  apply prod_eq_zero (mem_univ (u r,⟨0,hb⟩))
  simp only [Equiv.symm_apply_apply,hr,hz]

private theorem missing (u : Pos ι ≃ Fin a) (w : Grid a b 2)
    (z : ι) (hr : ∀ j, w (u (W z),j) = 0)
    (c : ℂ) (x y : ι → ℂ) (t : ℂ) :
    oddSum (fun Y T => c * gridTerm u w x Y T) y t = 0 := by
  apply cancel_missing z (fun Y => c * gridTerm u w x Y t) _ y
  intro Y Y' he
  exact congrArg (c * ·) (same_grid u w (W z) hr x Y Y' t t rfl (by
    rintro (i|i) hi
    · rfl
    · have h : i ≠ z := fun h => hi (congrArg W h)
      simp only [chart,Sum.elim_inr,he i h]))

omit [Fintype ι] in
private theorem at_anchor (u : Pos ι ≃ Fin a) (hb : 0 < b) (w : Grid a b 2)
    (i : Fin 3) (hr : ∀ j, w (u (.inl i),j) = 0) (x y : ι → ℂ) (t : ℂ) :
    gridTerm u w x y t = gridTerm u w x y 0 := by
  have hh : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  rcases hh with rfl|rfl|rfl
  · exact (zero_grid u hb w A hr x y t rfl).trans (zero_grid u hb w A hr x y 0 rfl).symm
  · exact (zero_grid u hb w B hr x y t rfl).trans (zero_grid u hb w B hr x y 0 rfl).symm
  · exact same_grid u w C hr x y y t 0 (chart_top x y t 0) (chart_other x y t 0)

theorem pure_term (u : Pos ι ≃ Fin a) (hb : 0 < b) (w : Grid a b 2)
    (r : Pos ι) (hr : ∀ j, w (u r,j) = 0)
    (c : ℂ) (x y : ι → ℂ) (t : ℂ) :
    oddSum (fun Y T => c * gridTerm u w x Y T) y t =
    oddSum (fun Y T => c * gridTerm u w x Y T) y 0 := by
  rcases r with i|z
  · unfold oddSum
    refine sum_congr rfl fun s _ => ?_
    dsimp only
    rw [at_anchor u hb w i hr x (fun j => sgn (s j) * y j) t]
  · exact (missing u w z hr c x y t).trans (missing u w z hr c x y 0).symm

end
end FixedRank.TripleChart
