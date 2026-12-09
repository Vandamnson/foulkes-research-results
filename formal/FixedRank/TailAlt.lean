import FixedRank.Symmetry
import Mathlib.GroupTheory.Perm.Fin

/-! Alternation on the tail with all Weyl shifts from the full rank. -/

namespace FixedRank
open Equiv.Perm
variable {d : ℕ}

def tailArg (p : Exponent d) (σ : Equiv.Perm (Fin (d+2))) : Exponent d :=
  fun i => p i + ((σ i.succ).val : ℤ) - 1

noncomputable def tailAlt (F : Exponent d → ℕ) (p : Exponent d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+2)), (Equiv.Perm.sign σ : ℤ) * (F (tailArg p σ) : ℤ)

/-- A tail permutation extends by fixing the first coordinate. This
preserves its sign and transports all the shifted arguments together. -/
theorem tailAlt_alternating (F : Exponent d → ℕ)
    (hF : ∀ (p : Exponent d) (τ : Equiv.Perm (Fin (d+1))), F (p ∘ τ) = F p) :
    Alternating (tailAlt F) := by
  intro p τ
  let ρ := decomposeFin'Symm 0 τ
  have hρ : sign ρ = sign τ := by simp [ρ,sign_decomposeFin'Symm]
  unfold tailAlt
  rw [Finset.sum_mul]
  symm
  apply Fintype.sum_equiv (Equiv.mulRight ρ)
  intro σ
  change _ = (sign (σ * ρ) : ℤ) * (F (tailArg p σ ∘ τ) : ℤ)
  rw [hF,sign_mul,hρ,Units.val_mul,mul_right_comm]

/-- No coordinate of a surviving exponent can lie below −d since the
largest possible tail shift is d. -/
theorem tailAlt_lower (F : Exponent d → ℕ)
    (hF : ∀ p, F p ≠ 0 → ∀ i, 0 ≤ p i) (p : Exponent d)
    (h : tailAlt F p ≠ 0) : ∀ i, -(d : ℤ) ≤ p i := by
  unfold tailAlt at h
  obtain ⟨σ,_,hs⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have hw : F (tailArg p σ) ≠ 0 := by
    intro he
    rw [he,Nat.cast_zero,mul_zero] at hs
    exact hs rfl
  intro i
  have hi := hF _ hw i
  have hv := (σ i.succ).isLt
  unfold tailArg at hi
  omega

end FixedRank
