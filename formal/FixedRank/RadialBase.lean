import FixedRank.Schur
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring

/-! Scalar trace identities used in the highest-weight comparison. Indices
are zero-based. R p i j models the trace of D E_ij E_ji on weight p,
where D preserves weights and commutes with the matrix units. -/
namespace FixedRank.Radial
open Finset
noncomputable section
abbrev Ix (d : ℕ) := Fin (d+1)
abbrev Perm (d : ℕ) := Equiv.Perm (Ix d)
variable {d : ℕ}

def point (x : Exponent d) (σ : Perm d) : Exponent d :=
  fun i => x i + (σ i).val

def move (p : Exponent d) (i j : Ix d) (k : ℕ) : Exponent d :=
  fun r => p r + (if r = i then (k : ℤ) else 0) - (if r = j then (k : ℤ) else 0)

def sign (σ : Perm d) : ℂ := ((Equiv.Perm.sign σ : ℤ) : ℂ)

def cas (p : Exponent d) : ℂ :=
  ∑ i, ((p i : ℂ)^2 + ((d : ℂ) - 2 * (i.val : ℂ)) * p i)

structure Traces (d : ℕ) where
  T : Exponent d → ℂ
  R : Exponent d → Ix d → Ix d → ℂ
  comm : ∀ p i j, R p i j - R p j i = ((p i : ℂ) - p j) * T p
  cyclic : ∀ p i j, R p j i = R (move p i j 1) i j

def total (t : Traces d) (p : Exponent d) : ℂ :=
  (∑ i, (p i : ℂ)^2) * t.T p +
    ∑ i, ∑ j, if i = j then 0 else t.R p i j

def term (t : Traces d) (x : Exponent d) (a b : Ix d) (σ : Perm d) : ℂ :=
  t.R (point x σ) (σ.symm b) (σ.symm a)

end
end FixedRank.Radial
