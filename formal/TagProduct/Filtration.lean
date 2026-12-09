import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! A family of linear observations controls the dimension of a product space.
The product need only be linear in the second variable. At each observation
where the first factor is visible, its product embeds the entire second
space into the observed output. Passing to the kernels keeps the contributions
from different observations independent. -/
namespace FixedRank.TagProduct
open Module LinearMap Finset
variable {K ι X Y Z A B : Type*} [Field K]
    [AddCommGroup X] [Module K X] [Module.Finite K X]
    [AddCommGroup Y] [Module K Y]
    [AddCommGroup Z] [Module K Z] [Module.Finite K Z]
    [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]
    {C : ℕ}

omit [Module.Finite K X] in
theorem observed (x : X →ₗ[K] A) (z : Z →ₗ[K] B) (P : X → Y →ₗ[K] Z)
    (cap : finrank K (LinearMap.range x) ≤ C)
    (prod : ∀ v w, z (P v w) = 0 ↔ x v = 0 ∨ w = 0) :
    finrank K (LinearMap.range x) * finrank K Y ≤ C * finrank K (LinearMap.range z) := by
  by_cases h : ∃ v, x v ≠ 0
  · obtain ⟨v,hv⟩ := h
    let f := z.rangeRestrict.comp (P v)
    have hf : Function.Injective f := by
      apply LinearMap.ker_eq_bot.mp
      apply LinearMap.ker_eq_bot'.mpr
      intro w hw
      have hz : z (P v w) = 0 := congrArg (fun u : LinearMap.range z => u.val) hw
      exact ((prod v w).mp hz).resolve_left hv
    exact Nat.mul_le_mul cap (LinearMap.finrank_le_finrank_of_injective hf)
  · have he : x = 0 := LinearMap.ext fun v => by
      by_contra hv
      exact h ⟨v,hv⟩
    rw [he,LinearMap.range_zero,finrank_bot,zero_mul]
    exact Nat.zero_le _

theorem filtration (S : Finset ι) (x : ι → X →ₗ[K] A) (z : ι → Z →ₗ[K] B)
    (P : X → Y →ₗ[K] Z)
    (sep : ∀ v, (∀ i ∈ S, x i v = 0) → v = 0)
    (cap : ∀ i ∈ S, finrank K (LinearMap.range (x i)) ≤ C)
    (prod : ∀ v w, ∀ i ∈ S, z i (P v w) = 0 ↔ x i v = 0 ∨ w = 0) :
    finrank K X * finrank K Y ≤ C * finrank K Z := by
  classical
  induction S using Finset.induction_on generalizing X Z with
  | empty =>
    have h : Subsingleton X := ⟨fun v w =>
      (sep v (by simp)).trans (sep w (by simp)).symm⟩
    rw [Module.finrank_zero_of_subsingleton,zero_mul]
    exact Nat.zero_le _
  | @insert i S _ ih =>
    have hi := mem_insert_self i S
    have hs (j : ι) (hj : j ∈ S) := mem_insert_of_mem (b:=i) hj
    let x' := fun j => (x j).comp (LinearMap.ker (x i)).subtype
    let z' := fun j => (z j).comp (LinearMap.ker (z i)).subtype
    let P' : LinearMap.ker (x i) → Y →ₗ[K] LinearMap.ker (z i) := fun v =>
      (P v.val).codRestrict _ fun w =>
        LinearMap.mem_ker.mpr ((prod v.val w i hi).mpr (.inl (LinearMap.mem_ker.mp v.property)))
    have sep' : ∀ v, (∀ j ∈ S, x' j v = 0) → v = 0 := by
      intro v hv
      apply Subtype.ext
      apply sep v.val
      intro j hj
      rcases mem_insert.mp hj with rfl|hj
      · exact LinearMap.mem_ker.mp v.property
      · exact hv j hj
    have cap' : ∀ j ∈ S, finrank K (LinearMap.range (x' j)) ≤ C := by
      intro j hj
      apply le_trans _ (cap j (hs j hj))
      exact Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)
    have prod' : ∀ v w, ∀ j ∈ S, z' j (P' v w) = 0 ↔ x' j v = 0 ∨ w = 0 :=
      fun v w j hj => prod v.val w j (hs j hj)
    have lower := ih x' z' P' sep' cap' prod'
    have upper := observed (x i) (z i) P (cap i hi) (fun v w => prod v w i hi)
    rw [← (x i).finrank_range_add_finrank_ker,← (z i).finrank_range_add_finrank_ker,
      Nat.add_mul,Nat.mul_add]
    exact Nat.add_le_add upper lower

end FixedRank.TagProduct
