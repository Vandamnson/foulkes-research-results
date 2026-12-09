import Extraction.Alternating
import Mathlib.Basic.Complex.Basic

/-! Right multiplication by a permutation that stabilizes the radii leaves
the staircase ratio unchanged and multiplies the signed weight by its sign. -/
namespace FixedRank.Conditioned
open Extraction
variable {d : ℕ}

theorem ratio_stabilizer (x : Fin (d+2) → ℝ) (π σ : Equiv.Perm (Fin (d+2)))
    (hπ : ∀ i, x (π i) = x i) : ratio x (σ * π) = ratio x σ := by
  have hd : mon x (idx (σ * π)) = mon x (idx σ) := by
    unfold mon idx
    calc
      _ = ∏ i, x (π i) ^ (σ (π i)).val := by simp only [Equiv.Perm.mul_apply, hπ]
      _ = _ := Equiv.prod_comp π (fun i => x i ^ (σ i).val)
  unfold ratio
  rw [hd]

theorem sign_ratio_stabilizer (x : Fin (d+2) → ℝ) (π σ : Equiv.Perm (Fin (d+2)))
    (hπ : ∀ i, x (π i) = x i) :
    ((Equiv.Perm.sign (σ * π) : ℤ) : ℂ) * (ratio x (σ * π) : ℂ) =
      ((Equiv.Perm.sign π : ℤ) : ℂ) *
        (((Equiv.Perm.sign σ : ℤ) : ℂ) * (ratio x σ : ℂ)) := by
  rw [ratio_stabilizer x π σ hπ, Equiv.Perm.sign_mul, Units.val_mul, Int.cast_mul]
  ac_rfl

end FixedRank.Conditioned
