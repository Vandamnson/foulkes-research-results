import Tilt.Gaussian
import Thin.Newton

/-! On the positive real axis the Gaussian recurrence has positive
summands. The plus-sign Newton product also has no alternating signs. -/
namespace FixedRank.Tilt
open Finset
noncomputable section

def realG (ρ : ℝ) (b a : ℕ) : ℝ := (G (ρ : ℂ) b a).re

theorem cast_realG (ρ : ℝ) (b a : ℕ) : (realG ρ b a : ℂ) = G (ρ : ℂ) b a := by
  have he : G (ρ : ℂ) b a = ((∑ j ∈ range (b*a+1),
      ((PowerSeries.coeff j (Thin.gaussian b a) : ℤ) : ℝ) * ρ^j : ℝ) : ℂ) := by
    simp only [G, Arc.poly, Arc.eval, Complex.ofReal_sum, Complex.ofReal_mul,
      Complex.ofReal_intCast, Complex.ofReal_pow]
  simp only [realG, he, Complex.ofReal_re]

theorem realG_zero_left (ρ : ℝ) (a : ℕ) : realG ρ 0 a = 1 := by
  rw [realG, G_zero_left, Complex.one_re]

theorem realG_zero_right (ρ : ℝ) (b : ℕ) : realG ρ b 0 = 1 := by
  rw [realG, G_zero_right, Complex.one_re]

theorem realG_step (ρ : ℝ) (b a : ℕ) :
    realG ρ (b+1) (a+1) = realG ρ (b+1) a + ρ^(a+1) * realG ρ b (a+1) := by
  apply Complex.ofReal_injective
  rw [Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_pow,
    cast_realG, cast_realG, cast_realG, G_step]

theorem realG_pos {ρ : ℝ} (hρ : 0 < ρ) (b a : ℕ) : 0 < realG ρ b a := by
  induction b generalizing a with
  | zero => rw [realG_zero_left]; exact zero_lt_one
  | succ b ihb =>
    induction a with
    | zero => rw [realG_zero_right]; exact zero_lt_one
    | succ a iha =>
      rw [realG_step]
      exact add_pos iha (mul_pos (pow_pos hρ _) (ihb (a+1)))

theorem newton_plus {R : Type*} [CommRing R] (q z : R) (G : ℕ → ℕ → R)
    (h0 : ∀ a, G 0 a = 1) (h1 : ∀ b, G b 0 = 1)
    (hs : ∀ b a, G (b+1) (a+1) = G (b+1) a + q^(a+1) * G b (a+1))
    (n : ℕ) :
    (∏ i ∈ range n, (1 + z*q^(i+1))) =
      ∑ j ∈ range (n+1), z^j * q^(j*(j+1)/2) * G j (n-j) := by
  have he := Thin.newton q (-z) G h0 h1 hs n
  simp only [neg_mul, sub_neg_eq_add] at he
  refine he.trans (sum_congr rfl fun j _ => ?_)
  rw [← mul_pow, neg_mul_neg, one_mul]

end
end FixedRank.Tilt
