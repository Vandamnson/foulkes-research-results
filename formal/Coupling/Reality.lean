import RareCells.Reweight
import Extraction.Factor
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-! Rare Fourier atoms are real before perturbation. If an integrand is
conjugated by reflecting the angles, its normalized iterated average is real.
Applied to the unperturbed phases, every mixed atom is real. The complex
signed sum is then the real signed sum. -/
namespace FixedRank.Coupling
open Finset MeasureTheory FixedRank.Extraction
open scoped ComplexConjugate
noncomputable section
variable {ι : Type*} {n : ℕ}

/-! ### Generic reflection symmetry of the iterated average -/

theorem conj_intervalIntegral_comm (f : ℝ → ℂ) (a b : ℝ) :
    conj (∫ x in a..b, f x) = ∫ x in a..b, conj (f x) := by
  simp only [intervalIntegral, map_sub, integral_conj]

theorem conj_mean_comm (F : ℝ → ℂ) : conj (mean F) = mean (fun x => conj (F x)) := by
  simp only [mean]
  rw [map_div₀, conj_intervalIntegral_comm, map_mul, map_ofNat, Complex.conj_ofReal]

theorem mean_comp_neg (F : ℝ → ℂ) : mean (fun x => F (-x)) = mean F := by
  simp only [mean]
  rw [intervalIntegral.integral_comp_neg F, neg_neg]

theorem neg_fin_cons {r : ℕ} (x : ℝ) (θ : Fin r → ℝ) :
    -(Fin.cons x θ : Fin (r+1) → ℝ) = Fin.cons (-x) (-θ) := by
  funext i
  induction i using Fin.cases <;> simp

theorem conj_average_comm : ∀ (r : ℕ) (F : (Fin r → ℝ) → ℂ),
    conj (average r F) = average r (fun θ => conj (F θ))
  | 0, _ => rfl
  | r+1, F => by
    change conj (average r (fun θ => mean (fun x => F (Fin.cons x θ)))) =
      average r (fun θ => mean (fun x => conj (F (Fin.cons x θ))))
    rw [conj_average_comm r]
    exact congrArg (average r) (funext fun θ => conj_mean_comm (fun x => F (Fin.cons x θ)))

theorem average_comp_neg : ∀ (r : ℕ) (F : (Fin r → ℝ) → ℂ),
    average r (fun θ => F (-θ)) = average r F
  | 0, F => by
    show F (-Fin.elim0) = F Fin.elim0
    exact congrArg F (Subsingleton.elim _ _)
  | r+1, F => by
    change average r (fun θ => mean (fun x => F (-(Fin.cons x θ)))) =
      average r (fun θ => mean (fun x => F (Fin.cons x θ)))
    simp_rw [neg_fin_cons]
    exact (congrArg (average r) (funext fun θ =>
      mean_comp_neg (fun x => F (Fin.cons x (-θ))))).trans
      (average_comp_neg r (fun θ => mean (fun x => F (Fin.cons x θ))))

/-- An integrand conjugated by reflection of the angles has a real average. -/
theorem conj_average_of_reflect {r : ℕ} (F : (Fin r → ℝ) → ℂ)
    (hF : ∀ θ, F (-θ) = conj (F θ)) : conj (average r F) = average r F := by
  rw [conj_average_comm]
  exact (congrArg (average r) (funext fun θ => (hF θ).symm)).trans (average_comp_neg r F)

theorem average_im_of_reflect {r : ℕ} (F : (Fin r → ℝ) → ℂ)
    (hF : ∀ θ, F (-θ) = conj (F θ)) : (average r F).im = 0 := by
  have h := congrArg Complex.im (conj_average_of_reflect F hF)
  rw [Complex.conj_im] at h
  linarith

theorem ofReal_re_of_conj_eq_self {z : ℂ} (h : conj z = z) : ((z.re : ℝ) : ℂ) = z := by
  apply Complex.ext
  · exact Complex.ofReal_re _
  · have h' := congrArg Complex.im h
    rw [Complex.conj_im] at h'
    rw [Complex.ofReal_im]
    linarith

/-! ### Reflection of the concrete factors -/

