import Conditioned.ComplexChar
import Extraction.Factor

/-! A count variable z contributes one copy per letter. The phase factors
multiply to the phase of the total exponent vector. -/
namespace FixedRank.Conditioned
open Finset Extraction
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

theorem phase_add {n : ℕ} (θ : Fin n → ℝ) (u v : Fin n → ℕ) :
    phase θ (u + v) = phase θ u * phase θ v := by
  simp only [phase, Pi.add_apply, pow_add, prod_mul_distrib]

theorem cMass_tilted (z : ℝ) (x θ : Fin (d+2) → ℝ) (s : Multiset (Letters d g)) :
    cMass (fun v => (z : ℂ) * (basisWeight x v : ℂ) * phase θ (expandLetter v)) s =
      (z : ℂ)^s.card * ((Concentration.mass (basisWeight x) s : ℂ) *
        phase θ (s.map expandLetter).sum) := by
  refine Multiset.induction_on s ?_ ?_
  · simp [cMass, Concentration.mass, phase]
  · intro v t ih
    rw [cMass_cons, ih, Multiset.card_cons, pow_succ, Concentration.mass_cons,
      Complex.ofReal_mul, Multiset.map_cons, Multiset.sum_cons, phase_add]
    ac_rfl

theorem cChar_tilted (z : ℝ) (x θ : Fin (d+2) → ℝ) (a g : ℕ) :
    cChar (fun v : Letters d g => (z : ℂ) * (basisWeight x v : ℂ) * phase θ (expandLetter v)) a =
      (z : ℂ)^a * tiltedCharacter a g x θ := by
  rw [cChar, tiltedCharacter, mul_sum]
  refine sum_congr rfl fun s _ => ?_
  rw [cMass_tilted, s.property, fullSum]

end
end FixedRank.Conditioned
