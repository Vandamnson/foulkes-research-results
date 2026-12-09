import Extraction.Torus
import Extraction.PoissonMass
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.MeasureTheory.Integral.DominatedConvergence

/-! Integer Fourier coefficients of the Poisson characteristic function. -/
namespace FixedRank.Extraction
open MeasureTheory Finset
noncomputable section

/-- The mass at an integer, extended by zero off the natural numbers. -/
def poissonAtom (r : ℝ) : ℤ → ℝ
  | .ofNat n => Real.exp (-r) * r^n / (n.factorial : ℝ)
  | .negSucc _ => 0

private def pm (r : ℝ) (n : ℕ) := Real.exp (-r) * r^n / (n.factorial : ℝ)

private def pf (r : ℝ) (k : ℤ) (n : ℕ) (θ : ℝ) : ℂ :=
  (pm r n : ℂ) * Complex.exp ((((n : ℤ)-k : ℤ) : ℂ) * Complex.I * (θ : ℂ))

def poissonWave (r : ℝ) (k : ℤ) (θ : ℝ) : ℂ :=
  Complex.exp ((r : ℂ) * (Complex.exp (Complex.I*(θ : ℂ))-1)) *
    Complex.exp (-(k : ℂ) * Complex.I * (θ : ℂ))

private theorem pf_norm (r : ℝ) (hr : 0 ≤ r) (k : ℤ) (n : ℕ) (θ : ℝ) :
    ‖pf r k n θ‖ = pm r n := by
  have he : ((((n : ℤ)-k : ℤ) : ℂ) * Complex.I * (θ : ℂ)) =
      (((((n : ℤ)-k : ℤ) : ℝ) * θ : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  have hp : 0 ≤ pm r n := by unfold pm; positivity
  rw [pf, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hp, he,
    Complex.norm_exp_ofReal_mul_I, mul_one]

private theorem pf_hasSum (r : ℝ) (k : ℤ) (θ : ℝ) :
    HasSum (fun n => pf r k n θ) (poissonWave r k θ) := by
  let z : ℂ := (r : ℂ) * Complex.exp (Complex.I * (θ : ℂ))
  let e : ℂ := Complex.exp (-(k : ℂ) * Complex.I * (θ : ℂ))
  have hs := ((NormedSpace.expSeries_div_hasSum_exp z).mul_left
    (Complex.exp (-(r : ℂ)))).mul_right e
  rw [← Complex.exp_eq_exp_ℂ] at hs
  have htot : Complex.exp (-(r : ℂ)) * Complex.exp z * e = poissonWave r k θ := by
    rw [← Complex.exp_add]
    unfold poissonWave
    congr 2
    dsimp [z]
    ring
  rw [htot] at hs
  refine hs.congr_fun fun n => ?_
  have he : Complex.exp ((n : ℂ) * (Complex.I * (θ : ℂ))) * e =
      Complex.exp ((((n : ℤ)-k : ℤ) : ℂ) * Complex.I * (θ : ℂ)) := by
    dsimp only [e]
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  simp only [pf, pm, Complex.ofReal_div, Complex.ofReal_mul, Complex.ofReal_exp,
    Complex.ofReal_neg, Complex.ofReal_pow, Complex.ofReal_natCast, z, mul_pow,
    ← Complex.exp_nat_mul, ← he]
  ring

/-- The normalized Fourier coefficient of an individual Poisson characteristic
function, including negative frequencies and zero rate. -/
theorem mean_poisson (r : ℝ) (hr : 0 ≤ r) (k : ℤ) :
    mean (fun θ : ℝ =>
      Complex.exp ((r : ℂ) * (Complex.exp (Complex.I*(θ : ℂ))-1)) *
      Complex.exp (-(k : ℂ) * Complex.I * (θ : ℂ))) = (poissonAtom r k : ℂ) := by
  have hs : Summable (pm r) := by
    change Summable (fun n : ℕ => Real.exp (-r) * r^n / (n.factorial : ℝ))
    simpa only [mul_div_assoc] using
      (NormedSpace.expSeries_div_hasSum_exp r).summable.mul_left (Real.exp (-r))
  have H : HasSum (fun n => ∫ θ : ℝ in -Real.pi..Real.pi, pf r k n θ)
      (∫ θ : ℝ in -Real.pi..Real.pi, poissonWave r k θ) := by
    apply intervalIntegral.hasSum_integral_of_dominated_convergence
      (fun n (_ : ℝ) => pm r n)
    · intro n
      exact (show Continuous (pf r k n) by unfold pf; fun_prop).aestronglyMeasurable
    · intro n
      exact ae_of_all _ fun θ _ => (pf_norm r hr k n θ).le
    · exact ae_of_all _ fun _ _ => hs
    · exact intervalIntegrable_const
    · exact ae_of_all _ fun θ _ => pf_hasSum r k θ
  have Hm : HasSum (fun n => mean (pf r k n)) (mean (poissonWave r k)) :=
    H.div_const (2 * (Real.pi : ℂ))
  have hm (n : ℕ) : mean (pf r k n) = if (n : ℤ) = k then (pm r n : ℂ) else 0 :=
    mean_mode (pm r n : ℂ) (n : ℤ) k
  change mean (poissonWave r k) = _
  rw [← Hm.tsum_eq]
  simp_rw [hm]
  cases k with
  | ofNat k =>
    rw [tsum_eq_single k]
    · simp [poissonAtom, pm]
    · intro n hn
      simp [hn]
  | negSucc k => simp [poissonAtom]


/-- The frequency in row i of the Weyl permutation sum gives the
corresponding one-variable Poisson entry, even when that frequency is negative. -/
theorem mean_poisson_entry {n : ℕ} (ω : Fin n → ℕ) (i j : Fin n) :
    mean (poissonWave (ω i) ((ω i : ℤ) + j.val - i.val)) = (poissonEntry ω i j : ℂ) := by
  rw [show mean (poissonWave (ω i) ((ω i : ℤ) + j.val - i.val)) = _ from
    mean_poisson (ω i) (Nat.cast_nonneg _) ((ω i : ℤ) + j.val - i.val)]
  by_cases h : i.val ≤ ω i + j.val
  · have he : (ω i : ℤ) + j.val - i.val = ((ω i + j.val - i.val : ℕ) : ℤ) := by omega
    rw [he, poissonEntry, ite_eq_left h]
    rfl
  · have he : (ω i : ℤ) + j.val - i.val = .negSucc (i.val - (ω i + j.val) - 1) := by omega
    rw [he, poissonEntry, ite_eq_right h]
    rfl

end
end FixedRank.Extraction
