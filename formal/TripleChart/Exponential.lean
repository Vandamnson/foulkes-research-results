import TripleChart.UniformForm
import TripleChart.OrbitTest
import TripleChart.Invisible
import TripleChart.OrbitEval
import FreeLayer.Blocks

/-! An exponential family in the range of pure-row restriction. -/
namespace FixedRank.TripleChart
open Finset TripleCode Radial Radial.Words FreeLayer
noncomputable section
variable {L a b : ℕ} {p : Exponent 2}

theorem dimension (h : 10 ≤ L) (u : Pos (Cells L) ≃ Fin a) (hb : 0 < b)
    (H : Code L → HighGrid a b p) (d : ℂ) (hd : d ≠ 0)
    (hH : ∀ e x y t, rowEval (H e).val.val.val (chart x y t ∘ u.symm) =
      d * orbit e x y t) : 2^(L^2) ≤ dim a b p := by
  let V := (view a b p).rangeRestrict
  have hi : LinearIndependent ℂ (fun e => V (H e)) := by
    apply Fintype.linearIndependent_iff.mpr
    intro c hc
    have hh : view a b p (∑ e, c e • H e) = 0 := by
      have he : V (∑ e, c e • H e) = 0 := by
        rw [map_sum]
        simpa only [map_smul] using hc
      exact congrArg Subtype.val he
    apply orbit_test h c
    intro x y t
    have he : (fun Y T => rowEval (∑ e, c e • H e : HighGrid a b p).val.val.val
        (chart x Y T ∘ u.symm)) = fun Y T => d * ∑ e, c e * orbit e x Y T := by
      funext Y T
      rw [row_linear,mul_sum]
      refine sum_congr rfl fun e _ => ?_
      rw [hH,mul_left_comm]
    have hv := invisible u hb _ hh x y t
    rw [he,odd_mul,odd_mul] at hv
    exact mul_left_cancel₀ hd hv
  rw [← code_card L]
  exact hi.fintype_card_le_finrank

private theorem lifted (h : 10 ≤ L) (u : Pos (Cells L) ≃ Fin a) (hb : 0 < b)
    (l : Shape 2) (hl : ∀ e : Code L, Lift u l (fun _ => b) (form e)) :
    2^(L^2) ≤ dim a b (fun i => l i) := by
  choose H hH using fun e => orbit_lift (hl e)
  let d := (Fintype.card (Fin a → Equiv.Perm (Fin b)) : ℂ)
  refine dimension h u hb H d (Nat.cast_ne_zero.mpr Fintype.card_pos.ne') ?_
  intro e x y t
  have he := hH e (chart x y t)
  unfold orbit
  exact he

theorem exponential (h : 10 ≤ L) :
    2^(L^2) ≤ block (3+2*L^2) (3*mass L) (4*mass L) (4*mass L) := by
  let a := 3+2*L^2
  let b := 3*mass L
  let k := 4*mass L
  let l : Shape 2 := ![a*b-k-k,k,k]
  have ha : Fintype.card (Pos (Cells L)) = a := by
    rw [Fintype.card_sum,Fintype.card_fin,cells_card]
  let u := Fintype.equivFinOfCardEq ha
  have hb : 0 < b := by unfold b mass; positivity
  have ht : k+k ≤ a*b := by
    unfold k a b
    rw [add_mul]
    omega
  have hw : wt a b k k = fun i => (l i : ℤ) := by
    funext i
    fin_cases i <;> simp [wt,l]
    rw [Nat.cast_sub (by omega),Nat.cast_sub (by omega),Nat.cast_mul a b]
  change 2^(L^2) ≤ dim a b (wt a b k k)
  rw [hw]
  exact lifted h u hb l (lift_form u h)

end
end FixedRank.TripleChart
