import TiltMean.Calibration
import WeightedCycles.Ordinary
import Moments.Center
import TiltGaussian.Taylor

/-! Pass from calibrated coordinate means to the centered random phase
of the actual degree-g monomial alphabet. -/
namespace FixedRank.TiltGaussian
open Finset Conditioned WeightedCycles Concentration TiltGain Growth Moments
open Extraction (basisWeight expandLetter)
open Cycles (letterWave)
noncomputable section
variable {d g : ℕ}

def coord (w φ : Fin (d+2) → ℝ) : ℝ := ∑ i, w i * φ i

def residual (w φ : Fin (d+2) → ℝ) (v : Letters d g) : ℝ :=
  evaluation (cellEquiv d g v) φ - coord w φ

theorem total_mass (x : Fin (d+2) → ℝ) (g : ℕ) :
    total (@basisWeight d g x) = charSum x g := by
  simpa only [pow_one, total] using basis_power d g 1 x

theorem letter_mark (x : Fin (d+2) → ℝ) (g : ℕ) (i : Fin (d+2)) :
    (∑ v : Letters d g, basisWeight x v * (expandLetter v i : ℝ)) = marked x g i := by
  let e := (cellEquiv d g).trans (cellSymEquiv (d+2) g)
  unfold marked
  rw [← Equiv.sum_comp e]
  refine sum_congr rfl fun v _ => ?_
  have he (j : Fin (d+2)) : (e v).val.count j = expandLetter v j :=
    count_cellMultiset (cellEquiv d g v) j
  rw [mass_eq_prod_pow_count, he, mul_comm]
  congr 1
  unfold basisWeight Extraction.mon
  simp_rw [he]

theorem centered {x w : Fin (d+2) → ℝ} (φ : Fin (d+2) → ℝ)
    (hm : ∀ i, marked x g i = w i * charSum x g) :
    (∑ v : Letters d g, basisWeight x v * residual w φ v) = 0 := by
  simp only [residual, evaluation, mul_sub, sum_sub_distrib, ← sum_mul]
  change (∑ v : Letters d g, basisWeight x v *
    ∑ i, (expandLetter v i : ℝ) * φ i) - total (@basisWeight d g x) * coord w φ = 0
  rw [total_mass, coord, mul_sum, sub_eq_zero]
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  simp_rw [← mul_assoc, ← sum_mul]
  rw [letter_mark, hm]
  ring

theorem small_residual {w φ : Fin (d+2) → ℝ} (hw : ∀ i, 0 ≤ w i)
    (htot : ∑ i, w i = g) {δ : ℝ} (hφ : ∀ i, |φ i| ≤ δ) (v : Letters d g) :
    |residual w φ v| ≤ 2 * ((g:ℝ)*δ) := by
  have hc : |coord w φ| ≤ (g:ℝ) * δ := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    rw [← htot, sum_mul]
    refine sum_le_sum fun i _ => ?_
    rw [abs_mul, abs_of_nonneg (hw i)]
    exact mul_le_mul_of_nonneg_left (hφ i) (hw i)
  rw [residual, two_mul]
  exact (abs_sub _ _).trans (add_le_add (eval_abs_le _ _ hφ) hc)

theorem factor_wave (x w φ : Fin (d+2) → ℝ) (g : ℕ) :
    mean (basisWeight x) (letterWave g φ) =
      wave (coord w φ) * oscillation (@basisWeight d g x) (residual w φ) := by
  unfold oscillation mean
  rw [← mul_div_assoc, mul_sum]
  congr 1
  refine sum_congr rfl fun v _ => ?_
  have he : letterWave g φ v = wave (evaluation (cellEquiv d g v) φ) :=
    phase_evaluation (cellEquiv d g v) φ
  rw [weighted, weighted, he, mul_left_comm (wave _), residual, wave, wave, wave,
    ← Complex.exp_add, ← mul_add, ← Complex.ofReal_add, add_sub_cancel]

end
end FixedRank.TiltGaussian
