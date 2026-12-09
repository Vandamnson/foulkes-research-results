import Extraction.Integral
import Extraction.Denominator

/-! On the tilted torus the signed integrand has three factors. The
ordinary character carries the multiset weights, the Weyl denominator
carries the signs, and the final phase selects the target shape. -/
namespace FixedRank.Extraction
open Finset
open Concentration (Letters)
noncomputable section
variable {r d a g : ℕ}

def torusPoint (x θ : Fin r → ℝ) (i : Fin r) : ℂ :=
  (x i : ℂ) * Complex.exp (Complex.I * (θ i : ℂ))

def phase (θ : Fin r → ℝ) (p : Fin r → ℕ) : ℂ :=
  ∏ i, Complex.exp (Complex.I * (θ i : ℂ)) ^ p i

def tiltedCharacter (a g : ℕ) (x θ : Fin (d+2) → ℝ) : ℂ :=
  ∑ s : Sym (Letters d g) a,
    (Concentration.mass (basisWeight x) s.val : ℂ) * phase θ (fullSum s)

theorem radial_monomial (x θ : Fin (d+1) → ℝ) (p : Shape d) :
    (mon x p : ℂ) * phase θ p = ∏ i, torusPoint x θ i ^ p i := by
  simp only [mon, phase, torusPoint, Complex.ofReal_prod, Complex.ofReal_pow,
    mul_pow, prod_mul_distrib]

theorem tiltedCharacter_eval (a g : ℕ) (x θ : Fin (d+2) → ℝ) :
    tiltedCharacter a g x θ =
      ∑ s : Sym (Letters d g) a, ∏ i, torusPoint x θ i ^ fullSum s i := by
  unfold tiltedCharacter
  refine sum_congr rfl fun s _ => ?_
  rw [mass_fullSum, radial_monomial]

private theorem mode_split (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2)))
    (s : Sym (Letters d g) a) (θ : Fin (d+2) → ℝ) :
    mode (modeIndex σ s) (targetIndex l) θ =
      phase θ (fullSum s) * (phase θ (idx 1) / phase θ (idx σ)) * (phase θ l)⁻¹ := by
  simp only [mode, phase, div_eq_mul_inv, ← prod_inv_distrib, ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  simp only [modeIndex, targetIndex, idx, Equiv.Perm.one_apply, Int.cast_sub,
    Int.cast_add, Int.cast_natCast, ← Complex.exp_nat_mul, ← Complex.exp_neg, ← Complex.exp_add]
  apply congrArg Complex.exp
  ring

private theorem radial_ratio (x θ : Fin (d+2) → ℝ) (σ : Equiv.Perm (Fin (d+2))) :
    (ratio x σ : ℂ) * (phase θ (idx 1) / phase θ (idx σ)) =
      (∏ i, torusPoint x θ i ^ i.val) / (∏ i, torusPoint x θ i ^ (σ i).val) := by
  rw [ratio, Complex.ofReal_div, div_mul_div_comm]
  exact congrArg₂ (· / ·) (radial_monomial x θ (idx 1)) (radial_monomial x θ (idx σ))

theorem expanded_factor (a g : ℕ) (l : Shape (d+1)) (x θ : Fin (d+2) → ℝ)
    (hx : ∀ i, 0 < x i) :
    expandedIntegrand a g l x θ =
      tiltedCharacter a g x θ *
        (∏ j : Fin (d+2), ∏ i ∈ univ.filter (· < j),
          (1 - torusPoint x θ j / torusPoint x θ i)) * (phase θ l)⁻¹ := by
  let z := torusPoint x θ
  have hz (i) : z i ≠ 0 := mul_ne_zero (Complex.ofReal_ne_zero.mpr (hx i).ne')
    (Complex.exp_ne_zero _)
  let D (σ : Equiv.Perm (Fin (d+2))) : ℂ := ((Equiv.Perm.sign σ : ℤ) : ℂ) *
    (∏ i, z i ^ i.val) / (∏ i, z i ^ (σ i).val)
  have hD (σ : Equiv.Perm (Fin (d+2))) : D σ = ((Equiv.Perm.sign σ : ℤ) : ℂ) *
      ((ratio x σ : ℂ) * (phase θ (idx 1) / phase θ (idx σ))) := by
    rw [radial_ratio, ← mul_div_assoc]
  calc
    _ = ∑ σ, D σ * (tiltedCharacter a g x θ * (phase θ l)⁻¹) := by
      rw [expandedIntegrand, Fintype.sum_prod_type]
      refine sum_congr rfl fun σ _ => ?_
      rw [tiltedCharacter, sum_mul, mul_sum]
      refine sum_congr rfl fun s _ => ?_
      change ((Equiv.Perm.sign σ : ℤ) : ℂ) * (ratio x σ : ℂ) *
          (Concentration.mass (basisWeight x) s.val : ℂ) * mode (modeIndex σ s) (targetIndex l) θ =
        D σ * ((Concentration.mass (basisWeight x) s.val : ℂ) * phase θ (fullSum s) * (phase θ l)⁻¹)
      rw [mode_split, hD]
      ring
    _ = (∑ σ, D σ) * (tiltedCharacter a g x θ * (phase θ l)⁻¹) := (sum_mul _ _ _).symm
    _ = _ := by
      rw [show (∑ σ, D σ) = _ from weyl_denominator z hz]
      ring

end
end FixedRank.Extraction
