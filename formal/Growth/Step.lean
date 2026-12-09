import Growth.Compare
import Growth.Alphabet
import Decay.Scale

/-! Changing the inner degree adds letters to the alphabet. Changing
the outer degree increases the size of a multiset over a fixed alphabet.
These operations have different costs for nearby large degrees. -/
namespace FixedRank.Growth
open Extraction Cycles Concentration Decay
noncomputable section
variable {d a g A : ℕ}

def dim (d a g : ℕ) : ℝ := H a g (fun _ : Fin (d+2) => 1)

theorem dim_eq (d a g : ℕ) : dim d a g = volume (Letters d g) a := H_volume _ _ _

theorem dim_nonneg (d a g : ℕ) : 0 ≤ dim d a g := by
  rw [dim_eq]
  exact volume_nonneg _ _

theorem dim_pos (d a g : ℕ) : 0 < dim d a g := by
  rw [dim_eq]
  let _ : Nonempty (Letters d g) := ⟨⟨fun _ => 0, by simp⟩⟩
  exact volume_pos _ _

theorem alphabet_succ (d g : ℕ) :
    (Fintype.card (Letters d (g+1)) : ℝ) =
      (1 + ((d:ℝ)+1)/((g:ℝ)+1)) * (Fintype.card (Letters d g) : ℝ) := by
  rw [letters_volume, letters_volume]
  apply mul_left_cancel₀ (by positivity : (g:ℝ)+1 ≠ 0)
  rw [volume_succ, Fintype.card_fin, ← mul_assoc]
  congr 1
  push_cast
  field_simp
  ring

theorem inner_step (d : ℕ) (hag : a ≤ g) :
    dim d a (g+1) ≤ Real.exp ((d:ℝ)+1) * dim d a g := by
  rw [dim_eq, dim_eq]
  apply (volume_exponential (by positivity) (alphabet_succ d g).le a).trans
  apply mul_le_mul_of_nonneg_right _ (volume_nonneg _ _)
  apply Real.exp_le_exp.mpr
  rw [← mul_div_assoc, div_le_iff₀ (by positivity), mul_comm (a:ℝ)]
  exact mul_le_mul_of_nonneg_left ((Nat.cast_le.mpr hag).trans (le_add_of_nonneg_right zero_le_one))
    (by positivity)

theorem outer_step (hd : 1 ≤ d) (ha : d+2 ≤ a) (hg : g+1 ≤ A*a) :
    (a:ℝ) * dim d g a ≤ ((A:ℝ) * (factor d : ℝ)^2) * dim d (g+1) a := by
  have hc : (a:ℝ)^2 ≤ (factor d : ℝ)^2 * Fintype.card (Letters d a) := by
    have h : a ≤ factor d * width d a := (Nat.le_succ _).trans (width_cover ha)
    have hi := (Nat.pow_le_pow_left h 2).trans (by
      rw [mul_pow]
      exact Nat.mul_le_mul_left _ (letters_quadratic hd ha) :
        (factor d * width d a)^2 ≤ (factor d)^2 * Fintype.card (Letters d a))
    exact_mod_cast hi
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hg' : (g:ℝ)+1 ≤ (A:ℝ)*a := by exact_mod_cast hg
  rw [dim_eq, dim_eq]
  apply le_of_mul_le_mul_left _ ha0
  calc
    _ = (a:ℝ)^2 * volume (Letters d a) g := by ring
    _ ≤ ((factor d:ℝ)^2 * Fintype.card (Letters d a)) * volume (Letters d a) g :=
      mul_le_mul_of_nonneg_right hc (volume_nonneg _ _)
    _ ≤ (factor d:ℝ)^2 * (((g:ℝ)+1) * volume (Letters d a) (g+1)) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (volume_lower _ _) (sq_nonneg _)
    _ ≤ (factor d:ℝ)^2 * (((A:ℝ)*a) * volume (Letters d a) (g+1)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hg' (volume_nonneg _ _)) (sq_nonneg _)
    _ = _ := by ring

end
end FixedRank.Growth
