import FixedRank.GridWeight

/-! An unnormalized sum over column permutations followed by transposition.
A permutation of target rows reorders the summation indices and applies
a common permutation within each source row. -/

namespace FixedRank.Radial.Words
open Finset
variable {a b d : ℕ}

def siteSwap (σ : Fin b → Equiv.Perm (Fin a)) : Fin a × Fin b ≃ Fin b × Fin a where
  toFun z := (z.2, σ z.2 z.1)
  invFun z := ((σ z.1).symm z.2, z.1)
  left_inv z := by simp
  right_inv z := by simp

theorem siteSwap_apply (σ : Fin b → Equiv.Perm (Fin a)) (i : Fin a) (j : Fin b) :
    siteSwap σ (i,j) = (j,σ j i) := rfl

noncomputable def shuffle (f : GridFun a b d) (w : Grid b a d) : ℂ :=
  ∑ σ : Fin b → Equiv.Perm (Fin a), f (w ∘ siteSwap σ)

private def reindexShuffle (ρ : Equiv.Perm (Fin b)) (τ : Fin b → Equiv.Perm (Fin a)) :
    Equiv.Perm (Fin b → Equiv.Perm (Fin a)) where
  toFun σ j := τ (ρ.symm j) * σ (ρ.symm j)
  invFun σ j := (τ j)⁻¹ * σ (ρ j)
  left_inv σ := by funext j; simp
  right_inv σ := by funext j; simp

theorem shuffle_invariant (f : GridFun a b d) (hf : f ∈ invariant a b d) :
    shuffle f ∈ invariant b a d := by
  intro u v huv
  obtain ⟨ρ,τ,hρ⟩ := pack_reindex huv
  unfold shuffle
  symm
  apply Fintype.sum_equiv (reindexShuffle ρ τ)
  intro σ
  apply invariant_iff.mp hf
  have he : v ∘ siteSwap σ =
      (u ∘ siteSwap (reindexShuffle ρ τ σ)) ∘ permGrid 1 (fun _ => ρ) := by
    funext z
    obtain ⟨i,j⟩ := z
    change v (j,σ j i) = u (ρ j,(τ (ρ.symm (ρ j)) * σ (ρ.symm (ρ j))) i)
    rw [ρ.symm_apply_apply]
    exact (hρ j (σ j i)).symm
  rw [he]
  exact pack_perm 1 (fun _ => ρ) _

noncomputable def shuffleLinear (a b d : ℕ) : GridFun a b d →ₗ[ℂ] GridFun b a d where
  toFun := shuffle
  map_add' f g := by
    funext w
    simp only [shuffle,Pi.add_apply,sum_add_distrib]
  map_smul' c f := by
    change _ = c • shuffle f
    funext w
    simp only [shuffle,Pi.smul_apply,smul_sum]

noncomputable def shuffleMap (a b d : ℕ) : invariant a b d →ₗ[ℂ] invariant b a d :=
  (shuffleLinear a b d).restrict shuffle_invariant

theorem shuffleMap_apply (f : invariant a b d) :
    (shuffleMap a b d f).val = shuffle f.val := rfl

end FixedRank.Radial.Words
