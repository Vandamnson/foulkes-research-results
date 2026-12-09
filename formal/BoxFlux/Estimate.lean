import Conditioned.Recurrence
import BoxFlux.Calculus
import BoxFlux.Path
import Coupling.WeylIntegral

/-! The Fourier transform of a quadratic Gaussian on the actual box.
The formula uses a direction h dual to the frequency, with no change
of coordinates or integral over an infinite domain. -/
namespace FixedRank.BoxFlux
open Finset Extraction
noncomputable section
variable {r : ℕ}

theorem transfer (E K : (Fin r → ℝ) → ℝ) (D : Fin r → (Fin r → ℝ) → ℝ)
    (k h : Fin r → ℝ) {κ M : ℝ} (hκ : 0 ≤ κ) (hM : 0 ≤ M)
    (hE : Continuous E) (hK : Continuous K) (hD : ∀ i, Continuous (D i))
    (he : ∀ i θ t, HasDerivAt (fun u => E (Function.update θ i u)) (D i (Function.update θ i t)) t)
    (hk : ∀ i θ t, HasDerivAt (fun u => K (Function.update θ i u)) (k i) t)
    (hκ' : ∑ i, h i * k i = κ) (hd : ∀ θ, ∑ i, h i * D i θ = K θ)
    (hb : ∀ i θ, (∀ j, |θ j| ≤ Real.pi) → |θ i| = Real.pi → Real.exp (-E θ) ≤ M) :
    ‖average r (path E K κ 1) - average r (path E K κ 0)‖ ≤ (∑ i, |h i|) * M := by
  have hp : Continuous (Function.uncurry (path E K κ)) := by
    unfold Function.uncurry path
    fun_prop
  have ht : Continuous (Function.uncurry (timeDeriv E K κ)) := by
    unfold Function.uncurry timeDeriv path
    fun_prop
  apply line _ _ hp ht (time_deriv E K κ)
  intro u hu
  have hpu : Continuous (path E K κ u) :=
    hp.comp (show Continuous (fun θ : Fin r → ℝ => (u, θ)) from continuous_const.prodMk continuous_id)
  let G := spaceDeriv E K D k κ u
  have hg (i : Fin r) : Continuous (G i) := by
    unfold G spaceDeriv
    exact hpu.mul ((Complex.continuous_ofReal.comp (hD i)).neg.add continuous_const)
  let F := fun (i : Fin r) θ => (-Complex.I * (h i:ℂ)) * G i θ
  have heq : timeDeriv E K κ u = fun θ => ∑ i, F i θ :=
    funext fun θ => flux_identity E K D k h κ u θ hκ' (hd θ)
  rw [heq, Coupling.average_finsetSum univ F (fun i => continuous_const.mul (hg i)), sum_mul]
  apply (norm_sum_le _ _).trans
  refine sum_le_sum fun i _ => ?_
  have hv : ‖average r (G i)‖ ≤ M := by
    apply average_deriv_le i _ _ hpu (hg i)
      (fun θ t => space_deriv E K D k κ u i θ t (he i θ t) (hk i θ t)) hM
    exact fun θ hθ hi => (path_norm E K hκ hu θ).trans (hb i θ hθ hi)
  unfold F
  rw [average_const_mul, norm_mul, norm_mul, norm_neg, Complex.norm_I, one_mul,
    Complex.norm_real, Real.norm_eq_abs]
  exact mul_le_mul_of_nonneg_left hv (abs_nonneg _)

theorem endpoints (E K : (Fin r → ℝ) → ℝ) (κ : ℝ) :
    average r (path E K κ 1) - average r (path E K κ 0) =
      average r (fun θ => (Real.exp (-E θ) : ℂ) * Conditioned.wave (K θ)) -
      (Real.exp (-κ/2) : ℂ) * average r (fun θ => (Real.exp (-E θ) : ℂ)) := by
  have h₁ : path E K κ 1 = fun θ => (Real.exp (-E θ) : ℂ) * Conditioned.wave (K θ) := by
    funext θ
    simp only [path, one_pow, sub_self, zero_mul, zero_div, add_zero, one_mul, Complex.exp_add,
      Complex.ofReal_exp, Conditioned.wave]
  have h₀ : path E K κ 0 = fun θ => (Real.exp (-κ/2) : ℂ) * (Real.exp (-E θ) : ℂ) := by
    funext θ
    rw [path, Complex.ofReal_exp, Complex.ofReal_exp, ← Complex.exp_add]
    congr 1
    push_cast
    ring
  rw [h₁,h₀,average_const_mul]

end
end FixedRank.BoxFlux
