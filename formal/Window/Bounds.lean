import Central.Lower
import Weighted.Scale
import Proxy.Floor
import Extraction.Gaussian
import Weighted.Angular
import Diagonal.Frequency
import Weighted.Polynomial
import Diagonal.Scalar
import Weighted.Replacement

namespace FixedRank.Window
open Decay Moments Weighted

/-! Elementary bounds on the variance at rank `d+2`, and comparison of
its square root with the weighted scale. -/

theorem variance_one_aux {n x : ℝ} (hn : 1 ≤ n) (hx : n ≤ x) :
    1 ≤ x * (x + n) / (n * (n + 1)) := by
  rw [le_div_iff₀ (mul_pos (by linarith) (by linarith)), one_mul]
  nlinarith [mul_le_mul hx hx (by linarith) (by linarith),
    mul_le_mul_of_nonneg_right hx (by linarith : (0:ℝ) ≤ n),
    mul_le_mul_of_nonneg_left hn (by linarith : (0:ℝ) ≤ n)]

theorem variance_top_aux {n x : ℝ} (hn : 2 ≤ n) (hx : n ≤ x) :
    x * (x + n) / (n * (n + 1)) ≤ x ^ 2 := by
  have h0 : (0:ℝ) ≤ x := by linarith
  have h6 : (2:ℝ) ≤ n * (n + 1) := by nlinarith
  rw [div_le_iff₀ (mul_pos (by linarith) (by linarith))]
  nlinarith [mul_le_mul_of_nonneg_left h6 (sq_nonneg x),
    mul_le_mul_of_nonneg_left hx h0]

theorem variance_order_aux {n x y : ℝ} (hn : 0 < n) (hx : 0 ≤ x) (hxy : x ≤ y) :
    y * (x * (x + n) / (n * (n + 1))) ≤ x * (y * (y + n) / (n * (n + 1))) := by
  have hd : 0 < n * (n + 1) := mul_pos hn (by linarith)
  have h : x * (y * (y + n) / (n * (n + 1))) - y * (x * (x + n) / (n * (n + 1)))
      = x * y * (y - x) / (n * (n + 1)) := by ring
  have hnn : 0 ≤ x * y * (y - x) / (n * (n + 1)) :=
    div_nonneg (mul_nonneg (mul_nonneg hx (hx.trans hxy)) (sub_nonneg.mpr hxy)) hd.le
  linarith

theorem variance_one {d g : ℕ} (hg : d+2 ≤ g) : 1 ≤ variance (d+2) g := by
  unfold variance
  exact variance_one_aux (by exact_mod_cast (show 1 ≤ d+2 by omega))
    (by exact_mod_cast hg)

theorem variance_top {d g : ℕ} (hg : d+2 ≤ g) : variance (d+2) g ≤ (g:ℝ)^2 := by
  unfold variance
  exact variance_top_aux (by exact_mod_cast (show 2 ≤ d+2 by omega))
    (by exact_mod_cast hg)

theorem root_le_scale {d g : ℕ} (hg : d+2 ≤ g) (a : ℕ) :
    Real.sqrt ((a:ℝ) * variance (d+2) g) ≤ (factor d:ℝ) * scale d a g := by
  have hc : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast ((Nat.le_succ g).trans (width_cover hg))
  have hsq : (g:ℝ)^2 ≤ ((factor d:ℝ) * (width d g:ℝ))^2 :=
    pow_le_pow_left₀ (Nat.cast_nonneg _) hc 2
  have hv : (a:ℝ) * variance (d+2) g ≤ (a:ℝ) * ((factor d:ℝ) * (width d g:ℝ))^2 :=
    mul_le_mul_of_nonneg_left ((variance_top hg).trans hsq) (Nat.cast_nonneg _)
  have he : Real.sqrt ((a:ℝ) * ((factor d:ℝ) * (width d g:ℝ))^2)
      = (factor d:ℝ) * scale d a g := by
    rw [Real.sqrt_mul (Nat.cast_nonneg _), Real.sqrt_sq (by positivity)]
    unfold scale
    ring
  rw [← he]
  exact Real.sqrt_le_sqrt hv

