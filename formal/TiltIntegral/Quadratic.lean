import TiltIntegral.Error

/-! The Gaussian exponent is continuous and is bounded above by a
diagonal quadratic form. At the calibrated mean its phase matches the
target exponent exactly. -/
namespace FixedRank.TiltIntegral
open Finset Conditioned WeightedCycles Decay Weighted TiltGaussian
open Extraction (basisWeight phase)
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

theorem quadratic_continuous (a g : ℕ) (x w : Fin (d+2) → ℝ) :
    Continuous (fun θ => (a : ℝ) * quadratic g x w θ) := by
  have hc (i : Fin (d+2)) :
      Continuous (fun θ : Fin (d+1) → ℝ => (Fin.cons 0 θ : Fin (d+2) → ℝ) i) := by
    refine Fin.cases ?_ (fun j => ?_) i
    · simp only [Fin.cons_zero]
      exact continuous_const
    · simpa only [Fin.cons_succ] using
        (continuous_apply j : Continuous (fun θ : Fin (d+1) → ℝ => θ j))
  have hr (v : Letters d g) : Continuous (fun θ : Fin (d+1) → ℝ =>
      residual w (Fin.cons 0 θ) v) := by
    unfold TiltGaussian.residual Moments.evaluation coord
    apply Continuous.sub
    · exact continuous_finsetSum _ fun i _ => continuous_const.mul (hc i)
    · exact continuous_finsetSum _ fun i _ => continuous_const.mul (hc i)
  unfold quadratic energy
  refine continuous_const.mul ?_
  apply Continuous.div_const
  refine continuous_finsetSum _ fun v _ => continuous_const.mul ?_
  exact ((hr v).pow 2).div_const 2

theorem quadratic_le {x w : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (h : Regular a g x c K) (hw : Calibrated g x w) (θ : Fin (d+1) → ℝ) :
    (a : ℝ) * quadratic g x w θ ≤
      ∑ i, ((2 * (factor d : ℝ) * scale d a g) * θ i)^2 := by
  let r := @basisWeight d g x
  let v₀ : Letters d g := ⟨fun _ => 0, by simp⟩
  let _ : Nonempty (Letters d g) := ⟨v₀⟩
  have hr : ∀ v, 0 ≤ r v := fun v => hc.le.trans (h.weights v).1
  have hp : 0 < total r := sum_pos (fun v _ => hc.trans_le (h.weights v).1) univ_nonempty
  have hφ (i : Fin (d+2)) : |(Fin.cons 0 θ : Fin (d+2) → ℝ) i| ≤ radius θ := by
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [Fin.cons_succ] using radius_le θ j
  have he := (energy_bounds hr hp (small_residual hw.nonneg hw.sum hφ)).2
  have hg : (g : ℝ) ≤ (factor d : ℝ) * (width d g : ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover h.degree)
  have ht := radius_nonneg θ
  obtain ⟨j, hj⟩ := radius_attained θ
  calc
    _ ≤ (a : ℝ) * (2 * ((g : ℝ) * radius θ))^2 :=
      mul_le_mul_of_nonneg_left he (Nat.cast_nonneg _)
    _ ≤ (a : ℝ) * (2 * (((factor d : ℝ) * (width d g : ℝ)) * radius θ))^2 := by
      gcongr
    _ = ((2 * (factor d : ℝ) * scale d a g) * θ j)^2 := by
      rw [hj, scale]
      simp only [mul_pow, sq_abs, Real.sq_sqrt (Nat.cast_nonneg a)]
      ring
    _ ≤ _ := single_le_sum (fun i _ => sq_nonneg ((2 * (factor d : ℝ) * scale d a g) * θ i))
      (mem_univ j)

theorem wave_coord_pow {w : Fin (d+2) → ℝ} {l : Shape (d+1)}
    (hl : ∀ i, (a : ℝ) * w i = (l i : ℝ)) (θ : Fin (d+1) → ℝ) :
    wave (coord w (Fin.cons 0 θ))^a = phase (Fin.cons 0 θ) l := by
  let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
  have hs : (a : ℝ) * coord w φ = ∑ i, (l i : ℝ) * φ i := by
    rw [coord, mul_sum]
    exact sum_congr rfl fun i _ => by rw [← mul_assoc, hl]
  have hz : (a : ℂ) * (Complex.I * (coord w φ : ℂ)) =
      Complex.I * (((a : ℝ) * coord w φ : ℝ) : ℂ) := by
    rw [Complex.ofReal_mul, Complex.ofReal_natCast, mul_left_comm]
  change wave (coord w φ)^a = phase φ l
  rw [wave, ← Complex.exp_nat_mul, hz, hs, Complex.ofReal_sum, mul_sum,
    Complex.exp_sum, phase]
  refine prod_congr rfl fun i _ => ?_
  rw [← Complex.exp_nat_mul, Complex.ofReal_mul, Complex.ofReal_natCast]
  apply congrArg Complex.exp
  ring

end
end FixedRank.TiltIntegral
