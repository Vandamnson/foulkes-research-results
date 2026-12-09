import FixedRank.Horizontal

/-! Restore the slack in a transverse minor as a single horizontal strip. -/
namespace FixedRank.Errors
open Finset
noncomputable section
variable {d : ℕ}

def unfilled (t v : Shape d) : Exponent d := fun i => shifted t i - (v i : ℤ)

theorem slack_eq (t m v : Shape d) :
    (∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, (v i : ℤ) ≤ shifted t i - shifted m (σ i) then (Equiv.Perm.sign σ : ℤ) else 0) =
    timesH (mass t - mass m - mass v) (numerator m) (unfilled t v) := by
  unfold timesH numerator
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun σ _ => ?_
  let p : Exponent d := fun i => shifted t i - (v i : ℤ) - shifted m (σ i)
  have hp : ∀ w : Shape d, (fun i => unfilled t v i - (w i : ℤ)) = shifted m ∘ σ ↔
      ∀ i, p i = (w i : ℤ) := by
    intro w
    rw [funext_iff]
    apply forall_congr'
    intro i
    simp only [p,unfilled,Function.comp_apply]
    omega
  by_cases h : ∀ i, (v i : ℤ) ≤ shifted t i - shifted m (σ i)
  · let w : Shape d := fun i => (p i).toNat
    have hw : ∀ i, p i = (w i : ℤ) := by
      intro i
      have := h i
      dsimp only [w,p]
      omega
    have hm : mass w = mass t - mass m - mass v := by
      have he := sum_congr (s₁:=univ) rfl (fun i _ => hw i)
      unfold p at he
      rw [sum_sub_distrib,sum_sub_distrib,Equiv.sum_comp σ (shifted m),
        shift_sum,shift_sum,← Nat.cast_sum (f:=v),← Nat.cast_sum (f:=w)] at he
      unfold mass at *
      omega
    rw [ite_eq_left h,sum_eq_single_of_mem w ((mem_monomials _).mpr hm),ite_eq_left ((hp w).mpr hw)]
    intro w' _ hn
    apply ite_eq_right
    intro he
    apply hn
    funext i
    exact_mod_cast (((hp w').mp he i).symm.trans (hw i))
  · rw [ite_eq_right h]
    symm
    refine sum_eq_zero fun w _ => ite_eq_right fun he => h ?_
    intro i
    have hi := (hp w).mp he i
    dsimp only [p] at hi
    omega

end
end FixedRank.Errors
