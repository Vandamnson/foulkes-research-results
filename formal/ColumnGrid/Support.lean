import Support.Bracket

/-! A nonzero column uses every letter of its initial segment exactly
once. Its coefficient is a permutation sign, so even powers erase it. -/
namespace FixedRank.ColumnGrid
open Radial.Words Finset
noncomputable section
variable {d h : ℕ} {hh : h ≤ d+1} {w : Word (Fin h) d}

theorem wedge_perm (hh : h ≤ d+1) (σ : Equiv.Perm (Fin h)) :
    wedge (Fin.castLE hh) (Fin.castLE hh ∘ σ) = ((Equiv.Perm.sign σ : ℤ) : ℂ) := by
  simp only [wedge,Finset.sum_apply,Pi.smul_apply,smul_eq_mul]
  rw [sum_eq_single_of_mem σ (mem_univ _)]
  · simp [spike]
  · intro τ _ hne
    have hdiff : Fin.castLE hh ∘ σ ≠ Fin.castLE hh ∘ τ := by
      intro he
      apply hne
      apply Equiv.ext
      intro i
      exact Fin.castLE_injective hh (congrFun he.symm i)
    simp [spike,hdiff]

theorem wedge_support (hw : wedge (Fin.castLE hh) w ≠ 0) :
    ∃ σ : Equiv.Perm (Fin h), w = Fin.castLE hh ∘ σ := by
  by_contra hn
  apply hw
  simp only [wedge,Finset.sum_apply,Pi.smul_apply,smul_eq_mul]
  apply sum_eq_zero
  intro σ _
  have hne : w ≠ Fin.castLE hh ∘ σ := fun he => hn ⟨σ,he⟩
  simp [spike,hne]

theorem wedge_iff (hh : h ≤ d+1) (w : Word (Fin h) d) :
    wedge (Fin.castLE hh) w ≠ 0 ↔ ∃ σ : Equiv.Perm (Fin h), w = Fin.castLE hh ∘ σ := by
  refine ⟨wedge_support,?_⟩
  rintro ⟨σ,rfl⟩
  rw [wedge_perm]
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs | hs <;> simp [hs]

theorem wedge_injective (hw : wedge (Fin.castLE hh) w ≠ 0) :
    Function.Injective w := by
  obtain ⟨σ,rfl⟩ := wedge_support hw
  exact (Fin.castLE_injective hh).comp σ.injective

theorem wedge_lt (hw : wedge (Fin.castLE hh) w ≠ 0) (j : Fin h) :
    (w j).val < h := by
  obtain ⟨σ,rfl⟩ := wedge_support hw
  exact (σ j).isLt

theorem wedge_unique (hw : wedge (Fin.castLE hh) w ≠ 0) (i : Fin h) :
    ∃! j : Fin h, w j = Fin.castLE hh i := by
  have hinj := wedge_injective hw
  obtain ⟨σ,rfl⟩ := wedge_support hw
  have he : (Fin.castLE hh ∘ σ) (σ.symm i) = Fin.castLE hh i := by simp
  exact ⟨σ.symm i,he,fun j hj => hinj (hj.trans he.symm)⟩

theorem wedge_forced (hw : wedge (Fin.castLE hh) w ≠ 0) (i j : Fin h)
    (hexcl : ∀ k : Fin h, k ≠ j → w k ≠ Fin.castLE hh i) :
    w j = Fin.castLE hh i := by
  obtain ⟨k,hk,_⟩ := wedge_unique hw i
  have he : k = j := by
    by_contra hne
    exact hexcl k hne hk
  exact he ▸ hk

theorem wedge_even (hw : wedge (Fin.castLE hh) w ≠ 0) {m : ℕ} (hm : Even m) :
    wedge (Fin.castLE hh) w ^ m = 1 := by
  obtain ⟨σ,rfl⟩ := wedge_support hw
  rw [wedge_perm]
  obtain ⟨k,rfl⟩ := hm
  rw [← two_mul,pow_mul]
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs | hs <;> simp [hs]

end
end FixedRank.ColumnGrid
