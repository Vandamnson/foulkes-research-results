import Extraction.Torus

/-! Fourier extraction in the count variable for a finite product of
geometric series with complex weights in the open unit disk. -/
namespace FixedRank.Conditioned
open Finset
noncomputable section
variable {n : ℕ}

def wave (t : ℝ) : ℂ := Complex.exp (Complex.I * (t : ℂ))

def raw (w : Fin n → ℂ) (t : ℝ) : ℂ := ∏ i, (1 - w i * wave t)⁻¹

def atCount (w : Fin n → ℂ) (k : ℤ) : ℂ :=
  Extraction.mean (fun t => raw w t * Complex.exp (-(k : ℂ) * Complex.I * (t : ℂ)))

theorem wave_norm (t : ℝ) : ‖wave t‖ = 1 := Complex.norm_exp_I_mul_ofReal t

theorem wave_continuous : Continuous wave := by unfold wave; fun_prop

theorem wave_denom_ne {x : ℂ} (hx : ‖x‖ < 1) (t : ℝ) : 1 - x * wave t ≠ 0 := by
  intro h
  have hn : ‖x * wave t‖ < 1 := by rw [norm_mul, wave_norm, mul_one]; exact hx
  rw [← sub_eq_zero.mp h, norm_one] at hn
  exact (lt_irrefl _ hn)

theorem raw_continuous (w : Fin n → ℂ) (hw : ∀ i, ‖w i‖ < 1) : Continuous (raw w) := by
  unfold raw
  refine continuous_finsetProd univ fun i _ => ?_
  exact (continuous_const.sub (continuous_const.mul wave_continuous)).inv₀
    (fun t => wave_denom_ne (hw i) t)

theorem raw_cons (x : ℂ) (w : Fin n → ℂ) (t : ℝ) :
    raw (Fin.cons x w) t = (1 - x * wave t)⁻¹ * raw w t := by
  simp only [raw, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ]

theorem cons_lt_one (x : ℂ) (w : Fin n → ℂ) (hx : ‖x‖ < 1) (hw : ∀ i, ‖w i‖ < 1) :
    ∀ i : Fin (n+1), ‖(Fin.cons x w : Fin (n+1) → ℂ) i‖ < 1 := by
  intro i
  cases i using Fin.cases with
  | zero => exact hx
  | succ i => simpa only [Fin.cons_succ] using hw i

private def term (w : Fin n → ℂ) (k : ℤ) (t : ℝ) : ℂ :=
  raw w t * Complex.exp (-(k : ℂ) * Complex.I * (t : ℂ))

private theorem term_continuous (w : Fin n → ℂ) (hw : ∀ i, ‖w i‖ < 1) (k : ℤ) :
    Continuous (term w k) := by
  unfold term
  exact (raw_continuous w hw).mul (by fun_prop)

private theorem term_cons (x : ℂ) (w : Fin n → ℂ) (hx : ‖x‖ < 1) (k : ℤ) (t : ℝ) :
    term (Fin.cons x w) k t = term w k t + x * term (Fin.cons x w) (k-1) t := by
  have hs : Complex.exp (-((k-1 : ℤ) : ℂ) * Complex.I * (t : ℂ)) =
      wave t * Complex.exp (-(k : ℂ) * Complex.I * (t : ℂ)) := by
    rw [wave, ← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    ring
  have he : (1 - x * wave t) * raw (Fin.cons x w) t = raw w t := by
    rw [raw_cons, ← mul_assoc, mul_inv_cancel₀ (wave_denom_ne hx t), one_mul]
  unfold term
  rw [hs, ← he]
  ring

theorem atCount_cons (x : ℂ) (w : Fin n → ℂ) (hx : ‖x‖ < 1)
    (hw : ∀ i, ‖w i‖ < 1) (k : ℤ) :
    atCount (Fin.cons x w) k = atCount w k + x * atCount (Fin.cons x w) (k-1) := by
  have hf := term_continuous w hw k
  have hg : Continuous (fun t => x * term (Fin.cons x w) (k-1) t) :=
    continuous_const.mul (term_continuous _ (cons_lt_one x w hx hw) _)
  change Extraction.mean (term (Fin.cons x w) k) =
    Extraction.mean (term w k) + x * Extraction.mean (term (Fin.cons x w) (k-1))
  rw [funext (term_cons x w hx k)]
  unfold Extraction.mean
  rw [intervalIntegral.integral_add (hf.intervalIntegrable _ _) (hg.intervalIntegrable _ _),
    intervalIntegral.integral_const_mul, add_div, mul_div_assoc]

theorem atCount_empty (w : Fin 0 → ℂ) (k : ℤ) :
    atCount w k = if 0 = k then 1 else 0 := by
  simpa [atCount, raw] using Extraction.mean_mode 1 0 k

end
end FixedRank.Conditioned
