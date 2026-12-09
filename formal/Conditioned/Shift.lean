import Extraction.Anchor
import Extraction.RareBlock

/-! Shifted targets under a permutation of all rows. For a weight `l` and a
permutation `π` of all `r` rows (including the first, which may be anchored
later), the shift `shift l π` has total zero, so the permuted target
`permutedTarget l π = l + shift l π` has the same total as `l`. Multiplying a
mode extracting `l` by the shift mode extracts the permuted target. For
`r = d+2`, hitting the permuted target is equivalent to matching the shifted
partial sums row by row. -/
namespace FixedRank.Conditioned
open Finset
open FixedRank.Extraction
open Concentration (Letters)
noncomputable section

section General

variable {r : ℕ}

def shift (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) (i : Fin r) : ℤ :=
  (l (π i) : ℤ) - ((π i).val : ℤ) - ((l i : ℤ) - (i.val : ℤ))

theorem sum_shift (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) :
    (∑ i, shift l π i) = 0 := by
  have h : (∑ i, ((l (π i) : ℤ) - ((π i).val : ℤ))) = ∑ i, ((l i : ℤ) - (i.val : ℤ)) :=
    Equiv.sum_comp π (fun i : Fin r => (l i : ℤ) - (i.val : ℤ))
  unfold shift
  rw [Finset.sum_sub_distrib, h, sub_self]

def permutedTarget (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) (i : Fin r) : ℤ :=
  (l i : ℤ) + shift l π i

theorem permutedTarget_apply (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) (i : Fin r) :
    permutedTarget l π i = (l (π i) : ℤ) - ((π i).val : ℤ) + (i.val : ℤ) := by
  unfold permutedTarget shift
  ring

theorem sum_permutedTarget (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) :
    (∑ i, permutedTarget l π i) = ∑ i, (l i : ℤ) := by
  unfold permutedTarget
  rw [Finset.sum_add_distrib, sum_shift, add_zero]

theorem sum_permutedTarget_natCast (l : Fin r → ℕ) (π : Equiv.Perm (Fin r)) :
    (∑ i, permutedTarget l π i) = ((∑ i, l i : ℕ) : ℤ) := by
  rw [sum_permutedTarget, Nat.cast_sum]

theorem mode_mul_shiftMode (m : Fin r → ℤ) (l : Fin r → ℕ) (π : Equiv.Perm (Fin r))
    (θ : Fin r → ℝ) :
    mode m (fun i => (l i : ℤ)) θ * shiftMode (shift l π) θ =
      mode m (permutedTarget l π) θ := by
  unfold FixedRank.Extraction.mode FixedRank.Extraction.shiftMode
  rw [← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  rw [← Complex.exp_add]
  congr 1
  unfold permutedTarget
  push_cast
  ring

end General

section Full

variable {d a g : ℕ}

theorem modeIndex_eq_permutedTarget_iff (l : Fin (d+2) → ℕ)
    (π σ : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a) :
    modeIndex σ s = permutedTarget l π ↔
      ∀ i, (fullSum s i : ℤ) - ((σ i).val : ℤ) = (l (π i) : ℤ) - ((π i).val : ℤ) := by
  constructor
  · intro h i
    have he := congrFun h i
    simp only [modeIndex, permutedTarget, shift] at he
    omega
  · intro h
    funext i
    have he := h i
    simp only [modeIndex, permutedTarget, shift]
    omega

end Full

end

end FixedRank.Conditioned

