import Conditioned.Symmetry
import Proxy.Frequency

/-! At equal radii the Weyl denominator and the permutation correction
give a finite sum of Fourier modes indexed by two permutations. -/
namespace FixedRank.Proxy
open Finset Extraction Coupling Conditioned
noncomputable section
variable {n : ℕ}

def wall (l : Fin n → ℕ) (φ : Fin n → ℝ) : ℂ :=
  weylFactor (fun _ => 1) φ * (phase φ l)⁻¹ * correction univ l φ

private theorem unit_radius (σ : Equiv.Perm (Fin n)) :
    (weylRadius (fun _ => 1) σ : ℂ) = ((Equiv.Perm.sign σ : ℤ) : ℂ) := by
  simp [weylRadius]

theorem atom_shift (l : Fin n → ℕ) (π σ : Equiv.Perm (Fin n)) (φ : Fin n → ℝ) :
    shiftMode (shiftedIndex l σ) φ * shiftMode (shift l π) φ = shiftMode (atom l π σ) φ := by
  unfold shiftMode
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  rw [← Complex.exp_add]
  apply congrArg Complex.exp
  simp only [shiftedIndex, shift, atom, Int.cast_add, Int.cast_sub, Int.cast_natCast]
  ring

theorem wall_expansion (l : Fin n → ℕ) (φ : Fin n → ℝ) :
    wall l φ = (Fintype.card (Equiv.Perm (Fin n)) : ℂ)⁻¹ *
      ∑ π : Equiv.Perm (Fin n), ∑ σ : Equiv.Perm (Fin n),
        (((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)) *
          shiftMode (atom l π σ) φ := by
  rw [wall, ← weyl_shift_sum l (fun _ => 1) (fun _ => zero_lt_one) φ,
    correction, card_univ, mul_left_comm]
  apply congrArg ((Fintype.card (Equiv.Perm (Fin n)) : ℂ)⁻¹ * ·)
  rw [mul_sum]
  refine sum_congr rfl fun π _ => ?_
  rw [sum_mul]
  refine sum_congr rfl fun σ _ => ?_
  rw [unit_radius, ← atom_shift]
  ring

theorem wall_continuous (l : Fin n → ℕ) : Continuous (wall l) := by
  rw [funext (wall_expansion l)]
  apply continuous_const.mul
  refine continuous_finsetSum _ fun π _ => ?_
  refine continuous_finsetSum _ fun σ _ => ?_
  exact continuous_const.mul (shiftMode_continuous (atom l π σ))

end
end FixedRank.Proxy