theorem variance_order {d a b : ℕ} (hab : a ≤ b) :
    (b:ℝ) * variance (d+2) a ≤ (a:ℝ) * variance (d+2) b := by
  unfold variance
  exact variance_order_aux (by positivity) (Nat.cast_nonneg _) (by exact_mod_cast hab)

end FixedRank.Window

/-! Normalizing the Gaussian Weyl product by `t ^ pairs n` traps it between the
integer gap product scaled by `exp (-B) ^ pairs n` and the integer gap product itself. -/
namespace FixedRank.Window
open Finset Walls Extraction Proxy Weighted

theorem normalized_product {n : ℕ} (l : Fin n → ℕ) (hl : Antitone l) {t B : ℝ} (ht : 0 < t)
    (hg : ∀ i j, i < j → gaussianGap (fun i => (l i : ℝ)) i j ≤ B * t) :
    gaps (wallIndex l) * Real.exp (-B) ^ pairs n ≤
        gaussianProduct (fun i => (l i : ℝ)) t * t ^ pairs n ∧
      gaussianProduct (fun i => (l i : ℝ)) t * t ^ pairs n ≤ gaps (wallIndex l) := by
  have hl' : Antitone (fun i => (l i : ℝ)) := by
    intro i j hij
    exact Nat.cast_le.mpr (hl hij)
  obtain ⟨hlo, hhi⟩ := gaussian_product_bounds hl' ht hg
  have hp : pairs n = ∑ j : Fin n, j.val := rfl
  have htp : 0 < t ^ pairs n := pow_pos ht _
  have htne : t ≠ 0 := ht.ne'
  constructor
  · have hfl := floor_factor l hl t B
    rw [floorScale_eq_pow, ← hp] at hfl
    have key : gaps (wallIndex l) * Real.exp (-B) ^ pairs n =
        gaussianFloor (fun i => (l i : ℝ)) t B * t ^ pairs n := by
      rw [hfl, div_pow, mul_assoc, div_mul_eq_mul_div, mul_div_assoc,
        div_self (pow_ne_zero _ htne), mul_one]
    rw [key]
    exact mul_le_mul_of_nonneg_right hlo htp.le
  · have hfl0 := floor_factor l hl t 0
    rw [floorScale_eq_pow, ← hp, neg_zero, Real.exp_zero] at hfl0
    have hupper : (∏ j, ∏ i ∈ Iio j, gaussianGap (fun i => (l i : ℝ)) i j / t) =
        gaussianFloor (fun i => (l i : ℝ)) t 0 := by
      unfold gaussianFloor
      simp only [neg_zero, Real.exp_zero, one_mul]
    have h2 : gaps (wallIndex l) * (1 / t) ^ pairs n * t ^ pairs n = gaps (wallIndex l) := by
      rw [mul_assoc, ← mul_pow, one_div_mul_cancel htne, one_pow, mul_one]
    calc gaussianProduct (fun i => (l i : ℝ)) t * t ^ pairs n
        ≤ gaps (wallIndex l) * (1 / t) ^ pairs n * t ^ pairs n :=
          mul_le_mul_of_nonneg_right (hhi.trans (hupper.trans hfl0).le) htp.le
      _ = gaps (wallIndex l) := h2

theorem gaps_one {n : ℕ} (l : Fin n → ℕ) (hl : Antitone l) : 1 ≤ gaps (wallIndex l) := by
  rw [gaps_wallIndex l hl]
  calc (1 : ℝ) = ∏ j : Fin n, ∏ _i ∈ univ.filter (· < j), (1 : ℝ) := by simp
    _ ≤ _ := by
      refine prod_le_prod₀ (fun _ _ => prod_nonneg fun _ _ => zero_le_one) fun j _ => ?_
      refine prod_le_prod₀ (fun _ _ => zero_le_one) fun i hi => ?_
      have hv : i.val < j.val := (mem_filter.mp hi).2
      exact Nat.one_le_cast.mpr (by omega)

end FixedRank.Window

