import Walls.Bound
import Walls.Phase
import Conditioned.Symmetry
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! Pointwise control of an equal-radius block through all collisions.
The averaged shift and Weyl factor each supply a chord for every pair. -/
namespace FixedRank.Walls
open Finset Conditioned Extraction Coupling
noncomputable section
variable {n : ℕ}

def angularProduct (φ : Fin n → ℝ) : ℝ :=
  ∏ j, ∏ i ∈ univ.filter (· < j), |φ j - φ i|

theorem chord_le (s t : ℝ) : ‖wave s - wave t‖ ≤ |s-t| := by
  have h : wave s - wave t = (wave (s-t) - 1) * wave t := by
    rw [sub_mul, one_mul]
    unfold wave
    rw [← Complex.exp_add, ← mul_add, ← Complex.ofReal_add, sub_add_cancel]
  rw [h, norm_mul, wave_norm, mul_one]
  simpa only [wave, Real.norm_eq_abs] using Real.norm_exp_I_mul_ofReal_sub_one_le (x := s-t)

theorem chords_angular (φ : Fin n → ℝ) :
    chords (fun j => wave (φ j)) ≤ angularProduct φ := by
  unfold chords angularProduct
  exact prod_le_prod₀ (fun _ _ => prod_nonneg fun _ _ => norm_nonneg _)
    fun _ _ => prod_le_prod₀ (fun _ _ => norm_nonneg _) fun _ _ => chord_le _ _

theorem weyl_chords (φ : Fin n → ℝ) (u : ℝ) (hu : 0 < u) :
    ‖weylFactor (fun _ => u) φ‖ = chords (fun j => wave (φ j)) := by
  unfold weylFactor chords
  rw [norm_prod]
  refine prod_congr rfl fun j _ => ?_
  rw [norm_prod]
  refine prod_congr rfl fun i _ => ?_
  have hn : wave (φ i) ≠ 0 := Complex.exp_ne_zero _
  change ‖1 - (u : ℂ) * wave (φ j) / ((u : ℂ) * wave (φ i))‖ = _
  rw [mul_div_mul_left _ _ (Complex.ofReal_ne_zero.mpr hu.ne'), norm_sub_rev,
    div_sub_one hn, norm_div, wave_norm, div_one]

theorem correction_le (l : Fin n → ℕ) (hl : Antitone l) (φ : Fin n → ℝ) :
    ‖correction univ l φ‖ ≤ (Fintype.card (Equiv.Perm (Fin n)) : ℝ)⁻¹ *
      (gaps (wallIndex l) * angularProduct φ) := by
  rw [correction, norm_mul, norm_inv, Complex.norm_natCast, card_univ, norm_shift_sum]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  refine (alternant_le _ _ (wallIndex_strictMono l hl)
    (fun i => Complex.norm_exp_I_mul_ofReal (φ i))).trans ?_
  exact mul_le_mul_of_nonneg_left (chords_angular φ)
    (prod_nonneg fun _ _ => prod_nonneg fun _ _ => Nat.cast_nonneg _)

theorem double_wall_le (l : Fin n → ℕ) (hl : Antitone l) (φ : Fin n → ℝ)
    (u : ℝ) (hu : 0 < u) :
    ‖weylFactor (fun _ => u) φ * correction univ l φ‖ ≤
      (Fintype.card (Equiv.Perm (Fin n)) : ℝ)⁻¹ * gaps (wallIndex l) * angularProduct φ ^ 2 := by
  have hw : ‖weylFactor (fun _ => u) φ‖ ≤ angularProduct φ := by
    rw [weyl_chords φ u hu]
    exact chords_angular φ
  rw [norm_mul]
  refine (mul_le_mul hw (correction_le l hl φ) (norm_nonneg _) ((norm_nonneg _).trans hw)).trans
    (le_of_eq ?_)
  ring

end
end FixedRank.Walls
