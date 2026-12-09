import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Basic.Complex.Basic

namespace FixedRank.Radial

variable {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]

/-- If zero has no nontrivial Jordan chain, invert A on its range and
send its kernel to zero. The resulting operator respects every symmetry
commuting with A. -/
theorem split_inverse (A : Module.End ℂ V)
    (h : Disjoint (LinearMap.ker A) (LinearMap.range A)) :
    ∃ D : Module.End ℂ V, (∀ B : Module.End ℂ V, Commute A B → Commute D B) ∧
      A * D * A = A ∧ D * A * D = D := by
  let R := LinearMap.range A
  have hinj {x y : V} (hx : x ∈ R) (hy : y ∈ R) (he : A x = A y) : x = y := by
    apply sub_eq_zero.mp
    exact Submodule.disjoint_def.mp h (x-y)
      (LinearMap.mem_ker.mpr (by rw [map_sub,he,sub_self])) (R.sub_mem hx hy)
  let f : Module.End ℂ R := A.rangeRestrict.comp R.subtype
  have hf : Function.Injective f := by
    intro x y he
    exact Subtype.ext (hinj x.property y.property (congrArg Subtype.val he))
  let e : R ≃ₗ[ℂ] R := LinearEquiv.ofBijective f ⟨hf,LinearMap.surjective_of_injective hf⟩
  have hA (z : R) : A (e.symm z : V) = (z : V) :=
    congrArg Subtype.val (e.apply_symm_apply z)
  let D : Module.End ℂ V :=
    R.subtype.comp (e.symm.toLinearMap.comp (e.symm.toLinearMap.comp A.rangeRestrict))
  have hR (x : V) : D x ∈ R := (e.symm (e.symm (A.rangeRestrict x))).property
  have hD (x : V) : A (A (D x)) = A x := by
    change A (A (e.symm (e.symm (A.rangeRestrict x)) : V)) = A x
    rw [hA,hA]
    rfl
  have uniq (x y : V) (hy : y ∈ R) (he : A (A y) = A x) : D x = y := by
    apply hinj (hR x) hy
    exact hinj (LinearMap.mem_range_self A _) (LinearMap.mem_range_self A _)
      ((hD x).trans he.symm)
  refine ⟨D,?_,?_,?_⟩
  · intro B hB
    have comm (z : V) : A (B z) = B (A z) := LinearMap.congr_fun hB.eq z
    change D * B = B * D
    apply LinearMap.ext
    intro x
    change D (B x) = B (D x)
    apply uniq
    · obtain ⟨z,hz⟩ := hR x
      exact ⟨B z, (comm z).trans (congrArg B hz)⟩
    · rw [comm (D x),comm (A (D x)),hD,comm x]
  · apply LinearMap.ext
    intro x
    change A (D (A x)) = A x
    exact hinj (LinearMap.mem_range_self A _) (LinearMap.mem_range_self A _) (hD (A x))
  · apply LinearMap.ext
    intro x
    exact uniq (A (D x)) (D x) (hR x) rfl

end FixedRank.Radial
