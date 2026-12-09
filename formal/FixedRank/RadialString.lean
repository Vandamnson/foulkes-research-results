import FixedRank.RadialBase
import Mathlib.Algebra.BigOperators.Intervals

/-! Telescoping between Weyl terms related by a single transposition.
The end points differ by a root string of length b-a. Cyclicity
identifies traces at neighboring points, leaving only the commutator
at each interior point. -/

namespace FixedRank.Radial
open Finset
variable {d : ℕ}

private theorem step_move (p : Exponent d) (i j : Ix d) (k : ℕ) :
    move (move p i j k) i j 1 = move p i j (k+1) := by
  funext r
  unfold move
  split_ifs <;> omega

theorem move_to_swap (x : Exponent d) (a b : Ix d) (hab : a < b) (σ : Perm d) :
    move (point x σ) (σ.symm a) (σ.symm b) (b.val - a.val) =
      point x (Equiv.swap a b * σ) := by
  have hab' : a.val < b.val := hab
  have hne : σ.symm a ≠ σ.symm b := σ.symm.injective.ne hab.ne
  funext r
  by_cases ha : r = σ.symm a
  · subst r
    simp only [move,point,Equiv.Perm.mul_apply,Equiv.apply_symm_apply,
      Equiv.swap_apply_left,ite_true,ite_eq_right hne]
    omega
  by_cases hb : r = σ.symm b
  · subst r
    simp only [move,point,Equiv.Perm.mul_apply,Equiv.apply_symm_apply,
      Equiv.swap_apply_right,ite_true,ite_eq_right (Ne.symm hne)]
    omega
  have h₁ : σ r ≠ a := fun h => ha (σ.injective (by rw [h,σ.apply_symm_apply]))
  have h₂ : σ r ≠ b := fun h => hb (σ.injective (by rw [h,σ.apply_symm_apply]))
  simp only [move,point,Equiv.Perm.mul_apply,ite_eq_right ha,ite_eq_right hb,add_zero,sub_zero,
    Equiv.swap_apply_of_ne_of_ne h₁ h₂]

theorem string_diff (t : Traces d) (x : Exponent d) (a b : Ix d) (hab : a < b)
    (σ : Perm d) :
    term t x a b σ - term t x a b (Equiv.swap a b * σ) =
      ∑ k ∈ Finset.Ico 1 (b.val - a.val),
        (let p := move (point x σ) (σ.symm a) (σ.symm b) k
         ((p (σ.symm a) : ℂ) - p (σ.symm b)) * t.T p) := by
  let i := σ.symm a
  let j := σ.symm b
  let F := fun k : ℕ => t.R (move (point x σ) i j k) i j
  have hfirst : term t x a b σ = F 1 := t.cyclic (point x σ) i j
  have hi : (Equiv.swap a b * σ).symm b = i := by
    apply (Equiv.swap a b * σ).injective
    simp [i]
  have hj : (Equiv.swap a b * σ).symm a = j := by
    apply (Equiv.swap a b * σ).injective
    simp [j]
  have hlast : term t x a b (Equiv.swap a b * σ) = F (b.val - a.val) := by
    unfold term
    rw [hi,hj,← move_to_swap x a b hab σ]
  have hstep (k : ℕ) : F (k+1) = t.R (move (point x σ) i j k) j i := by
    rw [t.cyclic _ i j,step_move]
  have hl : 1 ≤ b.val - a.val := by have : a.val < b.val := hab; omega
  rw [hfirst,hlast]
  calc
    _ = -(F (b.val-a.val) - F 1) := (neg_sub _ _).symm
    _ = ∑ k ∈ Ico 1 (b.val-a.val), -(F (k+1) - F k) := by
      rw [sum_neg_distrib, sum_Ico_sub _ hl]
    _ = _ := by
      refine sum_congr rfl fun k _ => ?_
      rw [neg_sub,hstep]
      exact t.comm (move (point x σ) i j k) i j

end FixedRank.Radial
