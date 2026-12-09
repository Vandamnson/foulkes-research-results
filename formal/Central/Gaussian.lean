import Conditioned.Symmetry
import Central.Powers
import Central.Lower
import Decay.Uniform

/-! A Gaussian matched to the degree-g monomial. Its oscillatory factor
is the exact mean phase. The variance is scalar on the zero-sum subspace.
We compare characteristic functions on the whole integration box. -/
namespace FixedRank.Central
open Finset Cycles Conditioned Decay Moments
noncomputable section
variable {d : ℕ}

def gaussianLetter (g : ℕ) (φ : Fin (d+2) → ℝ) : ℂ :=
  wave ((g:ℝ) * avg φ) * (Real.exp (-energy g (center φ)) : ℂ)

def gaussian (a g : ℕ) (θ : Fin (d+1) → ℝ) : ℂ :=
  gaussianLetter g (Fin.cons 0 θ) ^ a

theorem continuous_gaussian (d a g : ℕ) : Continuous (gaussian (d := d) a g) := by
  have h : Continuous (gaussianLetter (d := d) g) := by
    unfold gaussianLetter wave energy center avg
    fun_prop
  exact (h.comp continuous_anchor).pow _

theorem letter_gaussian (g : ℕ) (θ : Fin (d+1) → ℝ) :
    ‖single (letterWave g (Fin.cons 0 θ)) - gaussianLetter g (Fin.cons 0 θ)‖ ≤
      48 * (g:ℝ)^3 * radius θ ^ 3 := by
  let φ : Fin (d+2) → ℝ := Fin.cons 0 θ
  have hφ : ∀ i, |φ i| ≤ radius θ := by
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [φ, Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [φ, Fin.cons_succ] using radius_le θ j
  rw [single_center, gaussianLetter, ← mul_sub, norm_mul, wave_norm, one_mul]
  refine (single_gaussian g (by omega) (center φ) (sum_center φ) (center_le φ hφ)).trans ?_
  exact le_of_eq (by ring)

theorem independent_gaussian (a g : ℕ) (hg : d+2 ≤ g) (θ : Fin (d+1) → ℝ)
    (hθ : ∀ i, |θ i| ≤ Real.pi) :
    ‖independent a g θ - gaussian a g θ‖ ≤
      (a:ℝ) * (48 * (g:ℝ)^3 * radius θ ^ 3) * Real.exp 1 *
        Real.exp (-((a:ℝ)*loss d g (radius θ))) := by
  have hu : ‖single (letterWave g (Fin.cons 0 θ))‖ ≤ Real.exp (-loss d g (radius θ)) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    rw [add_comm (-loss d g (radius θ)), ← sub_eq_add_neg]
    obtain ⟨j,hj⟩ := radius_attained θ
    rw [hj, loss, abs_abs]
    exact letter_deficit hg θ j (hθ j)
  have hv : ‖gaussianLetter g (Fin.cons 0 θ)‖ ≤ Real.exp (-loss d g (radius θ)) := by
    rw [gaussianLetter, norm_mul, wave_norm, one_mul, Complex.norm_of_nonneg (Real.exp_pos _).le]
    exact Real.exp_le_exp.mpr (neg_le_neg (energy_lower g θ))
  have hr := radius_nonneg θ
  exact powers_error _ _ a ((loss_le d g (radius θ)).trans (by norm_num))
    (by positivity) hu hv (letter_gaussian g θ)

end
end FixedRank.Central
