import DoubleEuler.Rectangle
import CapSlice.Sum
import FixedRank.Weights

/-! Bound the cap uniformly over all forbidden slot sizes. -/
namespace FixedRank.DoubleEuler
open Finset

theorem weight {D E t s : ℕ} (hd : 0 < D) (he : 0 < E)
    (a b : ℕ) (l : Shape 2) (ht : l 1 ≤ t) (hs : l 2 ≤ s) :
    (weightCount a b (d:=2) (fun i => l i) : ℝ) ≤
      ((a:ℝ)+1)*Real.exp ((t:ℝ)/D+(s:ℝ)/E+4*D+((D:ℝ)+1)*(4*E)) := by
  let q := Real.exp (-1/(D:ℝ))
  let v := Real.exp (-1/(E:ℝ))
  have hq : 0 < q := Real.exp_pos _
  have hv : 0 < v := Real.exp_pos _
  have h := (generating a b l hq hv).trans
    (rectangular (Nat.cast_pos.mpr hd) (Nat.cast_pos.mpr he) rfl rfl a b)
  apply le_of_mul_le_mul_right _ (mul_pos (pow_pos hq (l 1)) (pow_pos hv (l 2)))
  refine h.trans ?_
  unfold q v
  rw [mul_assoc,← Real.exp_nat_mul,← Real.exp_nat_mul,← Real.exp_add,← Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [Real.exp_le_exp]
  have ht' := div_le_div_of_nonneg_right (Nat.cast_le (α:=ℝ) |>.mpr ht) (Nat.cast_nonneg (α:=ℝ) D)
  have hs' := div_le_div_of_nonneg_right (Nat.cast_le (α:=ℝ) |>.mpr hs) (Nat.cast_nonneg (α:=ℝ) E)
  simp only [neg_div,mul_neg,← mul_div_assoc,mul_one]
  linarith only [ht',hs']

theorem cap {D E t a k : ℕ} (hd : 0 < D) (he : 0 < E) {l : Shape 2}
    (hk : k ≤ l 1) (ht : l 1 ≤ k+t) :
    (CapSlice.cost a k l : ℝ) ≤
      ((a:ℝ)+1)*Real.exp ((t:ℝ)/D+(l 2:ℝ)/E+4*D+((D:ℝ)+1)*(4*E)) := by
  let p := CapSlice.residual k (CapSlice.top (a+1) k l)
  change (weightCount a k p : ℝ) ≤ _
  by_cases hp : 0 < weightCount a k p
  · obtain ⟨u,_,_,hu⟩ := (weight_positive_iff a k p).mp hp
    have h₁ : u.sum 1 = l 1 - k := by
      apply Nat.cast_injective (R:=ℤ)
      rw [hu,Nat.cast_sub hk]
      simp [p,CapSlice.residual,CapSlice.top]
    have h₂ : u.sum 2 = l 2 := by
      apply Nat.cast_injective (R:=ℤ)
      rw [hu]
      simp [p,CapSlice.residual,CapSlice.top,show (2 : Fin 3) ≠ 1 by decide,
        show (2 : Fin 3) ≠ 0 by decide]
    rw [show p = fun i => (u.sum i : ℤ) from funext fun i => (hu i).symm]
    exact weight hd he a k u.sum (by omega) h₂.le
  · rw [Nat.eq_zero_of_not_pos hp,Nat.cast_zero]
    positivity

end FixedRank.DoubleEuler
