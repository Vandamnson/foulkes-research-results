import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Functions supported on selected fibers and constant on each fiber
have one independent coordinate for every selected value. -/

namespace FixedRank

theorem finrank_fiber_functions {X Y : Type*} (f : X → Y) (q : Y → Prop)
    (S : Submodule ℂ (X → ℂ)) [Finite {y // q y}]
    (hS : ∀ F : X → ℂ, F ∈ S ↔ (∀ x x', f x = f x' → F x = F x') ∧
      (∀ x, ¬ q (f x) → F x = 0))
    (hsurj : ∀ y, q y → ∃ x, f x = y) :
    Module.finrank ℂ S = Nat.card {y // q y} := by
  classical
  let rep (y : {y // q y}) := Classical.choose (hsurj y.val y.property)
  have hrep (y : {y // q y}) : f (rep y) = y.val :=
    Classical.choose_spec (hsurj y.val y.property)
  let ev : S →ₗ[ℂ] ({y // q y} → ℂ) :=
    { toFun := fun F y => F.val (rep y)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hi : Function.Injective ev := by
    intro F G h
    have hF := (hS _).mp F.property
    have hG := (hS _).mp G.property
    apply Subtype.ext
    funext x
    by_cases hx : q (f x)
    · let y : {y // q y} := ⟨f x, hx⟩
      exact (hF.1 x (rep y) (hrep y).symm).trans
        ((congrFun h y).trans (hG.1 (rep y) x (hrep y)))
    · exact (hF.2 x hx).trans (hG.2 x hx).symm
  have hs : Function.Surjective ev := by
    intro g
    let u (y : Y) : ℂ := if hy : q y then g ⟨y, hy⟩ else 0
    have hu : u ∘ f ∈ S := by
      refine (hS _).mpr ⟨fun _ _ h => congrArg u h, ?_⟩
      intro x h
      simp [u, h]
    refine ⟨⟨u ∘ f, hu⟩, ?_⟩
    funext y
    change u (f (rep y)) = g y
    rw [hrep y]
    simp [u, y.property]
  let e := LinearEquiv.ofBijective ev ⟨hi, hs⟩
  let _ := Fintype.ofFinite {y // q y}
  rw [e.finrank_eq, Module.finrank_pi, Nat.card_eq_fintype_card]

end FixedRank
