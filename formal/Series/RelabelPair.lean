import Quadratic.ShuffleHighest

/-! Relabel any two sites and symmetrize there. Evaluating at a word whose
chosen letters agree recovers twice the original coefficient. -/
namespace FixedRank.Radial.Words
noncomputable section
variable {α : Type} [DecidableEq α] {d : ℕ} {u v i j : α}

/-- First send `i` to `u`, then send the image of `j` to `v`. -/
def pairPerm (u v i j : α) : Equiv.Perm α :=
  Equiv.swap (Equiv.swap i u j) v * Equiv.swap i u

theorem pairPerm_left (huv : u ≠ v) (hij : i ≠ j) : pairPerm u v i j i = u := by
  have h : u ≠ Equiv.swap i u j := by
    intro he
    exact hij ((Equiv.swap i u).injective ((Equiv.swap_apply_left i u).trans he))
  rw [pairPerm, Equiv.Perm.mul_apply, Equiv.swap_apply_left,
    Equiv.swap_apply_of_ne_of_ne h huv]

theorem pairPerm_right (u v i j : α) : pairPerm u v i j j = v := by
  rw [pairPerm, Equiv.Perm.mul_apply, Equiv.swap_apply_left]

def pairSum (u v i j : α) (f : Space α d) (w : Word α d) : ℂ :=
  f (w ∘ pairPerm u v i j) + f ((w ∘ Equiv.swap u v) ∘ pairPerm u v i j)

theorem pairSum_swap (u v i j : α) (f : Space α d) (w : Word α d) :
    pairSum u v i j f (w ∘ Equiv.swap u v) = pairSum u v i j f w := by
  have hw : (w ∘ Equiv.swap u v) ∘ Equiv.swap u v = w := by
    funext k
    simp only [Function.comp_apply, Equiv.swap_apply_self]
  unfold pairSum
  rw [hw, add_comm]

theorem pair_detect (huv : u ≠ v) (f : Space α d) (h : ∀ i j w, pairSum u v i j f w = 0)
    (x : Word α d) (i j : α) (hij : i ≠ j) (he : x i = x j) : f x = 0 := by
  let w : Word α d := x ∘ (pairPerm u v i j).symm
  have hw : w ∘ pairPerm u v i j = x := by
    funext k
    exact congrArg x ((pairPerm u v i j).symm_apply_apply k)
  have huv' : w u = w v := by
    have h₁ := congrFun hw i
    have h₂ := congrFun hw j
    rw [Function.comp_apply, pairPerm_left huv hij] at h₁
    rw [Function.comp_apply, pairPerm_right] at h₂
    exact h₁.trans (he.trans h₂.symm)
  have hfix : w ∘ Equiv.swap u v = w := by
    funext k
    by_cases hku : k = u
    · rw [Function.comp_apply, hku, Equiv.swap_apply_left, huv']
    by_cases hkv : k = v
    · rw [Function.comp_apply, hkv, Equiv.swap_apply_right, huv']
    rw [Function.comp_apply, Equiv.swap_apply_of_ne_of_ne hku hkv]
  have hz := h i j w
  rw [pairSum, hfix, hw] at hz
  exact add_self_eq_zero.mp hz

end
end FixedRank.Radial.Words
