import LowerCost.Fold
import LowerCost.ExtraPower

/-! The probe removes units only in row two. All the further rows
therefore have the same cost bound for every forbidden size k. -/
namespace FixedRank.LowerCost
variable {d : ℕ}

theorem cap {D E t a k : ℕ} (hd : 0 < D) (he : 0 < E) {l : Shape (d+2)}
    (hk : k ≤ l 1) (ht : l 1 ≤ k+t) :
    (CapSlice.cost a k l : ℝ) ≤
      ((a:ℝ)+1)*Real.exp ((t:ℝ)/D+(l 2:ℝ)/E+4*D+((D:ℝ)+1)*(4*E)) *
        ((a:ℝ)+mass (extra l))^(mass (extra l)) := by
  let p := CapSlice.residual k (CapSlice.top (a+1) k l)
  change (weightCount a k p : ℝ) ≤ _
  by_cases hp : 0 < weightCount a k p
  · obtain ⟨u,_,_,hu⟩ := (weight_positive_iff a k p).mp hp
    have h₁ : u.sum 1 = l 1 - k := by
      apply Nat.cast_injective (R:=ℤ)
      rw [hu,Nat.cast_sub hk]
      simp [p,CapSlice.residual,CapSlice.top]
    have hrest (i : Fin (d+1)) : u.sum i.succ.succ = l i.succ.succ := by
      apply Nat.cast_injective (R:=ℤ)
      rw [hu]
      have hne : i.succ.succ ≠ (1 : Fin (d+3)) := by
        rw [← one_index d]
        exact fun h => Fin.succ_ne_zero i (Fin.succ_injective _ h)
      simp only [p,CapSlice.residual,CapSlice.top,Fin.succ_ne_zero,hne,ite_false,sub_zero]
    have h₂ : u.sum 2 = l 2 := by rw [← two_index d]; exact hrest 0
    have hx : extra u.sum = extra l := funext fun i => hrest i.succ
    rw [show p = fun i => (u.sum i : ℤ) from funext fun i => (hu i).symm,← hx]
    exact weight_bound hd he a k u.sum (by omega) h₂.le
  · rw [Nat.eq_zero_of_not_pos hp,Nat.cast_zero]
    positivity

end FixedRank.LowerCost
