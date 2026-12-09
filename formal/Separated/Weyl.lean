import TiltIntegral.Product
import TiltIntegral.Envelope
import Weighted.Angular
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! When the radii are strictly ordered, split the Weyl denominator
into its positive value at zero and a normalized perturbation. -/
namespace FixedRank.Separated
open Finset Coupling Extraction Conditioned Weighted TiltIntegral
noncomputable section
variable {n : ℕ}

def baseline (x : Fin n → ℝ) : ℝ :=
  ∏ j, ∏ i ∈ univ.filter (· < j), (1 - x j / x i)

def roots (n : ℕ) : Finset (Σ _ : Fin n, Fin n) :=
  univ.sigma fun j => univ.filter (· < j)

theorem card_roots (n : ℕ) : (roots n).card = pairs n := by
  simp only [roots, card_sigma, filter_gt_eq_Iio, Fin.card_Iio, pairs]

def multiplier (x φ : Fin n → ℝ) (p : Σ _ : Fin n, Fin n) : ℂ :=
  (1 - torusPoint x φ p.1 / torusPoint x φ p.2) / ↑(1 - x p.1 / x p.2)

def perturb (x φ : Fin n → ℝ) : ℂ :=
  ∏ p ∈ roots n, multiplier x φ p

theorem baseline_pos {x : Fin n → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x) :
    0 < baseline x := by
  refine prod_pos fun j _ => prod_pos fun i hi => ?_
  exact sub_pos.mpr ((div_lt_one (hx i)).mpr (ho (mem_filter.mp hi).2))

theorem perturb_eq {x : Fin n → ℝ} (hx : ∀ i, 0 < x i)
    (ho : StrictAnti x) (φ : Fin n → ℝ) :
    weylFactor x φ = (baseline x : ℂ) * perturb x φ := by
  have hm : (baseline x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (baseline_pos hx ho).ne'
  rw [perturb, roots, prod_sigma]
  simp only [multiplier, prod_div_distrib, ← Complex.ofReal_prod]
  change weylFactor x φ = (baseline x : ℂ) * (weylFactor x φ / (baseline x : ℂ))
  rw [mul_div_cancel₀ _ hm]

theorem multiplier_norm {x : Fin n → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    (φ : Fin n → ℝ) {i j : Fin n} (hij : i < j) :
    ‖multiplier x φ ⟨j,i⟩ - 1‖ ≤ |φ j - φ i| / (1 - x j / x i) := by
  have hp := sub_pos.mpr ((div_lt_one (hx i)).mpr (ho hij))
  have hi : wave (φ i) ≠ 0 := Complex.exp_ne_zero _
  have hn : (x i : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (hx i).ne'
  have he : multiplier x φ ⟨j,i⟩ - 1 =
      ((x j / x i : ℝ):ℂ) * ((wave (φ i) - wave (φ j)) / wave (φ i)) / ↑(1 - x j / x i) := by
    change (1 - (x j : ℂ) * wave (φ j) / ((x i : ℂ) * wave (φ i))) /
      ↑(1 - x j / x i) - 1 = _
    rw [div_sub_one (Complex.ofReal_ne_zero.mpr hp.ne')]
    congr 1
    push_cast
    field_simp
    ring
  rw [he, norm_div, norm_mul, norm_div, wave_norm, div_one,
    Complex.norm_of_nonneg hp.le, Complex.norm_of_nonneg (div_pos (hx j) (hx i)).le, norm_sub_rev]
  exact div_le_div_of_nonneg_right
    ((mul_le_of_le_one_left (norm_nonneg _) ((div_lt_one (hx i)).mpr (ho hij)).le).trans
      (Walls.chord_le _ _)) hp.le

def Gap (x : Fin n → ℝ) (s ε : ℝ) : Prop :=
  ∀ i j, i < j → 2 ≤ ε * s * (1 - x j / x i)

theorem perturb_bounds {x : Fin n → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    {s ε t : ℝ} (hs : 0 ≤ s) (he : 0 ≤ ε) (hg : Gap x s ε)
    (ht : 0 ≤ t) (φ : Fin n → ℝ) (hφ : ∀ i, |φ i| ≤ t) :
    ‖perturb x φ‖ ≤ (1 + ε * (s*t))^pairs n ∧
    ‖perturb x φ - 1‖ ≤ (pairs n:ℝ) * (ε * (s*t)) * (1 + ε * (s*t))^pairs n := by
  have h (p : Σ _ : Fin n, Fin n) (hp : p ∈ roots n) :
      ‖multiplier x φ p - 1‖ ≤ ε * (s*t) := by
    obtain ⟨j,i⟩ := p
    have hij : i < j := (mem_filter.mp (mem_sigma.mp hp).2).2
    refine (multiplier_norm hx ho φ hij).trans ?_
    rw [div_le_iff₀ (sub_pos.mpr ((div_lt_one (hx i)).mpr (ho hij)))]
    calc
      _ ≤ t+t := (abs_sub _ _).trans (add_le_add (hφ j) (hφ i))
      _ = 2*t := (two_mul t).symm
      _ ≤ ε*s*(1 - x j / x i)*t := mul_le_mul_of_nonneg_right (hg i j hij) ht
      _ = _ := by ring
  have hd : 0 ≤ ε * (s*t) := by positivity
  rw [← card_roots]
  exact ⟨product_bound _ _ hd h, product_error _ _ hd h⟩

end
end FixedRank.Separated
