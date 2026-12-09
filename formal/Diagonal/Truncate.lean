import Mathlib.Analysis.Real.Pi.Bounds
import Diagonal.Tail
import Diagonal.Scalar
import Extraction.AverageBounds

/-! Normalized, shifted Gaussian tail bound for the torus average of a single atom. -/

namespace FixedRank.Diagonal

open MeasureTheory Extraction

noncomputable section

def full (t u : ℝ) : ℂ :=
  (mass t : ℂ) * (Real.exp (-(u^2) / (2*t)) : ℂ)

def err (t b : ℝ) : ℝ :=
  Real.exp (-(t/4)*b^2) * Real.sqrt (Real.pi / (t/4)) / (2 * Real.pi)

def part (t u s : ℝ) : ℂ :=
  mean (fun x => atom t u (x + s))

theorem part_bound {t b : ℝ} (ht : 0 < t) (hb : 0 ≤ b) (u s : ℝ)
    (hs : |s| ≤ Real.pi - b) :
    ‖part t u s - full t u‖ ≤ err t b := by
  obtain ⟨hs1, hs2⟩ := abs_le.mp hs
  have hL : -Real.pi + s ≤ -b := by linarith
  have hR : b ≤ Real.pi + s := by linarith
  have key := tail_bound ht hb hL hR (atom t u) (atom_integrable ht u)
    (fun x => (atom_norm t u x).le)
  have hp : part t u s =
      (∫ x in (-Real.pi + s)..(Real.pi + s), atom t u x) / (2 * (Real.pi : ℂ)) := by
    show (∫ x in -Real.pi..Real.pi, atom t u (x + s)) / (2 * (Real.pi : ℂ)) = _
    rw [intervalIntegral.integral_comp_add_right (atom t u) s]
  have h2 : ‖(2 * (Real.pi : ℂ))‖ = 2 * Real.pi := by
    rw [show (2 * (Real.pi : ℂ)) = ((2 * Real.pi : ℝ) : ℂ) by
      rw [Complex.ofReal_mul, Complex.ofReal_ofNat]]
    exact Complex.norm_of_nonneg (by positivity)
  have h2pi : (0 : ℝ) < 2 * Real.pi := by positivity
  rw [hp, full, ← atom_integral ht u, ← sub_div, norm_div, h2, err]
  exact div_le_div_of_nonneg_right key h2pi.le

theorem part_norm {t : ℝ} (ht : 0 < t) (u s : ℝ) : ‖part t u s‖ ≤ 1 := by
  refine mean_norm_le (fun x => atom t u (x + s)) (fun x => ?_)
  show ‖atom t u (x + s)‖ ≤ 1
  rw [atom_norm, Real.exp_le_one_iff]
  have h := mul_nonneg (div_nonneg ht.le zero_le_two) (sq_nonneg (x + s))
  nlinarith

theorem mass_le_one {t : ℝ} (ht : 1 ≤ t) : mass t ≤ 1 := by
  have hpi : 3 < Real.pi := Real.pi_gt_three
  have hpos : 0 < Real.pi := Real.pi_pos
  have h1 : Real.pi / (t / 2) ≤ (2 * Real.pi) ^ 2 := by
    rw [div_le_iff₀ (by linarith)]
    have h3 : 0 ≤ Real.pi * (Real.pi * t - Real.pi) := mul_nonneg hpos.le (by nlinarith)
    have h4 : 3 * Real.pi < Real.pi * Real.pi := by nlinarith
    nlinarith
  unfold mass
  rw [div_le_iff₀ (by positivity), one_mul]
  calc Real.sqrt (Real.pi / (t / 2)) ≤ Real.sqrt ((2 * Real.pi) ^ 2) := Real.sqrt_le_sqrt h1
    _ = 2 * Real.pi := Real.sqrt_sq (by positivity)

theorem full_norm {t : ℝ} (ht : 1 ≤ t) (u : ℝ) : ‖full t u‖ ≤ 1 := by
  have htp : 0 < t := by linarith
  have hm := mass_pos htp
  have hm1 := mass_le_one ht
  have he : Real.exp (-(u^2) / (2*t)) ≤ 1 := by
    rw [Real.exp_le_one_iff, neg_div, neg_nonpos]
    exact div_nonneg (sq_nonneg u) (by linarith)
  have he0 := Real.exp_pos (-(u^2) / (2*t))
  rw [full, norm_mul, Complex.norm_of_nonneg hm.le, Complex.norm_of_nonneg he0.le]
  nlinarith

theorem continuous_part (t u : ℝ) : Continuous (part t u) := by
  have h : Continuous (Function.uncurry (fun (s x : ℝ) => atom t u (x + s))) := by
    show Continuous (fun p : ℝ × ℝ => atom t u (p.2 + p.1))
    exact (atom_continuous t u).comp
      (by fun_prop : Continuous (fun p : ℝ × ℝ => p.2 + p.1))
  exact (intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (μ := MeasureTheory.volume) h (-Real.pi) Real.pi).div_const _

end

end FixedRank.Diagonal

