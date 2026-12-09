import Tilt.Weights
import Tilt.Product
import Arc.Sup

/-! Conditioning on the number of successes by coefficient extraction.
The cost is at most a+b+1, including the endpoint ρ = 1. -/
namespace FixedRank.Tilt
open Finset
noncomputable section

def point (ρ x : ℝ) : ℂ := (ρ:ℂ) * Complex.exp ((x:ℂ) * Complex.I)

def loss (ρ ξ : ℝ) (n : ℕ) (φ α : ℝ) : ℝ :=
  ∑ i ∈ range n, prob (ξ * ρ^(i+1)) * (1 - prob (ξ * ρ^(i+1))) *
    (1 - Real.cos (α + ((i:ℝ)+1)*φ))

def term (q : ℂ) (n j : ℕ) : ℂ := q^(j*(j+1)/2) * G q j (n-j)

theorem point_mul (ρ ξ φ α : ℝ) (i : ℕ) :
    point ξ α * point ρ φ ^ (i+1) =
      point (ξ * ρ^(i+1)) (α + ((i:ℝ)+1)*φ) := by
  unfold point
  rw [mul_pow, ← Complex.exp_nat_mul, mul_mul_mul_comm, ← Complex.exp_add]
  push_cast
  ring_nf

theorem term_eval (q z : ℂ) (n : ℕ) :
    Arc.eval n (term q n) z = ∏ i ∈ range n, (1 + z*q^(i+1)) := by
  rw [newton_plus q z (G q) (G_zero_left q) (G_zero_right q) (G_step q)]
  refine sum_congr rfl fun j _ => ?_
  unfold term
  ac_rfl

theorem cond_bound {ρ ξ : ℝ} (hρ : 0 < ρ) (hξ : 0 < ξ) (n : ℕ) (φ α : ℝ) :
    ‖Arc.eval n (term (point ρ φ) n) (point ξ α)‖ ≤
      (∑ j ∈ range (n+1), weight ρ ξ n j) * Real.exp (-loss ρ ξ n φ α) := by
  rw [term_eval]
  simp_rw [point_mul]
  have he := newton_plus ρ ξ (realG ρ) (realG_zero_left ρ) (realG_zero_right ρ)
    (realG_step ρ) n
  unfold weight
  rw [← he]
  exact odds_product n (fun i => ξ * ρ^(i+1)) (fun i => α + ((i:ℝ)+1)*φ)
    (fun i _ => (mul_pos hξ (pow_pos hρ (i+1))).le)

set_option maxHeartbeats 650000 in
theorem gaussian_bound {ρ φ H : ℝ} {a b : ℕ} (hρ : 0 < ρ) (hu : ρ ≤ 1) (ha : 0 < a)
    (hl : ∀ α : ℝ, α ∈ Set.Icc (-Real.pi) Real.pi →
      H ≤ loss ρ (tilt ρ a b) (a+b) φ α) :
    ‖G (point ρ φ) a b‖ ≤ (((a+b:ℕ):ℝ)+1) * realG ρ a b * Real.exp (-H) := by
  let ξ := tilt ρ a b
  have hξ : 0 < ξ := tilt_pos hρ ha b
  have hq : ‖point ρ φ‖ = ρ := by
    rw [point, Complex.norm_mul, Complex.norm_of_nonneg hρ.le,
      Complex.norm_exp_ofReal_mul_I, mul_one]
  have he : ‖term (point ρ φ) (a+b) a * (ξ:ℂ)^a‖ ≤
      ((((a+b:ℕ):ℝ)+1)*weight ρ ξ (a+b) a) * Real.exp (-H) := by
    apply Arc.coefficient_bound (Nat.le_add_right a b) (term (point ρ φ) (a+b)) (ξ:ℂ)
    intro α hα
    refine (cond_bound hρ hξ (a+b) φ α).trans ?_
    apply mul_le_mul (weight_sum hρ hu ha b)
      (Real.exp_le_exp.mpr (neg_le_neg (hl α hα))) (Real.exp_pos _).le
    exact mul_nonneg (by positivity) (weight_pos hρ hξ _ _).le
  rw [term, weight, Nat.add_sub_cancel_left, Complex.norm_mul, Complex.norm_mul,
    norm_pow, norm_pow, hq, Complex.norm_of_nonneg hξ.le] at he
  apply (mul_le_mul_iff_right₀ (mul_pos (pow_pos hξ a) (pow_pos hρ (a*(a+1)/2)))).mp
  linarith only [he]

end
end FixedRank.Tilt
