import Series.Fibers
import Quadratic.ShuffleHighest

/-! Refining the fibers of a packing map enlarges its space of invariant
word functions. Relabeling the sites along an equivalence intertwines the
matrix units, so this inclusion holds on every highest-weight space. -/
namespace FixedRank.Radial.Words
noncomputable section
variable {d : ℕ} {α β α' β' : Type*}

def fiberSchur (wt : β → Shape d) (l : Shape d) : ℤ :=
  ∑ σ : Perm d, (Equiv.Perm.sign σ : ℤ) *
    (Nat.card {y : β // ∀ i, (wt y i : ℤ) = shifted l i + (σ i).val} : ℤ)

def fiberPull (pack₁ : Word α d → β) (pack₂ : Word α' d → β') (π : α ≃ α')
    (href : ∀ w v, pack₂ w = pack₂ v → pack₁ (w ∘ π) = pack₁ (v ∘ π)) :
    fiberInvariant pack₁ →ₗ[ℂ] fiberInvariant pack₂ where
  toFun f := ⟨fun w => f.val (w ∘ π), fun w v h => f.property _ _ (href w v h)⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem fiberPull_injective (pack₁ : Word α d → β) (pack₂ : Word α' d → β') (π : α ≃ α')
    (href : ∀ w v, pack₂ w = pack₂ v → pack₁ (w ∘ π) = pack₁ (v ∘ π)) :
    Function.Injective (fiberPull pack₁ pack₂ π href) := by
  intro f g he
  apply Subtype.ext
  funext w
  have h : f.val ((w ∘ π.symm) ∘ π) = g.val ((w ∘ π.symm) ∘ π) :=
    congrArg (fun u : fiberInvariant pack₂ => u.val (w ∘ π.symm)) he
  have hw : (w ∘ π.symm) ∘ π = w := by funext i; simp
  rwa [hw] at h

variable [Fintype α] [DecidableEq α] [Finite β]

theorem fiber_schur_eq (pack' : Word α d → β) (wt : β → Shape d)
    (hs : Function.Surjective pack')
    (hw : ∀ w i, wt (pack' w) i = ∑ s : α, if w s = i then 1 else 0)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u)
    (l : Shape d) (hl : Antitone l) :
    fiberSchur wt l =
      (Module.finrank ℂ ((fiberAction pack' hr).highest (fun i => l i)) : ℤ) := by
  have h := Action.weyl_dimension (fiberAction pack' hr) (fiberForm pack' hr) l hl
  simpa only [fiberSchur, fiber_weight_count pack' wt hs hw hr] using h

variable [Fintype α'] [DecidableEq α'] [Finite β']

theorem fiber_schur_refine (pack₁ : Word α d → β) (wt₁ : β → Shape d)
    (hs₁ : Function.Surjective pack₁)
    (hw₁ : ∀ w i, wt₁ (pack₁ w) i = ∑ s : α, if w s = i then 1 else 0)
    (hr₁ : ∀ w v, pack₁ w = pack₁ v →
      ∃ ρ : Equiv.Perm α, w ∘ ρ = v ∧ ∀ u, pack₁ (u ∘ ρ) = pack₁ u)
    (pack₂ : Word α' d → β') (wt₂ : β' → Shape d)
    (hs₂ : Function.Surjective pack₂)
    (hw₂ : ∀ w i, wt₂ (pack₂ w) i = ∑ s : α', if w s = i then 1 else 0)
    (hr₂ : ∀ w v, pack₂ w = pack₂ v →
      ∃ ρ : Equiv.Perm α', w ∘ ρ = v ∧ ∀ u, pack₂ (u ∘ ρ) = pack₂ u)
    (π : α ≃ α')
    (href : ∀ w v, pack₂ w = pack₂ v → pack₁ (w ∘ π) = pack₁ (v ∘ π))
    (l : Shape d) (hl : Antitone l) : fiberSchur wt₁ l ≤ fiberSchur wt₂ l := by
  let A := fiberAction pack₁ hr₁
  let A' := fiberAction pack₂ hr₂
  let T := fiberPull pack₁ pack₂ π href
  let p : Exponent d := fun i => l i
  have hE (i j : Ix d) (f : fiberInvariant pack₁) : A'.E i j (T f) = T (A.E i j f) :=
    Subtype.ext (E_relabel π i j f.val)
  have hw (f : fiberInvariant pack₁) (hf : f ∈ A.weight p) : T f ∈ A'.weight p := by
    intro i
    rw [hE, hf i, map_smul]
  let W : A.weight p →ₗ[ℂ] A'.weight p := T.restrict hw
  have hh (f : A.weight p) (hf : f ∈ A.highest p) : W f ∈ A'.highest p := by
    intro i j hij
    change A'.E i j (T f.val) = 0
    rw [hE, hf i j hij, map_zero]
  let H : A.highest p →ₗ[ℂ] A'.highest p := W.restrict hh
  have hi : Function.Injective H := by
    intro f g hfg
    exact Subtype.ext (Subtype.ext (fiberPull_injective pack₁ pack₂ π href
      (congrArg (fun u : A'.highest p => u.val.val) hfg)))
  rw [fiber_schur_eq pack₁ wt₁ hs₁ hw₁ hr₁ l hl, fiber_schur_eq pack₂ wt₂ hs₂ hw₂ hr₂ l hl]
  exact Int.ofNat_le.mpr (LinearMap.finrank_le_finrank_of_injective hi)

end
end FixedRank.Radial.Words
