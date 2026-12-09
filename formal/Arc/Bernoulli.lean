import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Tactic.Ring

/-! Bounds for a Bernoulli characteristic function and its finite products. -/
namespace FixedRank.Arc

theorem bernoulli_sq {p : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) (x : ℝ) :
    ‖(1 - (p : ℂ)) + (p : ℂ) * Complex.exp ((x : ℂ) * Complex.I)‖ ^ 2 =
      1 - 2 * (p * (1 - p) * (1 - Real.cos x)) := by
  have h : (1 : ℂ) - (p : ℂ) = ((1 - p : ℝ) : ℂ) := by simp
  rw [h, Complex.sq_norm, Complex.normSq_add, Complex.normSq_eq_norm_sq,
    Complex.normSq_eq_norm_sq, Complex.norm_of_nonneg (sub_nonneg.mpr hp'),
    Complex.norm_mul, Complex.norm_of_nonneg hp, Complex.norm_exp_ofReal_mul_I]
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero,
    Complex.conj_re, Complex.exp_ofReal_mul_I_re]
  ring

theorem bernoulli_bound {p : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) (x : ℝ) :
    ‖(1 - (p : ℂ)) + (p : ℂ) * Complex.exp ((x : ℂ) * Complex.I)‖ ≤
      Real.exp (-(p * (1 - p) * (1 - Real.cos x))) := by
  apply (sq_le_sq₀ (norm_nonneg _) (Real.exp_pos _).le).mp
  rw [bernoulli_sq hp hp', pow_two, ← Real.exp_add]
  refine le_trans ?_ (Real.add_one_le_exp _)
  exact le_of_eq (by ring)

theorem product_bound {ι : Type*} (s : Finset ι) (p f : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1) :
    ‖∏ i ∈ s, ((1 - (p i : ℂ)) + (p i : ℂ) * Complex.exp ((f i : ℂ) * Complex.I))‖ ≤
      Real.exp (-(∑ i ∈ s, p i * (1 - p i) * (1 - Real.cos (f i)))) := by
  rw [Complex.norm_prod, ← Finset.sum_neg_distrib, Real.exp_sum]
  exact Finset.prod_le_prod₀ (fun _ _ => norm_nonneg _)
    (fun i hi => bernoulli_bound (hp i hi).1 (hp i hi).2 (f i))

end FixedRank.Arc
