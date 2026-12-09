import Moments.Quadratic
import Moments.Taylor
import Cycles.Mean

/-! Compare a single centered monomial to its matching Gaussian.
All constants here are absolute and the estimate is global in the angles. -/
namespace FixedRank.Moments
open Finset Saddle Conditioned Cycles
noncomputable section
variable {n : ℕ}

def energy (g : ℕ) (φ : Fin n → ℝ) : ℝ := variance n g * (∑ i, (φ i)^2) / 2

theorem energy_nonneg (g : ℕ) (φ : Fin n → ℝ) : 0 ≤ energy g φ := by
  unfold energy variance
  positivity

theorem energy_le (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0)
    {δ : ℝ} (hδ : ∀ i, |φ i| ≤ δ) : energy g φ ≤ ((g:ℝ)*δ)^2 := by
  let : Nonempty (Cell n g) := ⟨vertex g ⟨0, by omega⟩⟩
  have hM : 0 < (Fintype.card (Cell n g):ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  have h (k : Cell n g) : (evaluation k φ)^2 ≤ ((g:ℝ)*δ)^2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (eval_abs_le k φ hδ) _
  have he := sum_le_sum (s := univ) fun k _ => h k
  rw [evaluation_second g hn φ hφ, sum_const, card_univ, nsmul_eq_mul] at he
  unfold energy
  linarith only [(mul_le_mul_iff_right₀ hM).mp he, sq_nonneg ((g:ℝ)*δ)]

theorem linear_exp_error {u z : ℝ} (hu : 0 ≤ u) (hz : 0 ≤ z) (h : u ≤ z^2) :
    |Real.exp (-u) - (1-u)| ≤ z^3 := by
  rcases le_total z 1 with h1 | h1
  · have hu1 : u ≤ 1 := h.trans (pow_le_one₀ hz h1)
    have ht := Real.norm_exp_sub_one_sub_id_le (x := -u) (by simpa [abs_of_nonneg hu] using hu1)
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_neg, abs_of_nonneg hu] at ht
    have he : Real.exp (-u) - (1-u) = Real.exp (-u)-1-(-u) := by ring
    rw [he]
    refine ht.trans ((pow_le_pow_left₀ hu h 2).trans ?_)
    rw [← pow_mul]
    exact pow_le_pow_of_le_one hz h1 (by decide)
  · have h0 := Real.add_one_le_exp (-u)
    have he := Real.exp_le_one_iff.mpr (neg_nonpos.mpr hu)
    have hl : z^2 ≤ z^3 := pow_le_pow_right₀ h1 (by decide)
    exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem single_taylor (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0)
    {δ : ℝ} (hδ : ∀ i, |φ i| ≤ δ) :
    ‖single (fun k : Cell n g => wave (evaluation k φ)) -
      ((1 - energy g φ : ℝ) : ℂ)‖ ≤ 5 * ((g:ℝ)*δ)^3 := by
  let : Nonempty (Cell n g) := ⟨vertex g ⟨0, by omega⟩⟩
  let T (k : Cell n g) : ℂ :=
    1 + Complex.I * (evaluation k φ : ℂ) - (evaluation k φ : ℂ)^2/2
  have hsum : (∑ k, T k) = (Fintype.card (Cell n g):ℂ) * ((1 - energy g φ : ℝ):ℂ) := by
    unfold T
    rw [sum_sub_distrib, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum,
      ← Complex.ofReal_sum, evaluation_first g hn φ hφ, ← sum_div]
    simp only [← Complex.ofReal_pow, ← Complex.ofReal_sum, evaluation_second g hn φ hφ]
    unfold energy
    push_cast
    ring
  have he : single (fun k : Cell n g => wave (evaluation k φ)) - ((1-energy g φ : ℝ) : ℂ) =
      single (fun k : Cell n g => wave (evaluation k φ) - T k) := by
    rw [single, single, sum_sub_distrib, hsum, sub_div,
      mul_div_cancel_left₀ _ (Nat.cast_ne_zero.mpr Fintype.card_pos.ne')]
  rw [he]
  exact norm_single_le _ fun k => (wave_taylor _).trans
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) (eval_abs_le k φ hδ) 3) (by norm_num))

theorem single_gaussian (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0)
    {δ : ℝ} (hδ : ∀ i, |φ i| ≤ δ) :
    ‖single (fun k : Cell n g => wave (evaluation k φ)) -
      (Real.exp (-energy g φ) : ℂ)‖ ≤ 6 * ((g:ℝ)*δ)^3 := by
  have hz := (abs_nonneg _).trans (hδ ⟨0,by omega⟩)
  have h := linear_exp_error (energy_nonneg g φ) (by positivity) (energy_le g hn φ hφ hδ)
  refine (norm_sub_le_norm_sub_add_norm_sub _ (((1-energy g φ):ℝ):ℂ) _).trans ?_
  rw [norm_sub_rev (((1-energy g φ):ℝ):ℂ), ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs]
  linarith only [h, single_taylor g hn φ hφ hδ]

end
end FixedRank.Moments
