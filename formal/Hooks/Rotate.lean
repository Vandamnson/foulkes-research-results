import FixedRank.TailAlt

/-! Splitting the alternating sum according to which of its first two
positions carries the value zero. This includes permutations of two letters. -/
namespace FixedRank.Hooks
open Equiv.Perm Finset
noncomputable section
variable {d : ℕ}

def cross (ρ : Equiv.Perm (Fin (d+1))) : Equiv.Perm (Fin (d+2)) :=
  decomposeFin'Symm 0 ρ * Equiv.swap 0 1

theorem cross_zero (ρ : Equiv.Perm (Fin (d+1))) : cross ρ 0 = (ρ 0).succ := by
  rw [cross,mul_apply,Equiv.swap_apply_left,← Fin.succ_zero_eq_one,
    decomposeFin'Symm_succ,Fin.zero_succAbove]

theorem cross_one (ρ : Equiv.Perm (Fin (d+1))) : cross ρ 1 = 0 := by
  rw [cross,mul_apply,Equiv.swap_apply_right,decomposeFin'Symm_zero]

theorem cross_later (ρ : Equiv.Perm (Fin (d+1))) (i : Fin d) :
    cross ρ i.succ.succ = (ρ i.succ).succ := by
  have hn : i.succ.succ ≠ (1 : Fin (d+2)) := (Fin.succ_injective _).ne (Fin.succ_ne_zero i)
  rw [cross,mul_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _) hn,
    decomposeFin'Symm_succ,Fin.zero_succAbove]

theorem cross_sign (ρ : Equiv.Perm (Fin (d+1))) :
    (sign (cross ρ) : ℤ) = -(sign ρ : ℤ) := by
  rw [cross,sign_mul,sign_swap (by simp),sign_decomposeFin'Symm]
  simp

private theorem restrict_zero (g : Equiv.Perm (Fin (d+2)) → ℤ) :
    (∑ σ : Equiv.Perm (Fin (d+2)), if σ 0 = 0 then g σ else 0) =
      ∑ ρ : Equiv.Perm (Fin (d+1)), g (decomposeFin'Symm 0 ρ) := by
  rw [← Equiv.sum_comp (decomposeFin' (n := d)).symm,
    Fintype.sum_prod_type, sum_eq_single_of_mem 0 (mem_univ _)]
  · simp only [decomposeFin'_symm,decomposeFin'Symm_zero,ite_true]
  · intro i _ hi
    apply sum_eq_zero
    intro ρ _
    rw [decomposeFin'_symm,decomposeFin'Symm_zero]
    exact ite_eq_right hi

theorem rotate (f : Equiv.Perm (Fin (d+2)) → ℤ)
    (hf : ∀ σ, σ 0 ≠ 0 → σ 1 ≠ 0 → f σ = 0) :
    (∑ σ : Equiv.Perm (Fin (d+2)), (sign σ : ℤ) * f σ) =
      (∑ ρ : Equiv.Perm (Fin (d+1)), (sign ρ : ℤ) * f (decomposeFin'Symm 0 ρ)) -
      ∑ ρ : Equiv.Perm (Fin (d+1)), (sign ρ : ℤ) * f (cross ρ) := by
  let g (σ : Equiv.Perm (Fin (d+2))) := (sign σ : ℤ) * f σ
  have hsplit : (∑ σ, g σ) = (∑ σ : Equiv.Perm (Fin (d+2)), if σ 0 = 0 then g σ else 0) +
      ∑ σ : Equiv.Perm (Fin (d+2)), if σ 1 = 0 then g σ else 0 := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun σ _ => ?_
    by_cases h0 : σ 0 = 0
    · have h1 : σ 1 ≠ 0 := fun h => (show (1 : Fin (d+2)) ≠ 0 by simp)
        (σ.injective (h.trans h0.symm))
      rw [ite_eq_left h0, ite_eq_right h1, add_zero]
    · rw [ite_eq_right h0, zero_add]
      by_cases h1 : σ 1 = 0
      · rw [ite_eq_left h1]
      · rw [ite_eq_right h1]
        exact mul_eq_zero_of_right _ (hf σ h0 h1)
  have hone : (∑ σ : Equiv.Perm (Fin (d+2)), if σ 1 = 0 then g σ else 0) =
      ∑ ρ : Equiv.Perm (Fin (d+1)), g (cross ρ) := by
    rw [← Equiv.sum_comp (Equiv.mulRight (Equiv.swap (0 : Fin (d+2)) 1))]
    simp only [Equiv.coe_mulRight, mul_apply, Equiv.swap_apply_right]
    exact restrict_zero (fun σ => g (σ * Equiv.swap 0 1))
  change (∑ σ, g σ) = _
  rw [hsplit, restrict_zero, hone, sub_eq_add_neg, ← sum_neg_distrib]
  simp only [g, cross_sign, sign_decomposeFin'Symm, Fin.val_zero, pow_zero,
    one_mul, neg_mul]

theorem rotate_of_lower (f : Equiv.Perm (Fin (d+2)) → ℤ)
    (hf : ∀ σ, f σ ≠ 0 → ∀ i : Fin d, i.succ.val ≤ (σ i.succ.succ).val) :
    (∑ σ : Equiv.Perm (Fin (d+2)), (sign σ : ℤ) * f σ) =
      (∑ ρ : Equiv.Perm (Fin (d+1)), (sign ρ : ℤ) * f (decomposeFin'Symm 0 ρ)) -
      ∑ ρ : Equiv.Perm (Fin (d+1)), (sign ρ : ℤ) * f (cross ρ) := by
  apply rotate
  intro σ h0 h1
  by_contra hn
  obtain ⟨i,hi⟩ := σ.surjective 0
  cases i using Fin.cases with
  | zero => exact h0 hi
  | succ i =>
    cases i using Fin.cases with
    | zero => exact h1 hi
    | succ i =>
      have := hf σ hn i
      rw [hi,Fin.val_zero,Fin.val_succ] at this
      omega

end
end FixedRank.Hooks
