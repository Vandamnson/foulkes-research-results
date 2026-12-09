import Moments.Center
import Moments.OneStep
import Decay.Uniform

/-! The Gaussian from the exact covariance decays at least as fast as
the elementary estimate for the characteristic function. -/
namespace FixedRank.Central
open Finset Decay Moments

theorem rate_small (d : ℕ) : rate d ≤ 1/16 := by
  have hf : (1 : ℝ) ≤ factor d := by
    exact_mod_cast (show 1 ≤ factor d by unfold factor; omega)
  have hp : (1 : ℝ) ≤ (factor d : ℝ) ^ (d+1) := one_le_pow₀ hf
  have hπ : 4 / Real.pi ^ 2 ≤ 1/2 := by
    rw [div_le_iff₀ (by positivity : 0 < Real.pi ^ 2)]
    nlinarith [Real.pi_gt_three]
  unfold rate
  refine (min_le_right _ _).trans ?_
  rw [div_le_iff₀ (show 0 < 8 * (factor d : ℝ) ^ (d+1) by linarith only [hp])]
  linarith only [hp, hπ]

theorem variance_lower (d g : ℕ) : (width d g : ℝ)^2 ≤ 2 * variance (d+2) g := by
  let n := ((d+2 : ℕ) : ℝ)
  have hn : 1 ≤ n := by
    unfold n
    exact_mod_cast (show 1 ≤ d+2 by omega)
  have hw : n * (width d g : ℝ) ≤ g := by
    unfold n
    exact_mod_cast (show (d+2)*width d g ≤ g from Nat.mul_div_le g (d+2))
  have hn' : 0 < n := by linarith
  change (width d g : ℝ)^2 ≤ 2 * ((g : ℝ) * (g + n) / (n * (n+1)))
  rw [← mul_div_assoc, le_div_iff₀ (by positivity : 0 < n * (n+1))]
  calc
    _ ≤ (width d g : ℝ)^2 * (2*n^2) :=
      mul_le_mul_of_nonneg_left (by nlinarith only [hn, sq_nonneg (n-1)]) (sq_nonneg _)
    _ = 2 * (n * (width d g : ℝ))^2 := by ring
    _ ≤ 2 * (g : ℝ)^2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hw 2) (by norm_num)
    _ ≤ _ := by nlinarith only [show 0 ≤ (g : ℝ)*n by positivity]

theorem energy_lower {d : ℕ} (g : ℕ) (θ : Fin (d+1) → ℝ) :
    loss d g (radius θ) ≤ energy g (center (Fin.cons 0 θ : Fin (d+2) → ℝ)) := by
  let c := center (Fin.cons 0 θ : Fin (d+2) → ℝ)
  have hi (i : Fin (d+2)) : (c i)^2 ≤ ∑ k, (c k)^2 :=
    single_le_sum (fun k _ => sq_nonneg (c k)) (mem_univ i)
  obtain ⟨j, hj⟩ := radius_attained θ
  have he : c j.succ - c 0 = θ j := by
    simp only [c, center, Fin.cons_zero, Fin.cons_succ]
    ring
  have hr : radius θ ^ 2 ≤ 4 * ∑ i, (c i)^2 := by
    rw [hj, sq_abs, ← he]
    nlinarith only [hi j.succ, hi 0, sq_nonneg (c j.succ + c 0)]
  have hv : 0 ≤ variance (d+2) g := by unfold variance; positivity
  have h0 := radius_nonneg θ
  rw [loss, abs_of_nonneg h0]
  calc
    _ ≤ (1/16) * ((width d g : ℝ) * radius θ)^2 := by
      exact mul_le_mul (rate_small d)
        (pow_le_pow_left₀ (by positivity) (min_le_right _ _) 2) (sq_nonneg _) (by norm_num)
    _ ≤ (1/16) * ((2 * variance (d+2) g) * (4 * ∑ i, (c i)^2)) := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_left (mul_le_mul (variance_lower d g) hr
        (sq_nonneg _) (by positivity)) (by norm_num)
    _ = _ := by
      change _ = variance (d+2) g * (∑ i, (c i)^2) / 2
      ring

end FixedRank.Central
