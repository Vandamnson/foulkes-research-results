import Support.Bracket
import Support.Operations

/-! The fourth power of a three-column determinant survives symmetrization
because every column permutation evaluates to a sign at the standard basis. -/
namespace FixedRank.FirstStrip
open Radial Radial.Words Finset
noncomputable section

theorem fourth : 0 < coeff 3 4 (fun _ : Fin 3 => 4) := by
  have hl : IsShape 3 4 (d:=2) (fun _ => 4) := by
    refine ⟨fun _ _ _ => le_rfl,?_⟩
    simp
  let x : Fin 3 → Ix 2 → ℂ := fun i j => (1 : Matrix (Fin 3) (Fin 3) ℂ) j i
  let F := bracket (d:=2) (by decide : 3 ≤ 2+1) (id : Fin 3 → Fin 3)
  have h : Realized (colShape 2 3) (degreeAt (id : Fin 3 → Fin 3)) F :=
    realized_bracket (by decide) id
  have h1 : colShape 2 3 = (fun _ => 1) := by
    funext i
    exact ite_eq_left i.isLt
  have h2 : degreeAt (id : Fin 3 → Fin 3) = (fun _ => 1) := by
    funext i
    simp [degreeAt]
  rw [h1,h2] at h
  have h4 := (h.mul h).mul (h.mul h)
  have hs (ρ : Equiv.Perm (Fin 3)) : F (x ∘ ρ) * F (x ∘ ρ) = 1 := by
    have he : F (x ∘ ρ) = ((1 : Matrix (Fin 3) (Fin 3) ℂ).submatrix id ρ).det := rfl
    rw [he,Matrix.det_permute',Matrix.det_one,mul_one]
    rcases Int.units_eq_one_or (Equiv.Perm.sign ρ) with hp | hp <;> simp [hp]
  refine Realized.positive hl h4 x ?_
  simp only [hs,sum_const,card_univ,nsmul_eq_mul,mul_one]
  exact Nat.cast_ne_zero.mpr Fintype.card_pos.ne'

end
end FixedRank.FirstStrip
