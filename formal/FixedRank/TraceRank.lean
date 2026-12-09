import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! A partial inverse splits off the kernel. The trace of the resulting
projection counts the complementary dimensions, without requiring
diagonalizability of the original map. -/

namespace FixedRank.Radial

variable {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]

theorem trace_partial_inverse (A D : Module.End ℂ V) (h : A * D * A = A) :
    LinearMap.trace ℂ V (D * A) = (Module.finrank ℂ V : ℂ) -
      (Module.finrank ℂ (LinearMap.ker A) : ℂ) := by
  have ha : A * (D * A) = A := (mul_assoc A D A).symm.trans h
  have hp : IsIdempotentElem (D * A) :=
    (mul_assoc D A (D * A)).trans (congrArg (D * ·) ha)
  have hk : LinearMap.ker (D * A) = LinearMap.ker A := by
    refine le_antisymm ?_ (LinearMap.ker_le_ker_comp A D)
    calc
      _ ≤ LinearMap.ker (A * (D * A)) := LinearMap.ker_le_ker_comp (D * A) A
      _ = _ := by rw [ha]
  have hpr := (LinearMap.isProj_range_iff_isIdempotentElem (D * A)).mpr hp
  rw [LinearMap.IsProj.trace hpr,eq_sub_iff_add_eq,← Nat.cast_add,← hk,
    LinearMap.finrank_range_add_finrank_ker]

end FixedRank.Radial
