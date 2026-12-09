import Conditioned.Tilted
import Conditioned.Normalize
import Coupling.External
import Extraction.Density

/-! At unit radii the tilted character is the complete homogeneous
character of the monomial phases. Their angular displacement is bounded
by the total degree times the largest coordinate angle. -/
namespace FixedRank.Cycles
open Finset Extraction Conditioned
open Concentration (Letters)
noncomputable section
variable {d : ℕ}

def letterWave (g : ℕ) (φ : Fin (d+2) → ℝ) (v : Letters d g) : ℂ :=
  phase φ (expandLetter v)

theorem norm_letterWave (g : ℕ) (φ : Fin (d+2) → ℝ) (v : Letters d g) :
    ‖letterWave g φ v‖ = 1 :=
  phase_norm φ (expandLetter v)

theorem cChar_letterWave (a g : ℕ) (φ : Fin (d+2) → ℝ) :
    cChar (letterWave g φ) a = tiltedCharacter a g (fun _ => 1) φ := by
  unfold letterWave
  simpa [basisWeight, mon] using cChar_tilted 1 (fun _ => 1) φ a g

theorem H_one_eq_cChar (a g : ℕ) :
    (H (d := d) a g (fun _ => 1) : ℂ) =
      cChar (fun _ : Letters d g => (1 : ℂ)) a := by
  have h := (cChar_letterWave a g (0 : Fin (d+2) → ℝ)).symm
  unfold letterWave at h
  simpa only [tiltedCharacter, phase_zero, mul_one, H,
    Concentration.charSum, Complex.ofReal_sum] using h

theorem letterWave_sub_one_le (g : ℕ) (φ : Fin (d+2) → ℝ) (v : Letters d g)
    {δ : ℝ} (h : ∀ i, |φ i| ≤ δ) :
    ‖letterWave g φ v - 1‖ ≤ (g : ℝ) * δ := by
  have hm : ∑ i, (expandLetter v i : ℝ) = (g : ℝ) := by
    rw [← Nat.cast_sum, ← FixedRank.mass, expandLetter_mass]
  calc
    _ ≤ ∑ i, (expandLetter v i : ℝ) * |φ i| := by
      simpa [letterWave] using Coupling.external_phase_sub_one_le 0 φ (expandLetter v)
    _ ≤ ∑ i, (expandLetter v i : ℝ) * δ :=
      sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (h i) (Nat.cast_nonneg _))
    _ = _ := by rw [← sum_mul, hm]

end
end FixedRank.Cycles
