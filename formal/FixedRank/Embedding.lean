import OAI.RepresentationTheory.FoulkesHowe.Stabilization

/-! Equivariant Hom spaces for the fixed-rank Foulkes comparison. -/

noncomputable section

namespace FixedRank

open OAI.Problem346

universe u

/-- The defining representation space in rank `d`. -/
abbrev Coord (d : ℕ) := Fin d → ℂ

/-- A complex linear action of GL(d) on the test space. -/
abbrev TestAction (d : ℕ) (T : Type u) [AddCommGroup T] [Module ℂ T] :=
  (Coord d ≃ₗ[ℂ] Coord d) →* (T ≃ₗ[ℂ] T)

variable {d a b : ℕ} {T : Type u} [AddCommGroup T] [Module ℂ T]

/-- Intertwiners into the iterated symmetric power with outer degree `a`. -/
def equivariantMaps (a b : ℕ) (ρ : TestAction d T) :
    Submodule ℂ (T →ₗ[ℂ] SymPow a (SymPow b (Coord d))) where
  carrier := {f | ∀ (g : Coord d ≃ₗ[ℂ] Coord d) (x : T),
    plethysmAction a b g (f x) = f (ρ g x)}
  zero_mem' := by intro g x; simp
  add_mem' := by
    intro f h hf hh g x
    simp only [LinearMap.add_apply, map_add, hf g x, hh g x]
  smul_mem' := by
    intro c f hf g x
    simp only [LinearMap.smul_apply, map_smul, hf g x]

/-- The action specified on double monomials is unique. -/
theorem action_eq {g : Coord d ≃ₗ[ℂ] Coord d}
    {L : Module.End ℂ (SymPow a (SymPow b (Coord d)))}
    (h : IsPlethysmAction a b (Coord d) g L) :
    L = plethysmAction a b g := by
  apply plethysm_linearMap_ext b a (Coord d)
  intro v
  exact (h v).trans (plethysmAction_symMonomial a b g v).symm

variable {ι : SymPow a (SymPow b (Coord d)) →ₗ[ℂ] SymPow b (SymPow a (Coord d))}

/-- OAI's existential equivariance condition gives the canonical intertwining law. -/
theorem embedding_commutes (hι : IsGLEquivariantEmbedding a b (Coord d) ι)
    (g : Coord d ≃ₗ[ℂ] Coord d) :
    (plethysmAction b a g).comp ι = ι.comp (plethysmAction a b g) := by
  obtain ⟨L, R, hL, hR, _, _, h⟩ := hι.2 g
  rw [action_eq hL, action_eq hR] at h
  exact h

/-- Postcomposition by an equivariant embedding preserves intertwiners. -/
def postcompose (ρ : TestAction d T) (hι : IsGLEquivariantEmbedding a b (Coord d) ι) :
    equivariantMaps a b ρ →ₗ[ℂ] equivariantMaps b a ρ where
  toFun f := ⟨ι.comp f.val, by
    intro g x
    exact (LinearMap.congr_fun (embedding_commutes hι g) (f.val x)).trans
      (congrArg ι (f.property g x))⟩
  map_add' f h := by
    apply Subtype.ext
    exact LinearMap.comp_add _ _ _
  map_smul' c f := by
    apply Subtype.ext
    exact LinearMap.comp_smul _ _ _

theorem postcompose_injective (ρ : TestAction d T)
    (hι : IsGLEquivariantEmbedding a b (Coord d) ι) :
    Function.Injective (postcompose ρ hι) := by
  intro f h heq
  apply Subtype.ext
  apply LinearMap.ext
  intro x
  apply hι.1
  exact congrArg (fun F : equivariantMaps b a ρ => F.val x) heq

/-- Dimension of the equivariant Hom space, the usual multiplicity for a simple test. -/
def multiplicity (a b : ℕ) (ρ : TestAction d T) : ℕ :=
  Module.finrank ℂ (equivariantMaps a b ρ)

theorem multiplicity_le_of_embedding [FiniteDimensional ℂ T] (ρ : TestAction d T)
    (hι : IsGLEquivariantEmbedding a b (Coord d) ι) :
    multiplicity a b ρ ≤ multiplicity b a ρ :=
  LinearMap.finrank_le_finrank_of_injective (postcompose_injective ρ hι)

/-- Compare every finite-dimensional complex linear test representation of GL(d). -/
def AllTests (d a b : ℕ) : Prop :=
  ∀ (T : Type) [AddCommGroup T] [Module ℂ T] [FiniteDimensional ℂ T]
    (ρ : TestAction d T), multiplicity a b ρ ≤ multiplicity b a ρ

theorem allTests_of_embedding (hι : IsGLEquivariantEmbedding a b (Coord d) ι) :
    AllTests d a b := by
  intro T _ _ _ ρ
  exact multiplicity_le_of_embedding ρ hι

theorem allTests_quadratic (d a b : ℕ) (ha : 2 ≤ a) (hb : a * (a - 1) ≤ b) :
    AllTests d a b := by
  obtain ⟨ι, hι⟩ := foulkes_comparison_embedding (Coord d) a b ha hb
  exact allTests_of_embedding hι

theorem allTests_diag (d a : ℕ) : AllTests d a a := by
  intro T _ _ _ ρ
  exact le_rfl

end FixedRank
