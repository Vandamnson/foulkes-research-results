import FixedRank.MatrixUnits

/-! The Casimir is self-adjoint for a positive contravariant form.
Consequently its integer shifts have disjoint kernel and image. -/
namespace FixedRank.Radial.Action
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]

namespace PositiveForm
variable {A : Action d V} (P : A.PositiveForm)

theorem zero_right (x : V) : P.B x 0 = 0 := by
  simpa using P.scale x x 0

theorem zero_left (x : V) : P.B 0 x = 0 := by
  rw [P.symm, P.zero_right]

theorem nonneg (x : V) : 0 ≤ P.B x x := by
  by_cases hx : x = 0
  · subst x
    exact (P.zero_right 0).ge
  exact (P.positive x hx).le

theorem sub_right (x y z : V) : P.B x (y - z) = P.B x y - P.B x z := by
  rw [eq_sub_iff_add_eq, ← P.add, sub_add_cancel]

theorem sub_left (x y z : V) : P.B (x - y) z = P.B x z - P.B y z := by
  rw [P.symm (x - y) z, P.sub_right, P.symm z x, P.symm z y]

theorem scale_left (x y : V) (n : ℤ) : P.B ((n : ℂ) • x) y = (n : ℝ) * P.B x y := by
  rw [P.symm, P.scale, P.symm y x]

theorem sum_right {ι : Type*} (x : V) (s : Finset ι) (f : ι → V) :
    P.B x (∑ i ∈ s, f i) = ∑ i ∈ s, P.B x (f i) := by
  let g : V →+ ℝ := { toFun := P.B x, map_zero' := P.zero_right x, map_add' := P.add x }
  exact map_sum g f s

theorem sum_left {ι : Type*} (x : V) (s : Finset ι) (f : ι → V) :
    P.B (∑ i ∈ s, f i) x = ∑ i ∈ s, P.B (f i) x := by
  rw [P.symm _ x, P.sum_right]
  exact Finset.sum_congr rfl fun i _ => P.symm x (f i)

theorem C_adjoint (x y : V) : P.B x (A.C y) = P.B (A.C x) y := by
  simp only [C, LinearMap.sum_apply, Module.End.mul_apply, P.sum_right, P.sum_left, P.adjoint]

theorem shift_adjoint (n : ℤ) (x y : V) :
    P.B x ((A.C - (n : ℂ) • (1 : Module.End ℂ V)) y) =
      P.B ((A.C - (n : ℂ) • (1 : Module.End ℂ V)) x) y := by
  simp only [LinearMap.sub_apply, LinearMap.smul_apply, Module.End.one_apply,
    P.sub_right, P.sub_left, P.scale, P.scale_left, P.C_adjoint]

end PositiveForm

theorem shift_disjoint (A : Action d V) (P : A.PositiveForm) (n : ℤ) :
    Disjoint (LinearMap.ker (A.C - (n : ℂ) • (1 : Module.End ℂ V)))
      (LinearMap.range (A.C - (n : ℂ) • (1 : Module.End ℂ V))) := by
  apply Submodule.disjoint_def.mpr
  intro x hx hx'
  obtain ⟨y, hy⟩ := LinearMap.mem_range.mp hx'
  have he := P.shift_adjoint n x y
  rw [hy, LinearMap.mem_ker.mp hx, P.zero_left] at he
  by_contra h
  exact (P.positive x h).ne' he

end FixedRank.Radial.Action
