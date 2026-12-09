import FixedRank.GridWeight
import OAI.RepresentationTheory.FoulkesHowe.GeneratorLift

/-! Row monomials in the coordinate basis span. A function on grids
constant on packing fibers then descends through both symmetric powers. -/
namespace FixedRank.Radial.Words
open OAI.Problem346
noncomputable section

theorem span_monomial_of_span {X V : Type*} [AddCommGroup V] [Module ℂ V] (s : X → V)
    (hs : Submodule.span ℂ (Set.range s) = ⊤) (n : ℕ) :
    Submodule.span ℂ (Set.range (fun x : Fin n → X => symMonomial n V (fun i => s (x i)))) = ⊤ := by
  let S := Submodule.span ℂ
    (Set.range (fun x : Fin n → X => symMonomial n V (fun i => s (x i)))) 
  change S = ⊤
  -- The composite multilinear map `V^n → SymPow n V ⧸ S` vanishes.
  have hF : (S.mkQ).compMultilinearMap (symMonomialMultilinear n V) = 0 := by
    apply multilinear_eq_zero_of_span hs n
    intro x hx
    choose y hy using fun i => Set.mem_range.mp (hx i)
    have hxy : x = fun i => s (y i) := funext fun i => (hy i).symm
    have hmem : symMonomial n V x ∈ S := by
      rw [hxy]
      exact Submodule.subset_span ⟨y, rfl⟩
    have hk : symMonomial n V x ∈ LinearMap.ker S.mkQ := by
      rw [Submodule.ker_mkQ]
      exact hmem
    show S.mkQ (symMonomial n V x) = 0
    exact LinearMap.mem_ker.mp hk
  -- Hence the quotient map itself is zero.
  have hq : S.mkQ = 0 := by
    apply symPow_linearMap_ext n V
    intro x
    rw [LinearMap.zero_apply]
    show (S.mkQ.compMultilinearMap (symMonomialMultilinear n V)) x = 0
    rw [hF]
    rfl
  have hker := Submodule.ker_mkQ S
  rw [hq, LinearMap.ker_zero] at hker
  exact hker.symm

variable {a b d : ℕ}

abbrev Letters (d : ℕ) := Ix d → ℂ

def letterBasis (d : ℕ) : Module.Basis (Ix d) ℂ (Letters d) := Pi.basisFun ℂ (Ix d)

def rowGen (x : Fin b → Ix d) : SymPow b (Letters d) :=
  symMonomial b (Letters d) (fun j => letterBasis d (x j))

def gridGen (w : Grid a b d) : SymPow a (SymPow b (Letters d)) :=
  symMonomial a (SymPow b (Letters d)) (fun i => rowGen (fun j => w (i,j)))

theorem liftRow (H : (Fin b → Ix d) → ℂ)
    (hs : ∀ (σ : Equiv.Perm (Fin b)) x, H (fun i => x (σ i)) = H x) :
    ∃ L : SymPow b (Letters d) →ₗ[ℂ] ℂ, ∀ x, L (rowGen x) = H x := by
  classical
  apply exists_symPow_lift_on_spanning (letterBasis d) (letterBasis d).span_eq H _ hs
  intro x i
  exact ⟨(letterBasis d).constr ℂ (fun y => H (Function.update x i y)),
    fun y => (letterBasis d).constr_basis ℂ _ y⟩

theorem liftGrid (f : GridFun a b d) (hf : f ∈ invariant a b d) :
    ∃ L : SymPow a (SymPow b (Letters d)) →ₗ[ℂ] ℂ, ∀ w : Grid a b d, L (gridGen w) = f w := by
  classical
  let F (x : Fin a → Fin b → Ix d) := f (Function.uncurry x)
  have hlin : ∀ x : Fin a → Fin b → Ix d, ∀ i : Fin a,
      ∃ L : SymPow b (Letters d) →ₗ[ℂ] ℂ, ∀ y, L (rowGen y) = F (Function.update x i y) := by
    intro x i
    apply liftRow (fun y => F (Function.update x i y))
    intro σ y
    let τ : Fin a → Equiv.Perm (Fin b) := Function.update (fun _ => 1) i σ
    apply invariant_iff.mp hf
    have he : Function.uncurry (Function.update x i (fun k => y (σ k))) =
        Function.uncurry (Function.update x i y) ∘ permGrid 1 τ := by
      funext ⟨r,j⟩
      change Function.update x i (fun k => y (σ k)) r j = Function.update x i y r (τ r j)
      by_cases hr : r = i
      · subst r
        simp [τ]
      · simp [τ,hr]
    rw [he,pack_perm]
  have hsym : ∀ (ρ : Equiv.Perm (Fin a)) (x : Fin a → Fin b → Ix d),
      F (fun i => x (ρ i)) = F x := by
    intro ρ x
    apply invariant_iff.mp hf
    exact pack_perm ρ (fun _ => 1) (Function.uncurry x)
  have hspan : Submodule.span ℂ (Set.range (@rowGen b d)) = ⊤ :=
    span_monomial_of_span (letterBasis d) (letterBasis d).span_eq b
  obtain ⟨L,hL⟩ := exists_symPow_lift_on_spanning rowGen hspan F hlin hsym
  exact ⟨L,fun w => hL (fun i j => w (i,j))⟩

end
end FixedRank.Radial.Words
