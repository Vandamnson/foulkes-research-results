import Layers.Exceptional

/-! The exceptional boundary permutation has images 1 and 0 at
positions 0 and 2. Two adjacent transpositions put these positions
first, so deleting them preserves the sign. -/
namespace FixedRank.Boundary
open Equiv.Perm
noncomputable section
variable {d : ℕ}

def edgePerm (ρ : Equiv.Perm (Fin (d+1))) : Equiv.Perm (Fin (d+3)) :=
  Layers.cross (decomposeFin'Symm 0 ρ) * Equiv.swap 1 2

private theorem edge_zero_ne_two (d : ℕ) : (0 : Fin (d+3)) ≠ 2 := by
  rw [← Fin.succ_one_eq_two]
  exact (Fin.succ_ne_zero _).symm

private theorem edge_one_ne_two (d : ℕ) : (1 : Fin (d+3)) ≠ 2 := by
  have hn : (0 : Fin (d+2)) ≠ 1 := by simp
  simpa only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two] using (Fin.succ_injective _).ne hn

@[simp] theorem edgePerm_zero (ρ : Equiv.Perm (Fin (d+1))) : edgePerm ρ 0 = 1 := by
  rw [edgePerm, mul_apply,
    Equiv.swap_apply_of_ne_of_ne (show (0 : Fin (d+3)) ≠ 1 by simp) (edge_zero_ne_two d),
    Layers.cross_zero, decomposeFin'Symm_zero, Fin.succ_zero_eq_one]

@[simp] theorem edgePerm_one (ρ : Equiv.Perm (Fin (d+1))) :
    edgePerm ρ 1 = (ρ 0).succ.succ := by
  rw [edgePerm, mul_apply, Equiv.swap_apply_left, ← Fin.succ_one_eq_two,
    ← Fin.succ_zero_eq_one, Layers.cross_later, decomposeFin'Symm_succ, Fin.zero_succAbove]

@[simp] theorem edgePerm_two (ρ : Equiv.Perm (Fin (d+1))) : edgePerm ρ 2 = 0 := by
  rw [edgePerm, mul_apply, Equiv.swap_apply_right, Layers.cross_one]

@[simp] theorem edgePerm_later (ρ : Equiv.Perm (Fin (d+1))) (i : Fin d) :
    edgePerm ρ i.succ.succ.succ = (ρ i.succ).succ.succ := by
  have h₁ : i.succ.succ.succ ≠ (1 : Fin (d+3)) :=
    (Fin.succ_injective _).ne (Fin.succ_ne_zero _)
  have h₂ : i.succ.succ.succ ≠ (2 : Fin (d+3)) := by
    rw [← Fin.succ_one_eq_two]
    exact (Fin.succ_injective _).ne ((Fin.succ_injective _).ne (Fin.succ_ne_zero i))
  rw [edgePerm, mul_apply, Equiv.swap_apply_of_ne_of_ne h₁ h₂, Layers.cross_later,
    decomposeFin'Symm_succ, Fin.zero_succAbove]

@[simp] theorem edgePerm_sign (ρ : Equiv.Perm (Fin (d+1))) :
    (sign (edgePerm ρ) : ℤ) = (sign ρ : ℤ) := by
  rw [edgePerm, sign_mul, sign_swap (edge_one_ne_two d), Units.val_mul, Layers.cross_sign,
    sign_decomposeFin'Symm]
  simp

theorem edgePerm_injective (d : ℕ) : Function.Injective (edgePerm (d := d)) := by
  intro ρ τ he
  apply Equiv.ext
  intro i
  cases i using Fin.cases with
  | zero =>
    have h := DFunLike.congr_fun he 1
    rw [edgePerm_one, edgePerm_one] at h
    exact Fin.succ_injective _ (Fin.succ_injective _ h)
  | succ i =>
    have h := DFunLike.congr_fun he i.succ.succ.succ
    rw [edgePerm_later, edgePerm_later] at h
    exact Fin.succ_injective _ (Fin.succ_injective _ h)

private theorem delete_zero (σ : Equiv.Perm (Fin (d+2))) (h : σ 0 = 0) :
    ∃ ρ : Equiv.Perm (Fin (d+1)), decomposeFin'Symm 0 ρ = σ := by
  obtain ⟨⟨i, ρ⟩, he⟩ := (decomposeFin' (n := d)).symm.surjective σ
  rw [decomposeFin'_symm] at he
  have hi : i = 0 := (decomposeFin'Symm_zero i ρ).symm.trans ((DFunLike.congr_fun he 0).trans h)
  subst i
  exact ⟨ρ, he⟩

theorem edgePerm_exists (σ : Equiv.Perm (Fin (d+3))) (h0 : σ 0 = 1) (h2 : σ 2 = 0) :
    ∃ ρ : Equiv.Perm (Fin (d+1)), edgePerm ρ = σ := by
  let τ := σ * Equiv.swap 1 2 * Equiv.swap 0 1
  have ht₀ : τ 0 = 0 := by
    unfold τ
    rw [mul_apply, Equiv.swap_apply_left, mul_apply, Equiv.swap_apply_left, h2]
  have ht₁ : τ 1 = 1 := by
    unfold τ
    rw [mul_apply, Equiv.swap_apply_right, mul_apply,
      Equiv.swap_apply_of_ne_of_ne (show (0 : Fin (d+3)) ≠ 1 by simp) (edge_zero_ne_two d), h0]
  obtain ⟨φ, hφ⟩ := delete_zero τ ht₀
  have hφ₀ : φ 0 = 0 := by
    rw [← hφ, ← Fin.succ_zero_eq_one, decomposeFin'Symm_succ, Fin.zero_succAbove] at ht₁
    exact Fin.succ_injective _ ht₁
  obtain ⟨ρ, hρ⟩ := delete_zero φ hφ₀
  refine ⟨ρ, ?_⟩
  rw [edgePerm, Layers.cross, hρ, hφ]
  unfold τ
  rw [mul_assoc (σ * Equiv.swap 1 2) (Equiv.swap 0 1) (Equiv.swap 0 1),
    Equiv.swap_mul_self, mul_one, mul_assoc, Equiv.swap_mul_self, mul_one]

def edgeEquiv (d : ℕ) :
    Equiv.Perm (Fin (d+1)) ≃ {σ : Equiv.Perm (Fin (d+3)) // σ 0 = 1 ∧ σ 2 = 0} :=
  Equiv.ofBijective (fun ρ => ⟨edgePerm ρ, edgePerm_zero ρ, edgePerm_two ρ⟩) (by
    constructor
    · exact fun _ _ he => edgePerm_injective d (congrArg Subtype.val he)
    · intro σ
      obtain ⟨ρ, he⟩ := edgePerm_exists σ.val σ.property.1 σ.property.2
      exact ⟨ρ, Subtype.ext he⟩)

@[simp] theorem edgeEquiv_apply (ρ : Equiv.Perm (Fin (d+1))) :
    (edgeEquiv d ρ).val = edgePerm ρ := rfl

end
end FixedRank.Boundary
