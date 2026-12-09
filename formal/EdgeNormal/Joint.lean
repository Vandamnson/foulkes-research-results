import EdgeNormal.Uniform

/-! The actual geometric product after removing its exact linear term.
The quadratic form is the variance in the chosen Fourier direction. -/
namespace FixedRank.EdgeNormal
open Finset CompactEdge Conditioned Extraction
open Concentration (Letters)
noncomputable section

def atLetter {a : ℕ} (f : ℕ → ℕ → ℝ) (v : Letters 1 a) :=
  f (expandLetter v 1) (expandLetter v 2)

theorem sum_letters (a : ℕ) (f : ℕ → ℕ → ℝ) :
    tri a f = ∑ v : Letters 1 a, atLetter f v := by
  rw [← tri_sum]
  exact ((cellEquiv 1 a).sum_comp
    (fun k => f (Saddle.power k 1) (Saddle.power k 2))).symm

def linear (a : ℕ) (z q t α y w : ℝ) :=
  tri a (fun i j => weight z q t i j * angle α y w i j)

def quad (a : ℕ) (z q t α y w : ℝ) :=
  tri a (fun i j => variance (weight z q t i j) * (angle α y w i j)^2)

theorem linear_eq (a : ℕ) (z q t α y w : ℝ) :
    linear a z q t α y w = α * tri a (weight z q t) +
      y * tri a (fun i j => (i:ℝ)*weight z q t i j) +
      w * tri a (fun i j => (j:ℝ)*weight z q t i j) := by
  unfold linear tri angle
  simp only [mul_sum,← sum_add_distrib]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

theorem identity (a : ℕ) (z α : ℝ) (x φ : Fin 3 → ℝ) (hx0 : x 0 = 1) (hφ : φ 0 = 0) :
    wave (-linear a z (x 1) (x 2) α (φ 1) (φ 2)) * joint a z x φ α =
    ∏ v : Letters 1 a, centered (atLetter (weight z (x 1) (x 2)) v)
      (atLetter (angle α (φ 1) (φ 2)) v) := by
  have hwave (f : Letters 1 a → ℝ) :
      wave (-(∑ v, f v)) = ∏ v, wave (-f v) := by
    simp only [wave,← Complex.exp_sum,Complex.ofReal_neg,Complex.ofReal_sum,← mul_sum,
      sum_neg_distrib]
  rw [linear,sum_letters,hwave,joint,← prod_mul_distrib]
  refine prod_congr rfl fun v _ => ?_
  have hw : weightParam z x v =
      x 1^(expandLetter v 1) * (z*x 2^(expandLetter v 2)) := by
    rw [weightParam,basisWeight,mon,Fin.prod_univ_three,hx0,one_pow,one_mul]
    ring
  have hθ : wave α * phase φ (expandLetter v) =
      wave (atLetter (angle α (φ 1) (φ 2)) v) := by
    rw [phase,Fin.prod_univ_three,hφ,Complex.ofReal_zero,mul_zero,Complex.exp_zero,one_pow,one_mul]
    unfold wave atLetter angle
    rw [← Complex.exp_nat_mul,← Complex.exp_nat_mul,← Complex.exp_add,← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    ring
  rw [hθ,hw,centered,neg_mul]
  rfl

theorem approximation {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ C : ℝ, 0 < C ∧ ∀ (a : ℕ) (z α : ℝ) (x φ : Fin 3 → ℝ),
      0 < z → z ≤ ρ → x 0 = 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → φ 0 = 0 →
      ‖wave (-linear a z (x 1) (x 2) α (φ 1) (φ 2)) * joint a z x φ α -
        (Real.exp (-quad a z (x 1) (x 2) α (φ 1) (φ 2)/2):ℂ)‖ ≤
        C*((a:ℝ)+1)*(distance a α (φ 1) (φ 2))^3 := by
  obtain ⟨K,hK,h⟩ := triangle_error hr hr1
  refine ⟨14*K,by positivity,?_⟩
  intro a z α x φ hz hzr hx0 hx ht hφ
  have he := h a z (x 1) (x 2) α (φ 1) (φ 2) hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht
  have hm (v : Letters 1 a) : 0 ≤ atLetter (weight z (x 1) (x 2)) v := by
    have hp := weightParam_bounds hz (hzr.trans_lt hr1) hx v
    have hw : weightParam z x v =
        x 1^(expandLetter v 1) * (z*x 2^(expandLetter v 2)) := by
      rw [weightParam,basisWeight,mon,Fin.prod_univ_three,hx0,one_pow,one_mul]
      ring
    rw [hw] at hp
    exact div_nonneg hp.1.le (sub_nonneg.mpr hp.2.le)
  rw [sum_letters] at he
  rw [identity a z α x φ hx0 hφ,quad,sum_letters]
  refine (product_error univ (atLetter (weight z (x 1) (x 2)))
    (atLetter (angle α (φ 1) (φ 2))) (fun v _ => hm v)).trans ?_
  exact (mul_le_mul_of_nonneg_left he (by norm_num : (0:ℝ) ≤ 14)).trans_eq (by ring)

end
end FixedRank.EdgeNormal