/-! Polynomial decay of the diagonal error: for `t ≥ 1`, the diagonal error
multiplied by any power of `√t` is uniformly bounded. Each summand of
`diagonalError` is a Gaussian in `√t` times a bounded factor, so the
Gaussian envelope bound `exists_gaussian_bound` with `x = √t` applies. -/

namespace FixedRank.Window

open Diagonal Weighted

/-- For `1 ≤ s` and `1 ≤ t`, the quotient inside the square root of `err` is
bounded by `4 * π`. -/
theorem pi_div_quarter_le {s t : ℝ} (hs : 1 ≤ s) (ht : 1 ≤ t) :
    Real.pi / (s * t / 4) ≤ 4 * Real.pi := by
  have hst : 1 ≤ s * t := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr ht)]
  rw [div_le_iff₀ (by linarith : (0:ℝ) < s * t / 4)]
  nlinarith [mul_nonneg Real.pi_pos.le (sub_nonneg.mpr hst), Real.pi_pos]

/-- A Gaussian in `√t` beats any power of `√t`. -/
theorem sqrt_weight_exp_bound (m : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ C : ℝ, 0 < C ∧ ∀ t : ℝ, 0 ≤ t →
      Real.exp (-(c * t)) * (Real.sqrt t) ^ m ≤ C := by
  obtain ⟨C₀, hC₀, hbound⟩ := exists_gaussian_bound m 0 hc
  refine ⟨C₀, hC₀, fun t ht => ?_⟩
  have hx := hbound (Real.sqrt t) (Real.sqrt_nonneg t)
  simp only [pow_zero, mul_one, Real.sq_sqrt ht] at hx
  linarith

/-- Each rescaled `err` term, weighted by a power of `√t`, is bounded for `t ≥ 1`. -/
theorem err_weight_bound (m : ℕ) {s b : ℝ} (hs : 1 ≤ s) (hb : 0 < b) :
    ∃ C : ℝ, 0 < C ∧ ∀ t : ℝ, 1 ≤ t → err (s * t) b * (Real.sqrt t) ^ m ≤ C := by
  have hs0 : 0 < s := by linarith
  have hc : 0 < s * b ^ 2 / 4 := div_pos (mul_pos hs0 (pow_pos hb 2)) (by norm_num)
  obtain ⟨C₀, hC₀, hbound⟩ := sqrt_weight_exp_bound m hc
  refine ⟨Real.sqrt (4 * Real.pi) / (2 * Real.pi) * C₀,
    mul_pos (div_pos (Real.sqrt_pos.mpr (by positivity)) (by positivity)) hC₀, ?_⟩
  intro t ht
  have hx := hbound t (by linarith)
  have hpd : Real.pi / (s * t / 4) ≤ 4 * Real.pi := pi_div_quarter_le hs ht
  have hsqrt : Real.sqrt (Real.pi / (s * t / 4)) ≤ Real.sqrt (4 * Real.pi) :=
    Real.sqrt_le_sqrt hpd
  have hexp : Real.exp (-(s * t / 4) * b ^ 2) = Real.exp (-(s * b ^ 2 / 4 * t)) := by
    congr 1
    ring
  unfold err
  rw [hexp]
  calc Real.exp (-(s * b ^ 2 / 4 * t)) * Real.sqrt (Real.pi / (s * t / 4)) / (2 * Real.pi)
          * Real.sqrt t ^ m
      ≤ Real.exp (-(s * b ^ 2 / 4 * t)) * Real.sqrt (4 * Real.pi) / (2 * Real.pi)
          * Real.sqrt t ^ m := by
        gcongr
    _ = Real.sqrt (4 * Real.pi) / (2 * Real.pi)
          * (Real.exp (-(s * b ^ 2 / 4 * t)) * Real.sqrt t ^ m) := by
        ring
    _ ≤ Real.sqrt (4 * Real.pi) / (2 * Real.pi) * C₀ :=
        mul_le_mul_of_nonneg_left hx (by positivity)

/-- The diagonal error decays faster than any power of `√t`. -/
theorem tail_decay (r m : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ t : ℝ, 1 ≤ t → diagonalError r t * (Real.sqrt t) ^ m ≤ C := by
  have ha : (1:ℝ) ≤ ((r + 1 : ℕ) : ℝ) := by exact_mod_cast Nat.le_add_left 1 r
  have hb1 : 0 < Real.pi / ((r + 1 : ℕ) : ℝ) := div_pos Real.pi_pos (by linarith)
  obtain ⟨C₁, hC₁, h₁⟩ := err_weight_bound m ha hb1
  obtain ⟨C₂, hC₂, h₂⟩ := err_weight_bound m (le_refl (1:ℝ)) (half_pos Real.pi_pos)
  obtain ⟨C₃, hC₃, h₃⟩ := err_weight_bound m (le_refl (1:ℝ)) Real.pi_pos
  have hc4 : 0 < (Real.pi / 2) ^ 2 / 2 := by positivity
  obtain ⟨C₄, hC₄, h₄⟩ := sqrt_weight_exp_bound m hc4
  have hr : (0:ℝ) ≤ (r:ℝ) := Nat.cast_nonneg r
  have hrC : 0 ≤ (r:ℝ) * C₂ := mul_nonneg hr hC₂.le
  refine ⟨C₁ + ((r:ℝ) * C₂ + 2 * C₄ + C₃), by linarith, ?_⟩
  intro t ht
  have e₁ := h₁ t ht
  have e₂ := h₂ t ht
  have e₃ := h₃ t ht
  rw [one_mul] at e₂ e₃
  have e₄ := h₄ t (by linarith)
  have hG : Real.exp (-(t / 2) * (Real.pi / 2) ^ 2)
      = Real.exp (-((Real.pi / 2) ^ 2 / 2 * t)) := by
    congr 1
    ring
  unfold diagonalError freeError
  rw [hG]
  linarith [mul_le_mul_of_nonneg_left e₂ hr]

end FixedRank.Window

/-! The powers of the Fourier width are independent of the shape. Rescale
both sides before estimating the signed coefficient, so no inverse of a
small diagonal Gaussian mass occurs in the error term. -/
namespace FixedRank.Window
open Diagonal Weighted
noncomputable section

def beta (d : ℕ) : ℝ := Diagonal.mass ((d+2:ℕ):ℝ)
def alpha (d : ℕ) : ℝ := Diagonal.mass 1 ^ (d+2)

theorem beta_pos (d : ℕ) : 0 < beta d := mass_pos (by positivity)
theorem alpha_pos (d : ℕ) : 0 < alpha d := pow_pos (mass_pos zero_lt_one) _

theorem mass_scale {q t : ℝ} (hq : 0 < q) (ht : 0 < t) :
    Diagonal.mass (q*t) * Real.sqrt t = Diagonal.mass q := by
  have he : Real.pi / (q*t/2) * t = Real.pi / (q/2) := by field_simp
  unfold Diagonal.mass
  rw [div_mul_eq_mul_div, ← Real.sqrt_mul (by positivity), he]

theorem mass_scale_one {t : ℝ} (ht : 0 < t) :
    Diagonal.mass t * Real.sqrt t = Diagonal.mass 1 := by
  simpa only [one_mul] using mass_scale zero_lt_one ht

theorem scaled_diagonal (d : ℕ) {t : ℝ} (ht : 0 < t) :
    Diagonal.mass (((d+2:ℕ):ℝ)*t) * Real.sqrt t ^ (order d + 1) =
      beta d * Real.sqrt t ^ order d := by
  rw [pow_succ', ← mul_assoc, mass_scale (by positivity) ht]
  rfl

theorem scaled_full (d : ℕ) {t : ℝ} (ht : 0 < t) :
    Diagonal.mass t ^ (d+2) * Real.sqrt t ^ (order d + 1) =
      alpha d * t ^ pairs (d+2) := by
  rw [show order d + 1 = (d+2) + 2*pairs (d+2) by unfold order; omega,
    pow_add (Real.sqrt t) (d+2), ← mul_assoc, ← mul_pow, mass_scale_one ht, pow_mul, Real.sq_sqrt ht.le]
  rfl

end
end FixedRank.Window