theorem conj_exp_I_mul (t : ℝ) :
    conj (Complex.exp (Complex.I * (t : ℂ))) = Complex.exp (Complex.I * ((-t : ℝ) : ℂ)) := by
  rw [← Complex.exp_conj, map_mul, Complex.conj_I, Complex.conj_ofReal, Complex.ofReal_neg,
    neg_mul, mul_neg]

theorem phase_neg_eq_conj {r : ℕ} (θ : Fin r → ℝ) (p : Fin r → ℕ) :
    phase (-θ) p = conj (phase θ p) := by
  simp only [phase, map_prod, map_pow, conj_exp_I_mul, Pi.neg_apply]

theorem rarePhi_conj_comm (m : ℝ) (z : ℂ) : rarePhi m (conj z) = conj (rarePhi m z) := by
  simp only [rarePhi, rareU, map_div₀, map_one, map_sub, map_mul, Complex.conj_ofReal]

theorem shiftMode_neg_eq_conj (k : Fin n → ℤ) (θ : Fin n → ℝ) :
    shiftMode k (-θ) = conj (shiftMode k θ) := by
  simp only [shiftMode, map_prod, ← Complex.exp_conj]
  refine Finset.prod_congr rfl fun j _ => ?_
  congr 1
  simp only [Pi.neg_apply, Complex.ofReal_neg, map_mul, map_neg, Complex.conj_I, map_intCast,
    Complex.conj_ofReal]
  ring

theorem mixedGeom_phase_neg_eq_conj (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (θ : Fin n → ℝ) :
    mixedGeom S m (fun i φ => phase φ (b i)) (-θ) =
      conj (mixedGeom S m (fun i φ => phase φ (b i)) θ) := by
  simp only [mixedGeom, map_prod, phase_neg_eq_conj, rarePhi_conj_comm]

/-! ### Unperturbed mixed atoms are real -/

theorem mixedAtom_phase_conj (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (k : Fin n → ℤ) :
    conj (mixedAtom S m (fun i φ => phase φ (b i)) k) =
      mixedAtom S m (fun i φ => phase φ (b i)) k :=
  conj_average_of_reflect _ fun θ => by
    simp only [mixedGeom_phase_neg_eq_conj, shiftMode_neg_eq_conj, map_mul]

theorem mixedAtom_phase_im (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (k : Fin n → ℤ) :
    (mixedAtom S m (fun i φ => phase φ (b i)) k).im = 0 := by
  have h := congrArg Complex.im (mixedAtom_phase_conj S m b k)
  rw [Complex.conj_im] at h
  linarith

theorem mixedAtom_phase_ofReal_re (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (k : Fin n → ℤ) :
    (((mixedAtom S m (fun i φ => phase φ (b i)) k).re : ℝ) : ℂ) =
      mixedAtom S m (fun i φ => phase φ (b i)) k :=
  ofReal_re_of_conj_eq_self (mixedAtom_phase_conj S m b k)

/-- With no external angles, the complex signed sum is the real signed sum. -/
theorem mixedSigned_phase_complex (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (ω : Fin n → ℕ) :
    ∑ σ, (rowWeight ω σ : ℂ) * mixedAtom S m (fun i φ => phase φ (b i)) (shiftedIndex ω σ) =
      ((mixedSigned S m (fun i φ => phase φ (b i)) ω : ℝ) : ℂ) := by
  simp only [mixedSigned, Complex.ofReal_sum, Complex.ofReal_mul, mixedAtom_phase_ofReal_re]

theorem actualSigned_phase_complex (S : Finset ι) (m : ι → ℝ) (b : ι → Fin n → ℕ)
    (ω : Fin n → ℕ) (r : Fin n → ℝ) :
    ∑ σ, (weylRadius r σ : ℂ) * mixedAtom S m (fun i φ => phase φ (b i)) (shiftedIndex ω σ) =
      ((actualSigned S m (fun i φ => phase φ (b i)) ω r : ℝ) : ℂ) := by
  simp only [actualSigned, Complex.ofReal_sum, Complex.ofReal_mul, mixedAtom_phase_ofReal_re]

end
end FixedRank.Coupling

