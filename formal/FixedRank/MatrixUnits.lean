import FixedRank.RadialBase
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Module.Submodule.LinearMap

/-! A concrete finite-dimensional matrix Lie algebra action. The
commutator relation, diagonal weights, and contravariant positive form
are recorded separately, so we can work on arbitrary invariant subspaces.
No irreducibility or character formula is part of these definitions. -/
namespace FixedRank.Radial
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]

structure Action (d : ℕ) (V : Type*) [AddCommGroup V] [Module ℂ V] where
  E : Ix d → Ix d → Module.End ℂ V
  bracket : ∀ i j k l, E i j * E k l - E k l * E i j =
    (if j = k then E i l else 0) - (if i = l then E k j else 0)

namespace Action
variable (A : Action d V)

def weight (p : Exponent d) : Submodule ℂ V where
  carrier := {v | ∀ i, A.E i i v = (p i : ℂ) • v}
  zero_mem' := by intro i; simp
  add_mem' := by
    intro x y hx hy i
    rw [map_add,hx i,hy i,smul_add]
  smul_mem' := by
    intro c x hx i
    rw [map_smul,hx i,smul_comm]

theorem mem_weight {p : Exponent d} {v : V} :
    v ∈ A.weight p ↔ ∀ i, A.E i i v = (p i : ℂ) • v := Iff.rfl

def highest (p : Exponent d) : Submodule ℂ (A.weight p) where
  carrier := {v | ∀ i j, i < j → A.E i j (v : V) = 0}
  zero_mem' := by intro i j _; simp
  add_mem' := by
    intro x y hx hy i j hij
    simp only [Submodule.coe_add,map_add,hx i j hij,hy i j hij,add_zero]
  smul_mem' := by
    intro c x hx i j hij
    simp only [Submodule.coe_smul_of_tower,map_smul,hx i j hij,smul_zero]

theorem mem_highest {p : Exponent d} {v : A.weight p} :
    v ∈ A.highest p ↔ ∀ i j, i < j → A.E i j (v : V) = 0 := Iff.rfl

def C : Module.End ℂ V := ∑ i, ∑ j, A.E i j * A.E j i

/-- Real part of a positive Hermitian pairing. Only additivity and
integer scaling on the right are used by the kernel argument. -/
structure PositiveForm where
  B : V → V → ℝ
  symm : ∀ x y, B x y = B y x
  add : ∀ x y z, B x (y + z) = B x y + B x z
  scale : ∀ x y (n : ℤ), B x ((n : ℂ) • y) = (n : ℝ) * B x y
  positive : ∀ x, x ≠ 0 → 0 < B x x
  adjoint : ∀ i j x y, B x (A.E i j y) = B (A.E j i x) y

end Action
end
end FixedRank.Radial
