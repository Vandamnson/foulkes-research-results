import TiltGaussian.Taylor

/-! A Fourier deficit gives a lower bound on the energy directly, without
computing the eigenvalues of the tilted covariance matrix. -/
namespace FixedRank.TiltGaussian
open Finset Conditioned WeightedCycles
noncomputable section
variable {ι : Type*} [Fintype ι] {r y : ι → ℝ}

theorem energy_bounds {B : ℝ} (hr : ∀ i, 0 ≤ r i) (hp : 0 < total r)
    (hy : ∀ i, |y i| ≤ B) :
    0 ≤ energy r y ∧ energy r y ≤ B^2 := by
  constructor
  · exact div_nonneg (sum_nonneg fun i _ => mul_nonneg (hr i) (by positivity)) hp.le
  rw [energy, div_le_iff₀ hp, mul_comm, total, sum_mul]
  refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (hr i)
  have h := pow_le_pow_left₀ (abs_nonneg _) (hy i) 2
  rw [sq_abs] at h
  linarith [sq_nonneg (y i)]

theorem energy_lower (hr : ∀ i, 0 ≤ r i) (hp : 0 < total r)
    {c : ℝ} (hc : ‖oscillation r y‖ ≤ 1 - c) : c ≤ energy r y := by
  have hc' : (∑ i, r i * Real.cos (y i)) ≤ (1-c) * total r := by
    have hh := (Complex.re_le_norm (oscillation r y)).trans hc
    have hmul := mul_le_mul_of_nonneg_right hh hp.le
    have ht := congrArg Complex.re (sum_mean hp (fun i => wave (y i)))
    have hw (v : ℝ) : (wave v).re = Real.cos v := by
      rw [wave, mul_comm, Complex.exp_ofReal_mul_I_re]
    simp only [Complex.re_sum, weighted, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, mul_zero, sub_zero, hw] at ht
    exact ht.le.trans hmul
  have hl := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (Real.one_sub_sq_div_two_le_cos (x := y i)) (hr i)
  simp only [mul_sub, mul_one, sum_sub_distrib] at hl
  rw [energy, le_div_iff₀ hp]
  unfold total at hc' ⊢
  linarith only [hl, hc']

theorem gaussian_error {B c : ℝ} (hr : ∀ i, 0 ≤ r i) (hp : 0 < total r)
    (hB : 0 ≤ B) (hy : ∀ i, |y i| ≤ B) (hcenter : ∑ i, r i * y i = 0)
    (hc : ‖oscillation r y‖ ≤ 1 - c) (a : ℕ) :
    ‖oscillation r y ^ a - (Real.exp (-((a:ℝ) * energy r y)):ℂ)‖ ≤
      (a:ℝ) * (6 * B^3) * Real.exp 1 * Real.exp (-((a:ℝ)*c)) := by
  obtain ⟨he0,he⟩ := energy_bounds hr hp hy
  have hl := energy_lower hr hp hc
  have h1 : c ≤ 1 := by linarith [norm_nonneg (oscillation r y)]
  have hu : ‖oscillation r y‖ ≤ Real.exp (-c) :=
    hc.trans (by linarith [Real.add_one_le_exp (-c)])
  have hv : ‖(Real.exp (-energy r y):ℂ)‖ ≤ Real.exp (-c) := by
    rw [Complex.norm_of_nonneg (Real.exp_pos _).le]
    exact Real.exp_le_exp.mpr (neg_le_neg hl)
  rw [← mul_neg, Real.exp_nat_mul, Complex.ofReal_pow]
  apply Central.powers_error _ _ _ h1 (by positivity) hu hv
  apply (norm_sub_le_norm_sub_add_norm_sub _ ((1 - energy r y : ℝ):ℂ) _).trans
  have ht := taylor hr hp hy hcenter
  have hg := Moments.linear_exp_error he0 hB he
  rw [← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs, abs_sub_comm]
  linarith only [ht, hg]

end
end FixedRank.TiltGaussian
