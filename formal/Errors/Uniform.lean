import Errors.Minor
import Errors.Control
import Errors.PieriInduction

/-! For fixed rank one constant controls all the transverse minors.
It is independent of the shape being tested, the core and both degrees. -/
namespace FixedRank.Errors
open Finset
noncomputable section
variable {d : ℕ}

theorem numerator_controlled {m : Shape d} (hm : Antitone m) :
    Controlled (mass m) (numerator m) :=
  pieri_induction Controlled (controlled_zero d) controlled_strip controlled_sub controlled_sum hm

theorem uniform_minor (d : ℕ) :
    ∃ C : ℕ, ∀ (x : Fin (d+3)) (y : Fin (d+2)) (B : (Exponent d → ℤ) →+ ℤ)
      (U : ℤ), 0 ≤ U →
      (∀ L : List ℕ, L.sum = mass (minorShape x y) → |B (strips d L)| ≤ U) →
      |B (numerator (minorShape x y))| ≤ (C : ℤ) * U := by
  classical
  have h : ∀ z : Fin (d+3) × Fin (d+2),
      Controlled (mass (minorShape z.1 z.2)) (numerator (minorShape z.1 z.2)) :=
    fun z => numerator_controlled (minorShape_anti z.1 z.2)
  unfold Controlled at h
  choose c hc using h
  refine ⟨univ.sup c,?_⟩
  intro x y B U hU hb
  have hle : c (x,y) ≤ univ.sup c := le_sup (f:=c) (mem_univ _)
  exact (hc (x,y) B U hU hb).trans
    (mul_le_mul_of_nonneg_right (by exact_mod_cast hle) hU)

end
end FixedRank.Errors
