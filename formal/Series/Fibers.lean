import FixedRank.GridWeight

/-! Word functions constant on the fibers of a site-permutation quotient.
Each label contributes one dimension at its weight. Alternating these counts
therefore extracts a genuine highest-weight dimension. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {d : ℕ} {α β : Type*}

def fiberInvariant (pack' : Word α d → β) : Submodule ℂ (Space α d) where
  carrier := {f | ∀ w v, pack' w = pack' v → f w = f v}
  zero_mem' := by intro w v _; rfl
  add_mem' := by
    intro f g hf hg w v h
    simp only [Pi.add_apply, hf w v h, hg w v h]
  smul_mem' := by
    intro c f hf w v h
    simp only [Pi.smul_apply, hf w v h]

variable [Fintype α] [DecidableEq α]

theorem E_fiberInvariant (pack' : Word α d → β)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u)
    (i j : Ix d) (f : Space α d) (hf : f ∈ fiberInvariant pack') :
    E i j f ∈ fiberInvariant pack' := by
  intro w v h
  obtain ⟨π, rfl, hπ⟩ := hr w v h
  rw [E_apply, E_apply]
  symm
  apply Fintype.sum_equiv π
  intro s
  rw [Function.comp_apply]
  split
  · have he := Function.update_comp_eq_of_injective w π.injective s j
    exact hf _ _ ((congrArg pack' he.symm).trans (hπ _))
  · rfl

def fiberAction (pack' : Word α d → β)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u) :
    Action d (fiberInvariant pack') :=
  (action α d).onSub (fiberInvariant pack') (E_fiberInvariant pack' hr)

def fiberForm (pack' : Word α d → β)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u) :
    (fiberAction pack' hr).PositiveForm :=
  (action α d).onSubForm (fiberInvariant pack') (E_fiberInvariant pack' hr)
    (wordForm _ (fun _ _ => rfl))

theorem E_fiber_diag (pack' : Word α d → β) (wt : β → Shape d)
    (hw : ∀ w i, wt (pack' w) i = ∑ s : α, if w s = i then 1 else 0)
    (i : Ix d) (f : Space α d) (w : Word α d) :
    E i i f w = (wt (pack' w) i : ℂ) * f w := by
  rw [E_apply, hw, Nat.cast_sum, sum_mul]
  refine sum_congr rfl fun s _ => ?_
  by_cases h : w s = i
  · subst i
    simp
  · simp [h]

theorem fiber_weight_iff (pack' : Word α d → β) (wt : β → Shape d)
    (hw : ∀ w i, wt (pack' w) i = ∑ s : α, if w s = i then 1 else 0)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u)
    (p : Exponent d) (f : fiberInvariant pack') :
    f ∈ (fiberAction pack' hr).weight p ↔
      ∀ w, ¬ (∀ i, (wt (pack' w) i : ℤ) = p i) → f.val w = 0 := by
  rw [Action.mem_weight]
  constructor
  · intro h w hn
    by_contra hne
    apply hn
    intro i
    have hv := congrArg (fun g : fiberInvariant pack' => g.val w) (h i)
    change E i i f.val w = (p i : ℂ) * f.val w at hv
    rw [E_fiber_diag pack' wt hw] at hv
    exact_mod_cast mul_right_cancel₀ hne hv
  · intro h i
    apply Subtype.ext
    funext w
    change E i i f.val w = (p i : ℂ) * f.val w
    rw [E_fiber_diag pack' wt hw]
    by_cases he : ∀ j, (wt (pack' w) j : ℤ) = p j
    · rw [← he i, Int.cast_natCast]
    · rw [h w he, mul_zero, mul_zero]

variable [Finite β]

theorem fiber_weight_count (pack' : Word α d → β) (wt : β → Shape d)
    (hs : Function.Surjective pack')
    (hw : ∀ w i, wt (pack' w) i = ∑ s : α, if w s = i then 1 else 0)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u)
    (p : Exponent d) :
    Module.finrank ℂ ((fiberAction pack' hr).weight p) =
      Nat.card {y : β // ∀ i, (wt y i : ℤ) = p i} := by
  let U := fiberInvariant pack'
  let S := (fiberAction pack' hr).weight p
  rw [(Submodule.equivMapOfInjective U.subtype U.injective_subtype S).finrank_eq]
  apply finrank_fiber_functions pack' (fun y => ∀ i, (wt y i : ℤ) = p i)
  · intro F
    constructor
    · rintro ⟨g, hg, rfl⟩
      exact ⟨g.property, (fiber_weight_iff pack' wt hw hr p g).mp hg⟩
    · rintro ⟨hF, hz⟩
      exact ⟨⟨F, hF⟩, (fiber_weight_iff pack' wt hw hr p _).mpr hz, rfl⟩
  · exact fun y _ => hs y

theorem fiber_schur_nonneg (pack' : Word α d → β) (wt : β → Shape d)
    (hs : Function.Surjective pack')
    (hw : ∀ w i, wt (pack' w) i = ∑ s : α, if w s = i then 1 else 0)
    (hr : ∀ w v, pack' w = pack' v →
      ∃ π : Equiv.Perm α, w ∘ π = v ∧ ∀ u, pack' (u ∘ π) = pack' u)
    (l : Shape d) (hl : Antitone l) :
    0 ≤ ∑ σ : Perm d, (Equiv.Perm.sign σ : ℤ) *
      (Nat.card {y : β // ∀ i, (wt y i : ℤ) = shifted l i + (σ i).val} : ℤ) := by
  have h := Action.weyl_dimension (fiberAction pack' hr) (fiberForm pack' hr) l hl
  simp only [fiber_weight_count pack' wt hs hw hr] at h
  rw [h]
  exact Int.natCast_nonneg _

end
end FixedRank.Radial.Words
