import Quadratic.Shuffle

/-! Relabeling the tensor sites commutes with each matrix unit. Thus the
shuffle induces a linear map on every highest-weight space. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a b d : ℕ}

theorem E_relabel {α β : Type*} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]
    (π : α ≃ β) (i j : Ix d) (f : Space α d) :
    E i j (fun w : Word β d => f (w ∘ π)) = fun w => E i j f (w ∘ π) := by
  funext w
  rw [E_apply, E_apply]
  symm
  apply Fintype.sum_equiv π
  intro s
  simp only [Function.update_comp_eq_of_injective w π.injective, Function.comp_apply]

theorem E_shuffle (i j : Ix d) (f : GridFun a b d) :
    E i j (shuffle f) = shuffle (E i j f) := by
  have hs (g : GridFun a b d) : shuffle g =
      ∑ σ : Fin b → Equiv.Perm (Fin a), fun w : Grid b a d => g (w ∘ siteSwap σ) := by
    funext w
    simp only [shuffle, Finset.sum_apply]
  rw [hs, hs, map_sum]
  exact sum_congr rfl fun σ _ => E_relabel (siteSwap σ) i j f

theorem shuffleMap_E (i j : Ix d) (f : invariant a b d) :
    (gridAction b a d).E i j (shuffleMap a b d f) =
      shuffleMap a b d ((gridAction a b d).E i j f) := by
  apply Subtype.ext
  rw [gridAction_apply, shuffleMap_apply, shuffleMap_apply, gridAction_apply, E_shuffle]

theorem shuffle_weight (p : Exponent d) (f : invariant a b d)
    (hf : f ∈ (gridAction a b d).weight p) :
    shuffleMap a b d f ∈ (gridAction b a d).weight p := by
  intro i
  rw [shuffleMap_E, hf i, map_smul]

def shuffleWeight (a b : ℕ) (p : Exponent d) :
    (gridAction a b d).weight p →ₗ[ℂ] (gridAction b a d).weight p :=
  (shuffleMap a b d).restrict (shuffle_weight p)

theorem shuffle_highest (p : Exponent d) (f : (gridAction a b d).weight p)
    (hf : f ∈ (gridAction a b d).highest p) :
    shuffleWeight a b p f ∈ (gridAction b a d).highest p := by
  intro i j hij
  change (gridAction b a d).E i j (shuffleMap a b d f.val) = 0
  rw [shuffleMap_E, hf i j hij, map_zero]

def shuffleHighest (a b : ℕ) (p : Exponent d) :
    (gridAction a b d).highest p →ₗ[ℂ] (gridAction b a d).highest p :=
  (shuffleWeight a b p).restrict (shuffle_highest p)

theorem shuffleMap_injective (hinj : ∀ f ∈ invariant a b d, shuffle f = 0 → f = 0) :
    Function.Injective (shuffleMap a b d) := by
  intro f g hfg
  have he : shuffleLinear a b d f.val = shuffleLinear a b d g.val :=
    congrArg (fun v : invariant b a d => v.val) hfg
  have hd : shuffleLinear a b d (f.val - g.val) = 0 := by
    rw [map_sub, he, sub_self]
  exact Subtype.ext (sub_eq_zero.mp (hinj _ ((invariant a b d).sub_mem f.property g.property) hd))

theorem shuffleHighest_injective (p : Exponent d)
    (hinj : ∀ f ∈ invariant a b d, shuffle f = 0 → f = 0) :
    Function.Injective (shuffleHighest a b p) := by
  intro f g hfg
  exact Subtype.ext (Subtype.ext (shuffleMap_injective hinj
    (congrArg (fun v : (gridAction b a d).highest p => v.val.val) hfg)))

theorem compare_of_shuffle {l : Shape d} (hl : IsShape a b l)
    (hinj : ∀ f ∈ invariant a b d, shuffle f = 0 → f = 0) :
    Compare a b l := by
  have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
  rw [Compare, grid_highest_coeff _ _ _ hl, grid_highest_coeff _ _ _ hl']
  exact Int.ofNat_le.mpr (LinearMap.finrank_le_finrank_of_injective
    (shuffleHighest_injective (fun i => l i) hinj))

end
end FixedRank.Radial.Words
