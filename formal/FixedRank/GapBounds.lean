import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Positivity
import FixedRank.Shells
import Mathlib.Tactic.Ring

/-! Shifted differences and linear penalties under the integer rounding
in Section 9 of fixed-comparable.tex. -/

namespace FixedRank
open Finset

variable {ι κ : Type*} {q C : ℕ} {w₀ w y : ι → ℤ}

/-- An affine difference of two coordinates is a shifted gap.
For a pair of parts of a partition the shift is the index difference. -/
def gap (i j : ι) (δ : ℤ) (v : ι → ℤ) : ℤ := v i - v j + δ

def Rounded (q C : ℕ) (w₀ w y : ι → ℤ) : Prop :=
  ∀ i, -((q : ℤ) * C) ≤ (w i - w₀ i) - (q : ℤ) * (y i - w₀ i) ∧
    (w i - w₀ i) - (q : ℤ) * (y i - w₀ i) ≤ (q : ℤ) * C

theorem gap_bound (hq : 1 ≤ q) (he : Rounded q C w₀ w y)
    (i j : ι) (δ : ℤ) (h₀ : 0 ≤ gap i j δ w₀) (hy : 1 ≤ gap i j δ y) :
    gap i j δ w ≤ (q : ℤ) * (1 + 2 * (C : ℤ)) * gap i j δ y := by
  have hbase := mul_nonneg (show 0 ≤ (q : ℤ) - 1 by omega) h₀
  have herr := mul_nonneg (show 0 ≤ (q : ℤ) * C by exact_mod_cast Nat.zero_le (q*C))
    (sub_nonneg.mpr hy)
  unfold gap at hbase herr ⊢
  linarith only [hbase,herr,(he i).2,(he j).1]

theorem gap_product_bound (hq : 1 ≤ q) (he : Rounded q C w₀ w y)
    (S : Finset κ) (i j : κ → ι) (δ : κ → ℤ)
    (h₀ : ∀ k ∈ S, 0 ≤ gap (i k) (j k) (δ k) w₀)
    (hw : ∀ k ∈ S, 0 ≤ gap (i k) (j k) (δ k) w)
    (hy : ∀ k ∈ S, 1 ≤ gap (i k) (j k) (δ k) y) :
    (∏ k ∈ S, gap (i k) (j k) (δ k) w) ≤
      ((q : ℤ) * (1 + 2 * (C : ℤ))) ^ S.card * ∏ k ∈ S, gap (i k) (j k) (δ k) y := by
  calc
    _ ≤ ∏ k ∈ S, (q : ℤ) * (1 + 2 * (C : ℤ)) * gap (i k) (j k) (δ k) y :=
      Finset.prod_le_prod₀ hw (fun k hk => gap_bound hq he _ _ _ (h₀ k hk) (hy k hk))
    _ = _ := by rw [prod_mul_distrib,prod_const]

theorem penalty_bound (S : Finset ι) (cost : ι → ℝ)
    (hc : ∀ i ∈ S, 0 ≤ cost i) (hzero : ∀ i ∈ S, w₀ i = 0)
    (hw : ∀ i ∈ S, 0 ≤ w i) (hbox : ∀ i, y i ≤ max (w₀ i) (w i)) :
    (∑ i ∈ S, cost i * (y i : ℝ)) ≤ ∑ i ∈ S, cost i * (w i : ℝ) := by
  refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hc i hi)
  have h := hbox i
  rw [hzero i hi,max_eq_right (hw i hi)] at h
  exact_mod_cast h

end FixedRank

/-! From a pointwise shell estimate to a uniform positive lower bound.
The same cutoff applies to all finite lattice fibers and all their scales.
The analytic hypotheses are stated explicitly. -/

namespace FixedRank
open Finset
variable {ι : Type*} [Fintype ι]

private theorem box_pow_le (q C n : ℕ) (hq : 1 ≤ q) :
    ((2 * (q*C) + 1 : ℕ) : ℝ)^n ≤ (q : ℝ)^n * (2 * (C : ℝ) + 1)^n := by
  rw [← mul_pow]
  apply pow_le_pow_left₀ (by positivity)
  push_cast
  have hi : (1 : ℝ) ≤ q := by exact_mod_cast hq
  linarith

/-- In the analytic application each w in B q contributes an absolute
error. Its chosen central image is f q w. The cutoff is independent of
all point sets and choices of images. -/
theorem uniform_shells (C k : ℕ) {r A c : ℝ} (hr : ‖r‖ < 1) (hr₀ : 0 ≤ r)
    (hA : 0 < A) (hc : 0 < c) :
    ∃ L : ℕ, ∀ (R : Finset ℕ) (B : ℕ → Finset (ι → ℤ)) (U : Finset (ι → ℤ))
      (w₀ : ι → ℤ) (f : ℕ → (ι → ℤ) → (ι → ℤ))
      (cost : ℕ → (ι → ℤ) → ℝ) (weight : (ι → ℤ) → ℝ) (central middle : ℝ),
      (∀ q ∈ R, L ≤ q) →
      (∀ q ∈ R, ∀ w ∈ B q, f q w ∈ U ∧ Rounded q C w₀ w (f q w)) →
      (∀ y ∈ U, 0 ≤ weight y) →
      (∀ q ∈ R, ∀ w ∈ B q, cost q w ≤ ((q : ℝ)^k * r^q * A) * weight (f q w)) →
      c * (∑ y ∈ U, weight y) ≤ central → 0 ≤ middle →
      (c/2) * (∑ y ∈ U, weight y) ≤
        central + middle - ∑ q ∈ R, ∑ w ∈ B q, cost q w := by
  let n := Fintype.card ι
  let D := (2 * (C : ℝ) + 1)^n * A
  have hD : 0 < D := by unfold D; positivity
  obtain ⟨L,hL⟩ := central_dominates (n+k) hr (div_pos hc hD)
  refine ⟨max 1 L,?_⟩
  intro R B U w₀ f cost weight central middle hR hf hw hpoint hcentral hmiddle
  let W := ∑ y ∈ U, weight y
  have hW : 0 ≤ W := sum_nonneg hw
  have hscale : c / D * (D * W) = c * W := by
    rw [← mul_assoc,div_mul_cancel₀ _ hD.ne']
  have hhalf : c / D / 2 * (D * W) = c / 2 * W := by
    rw [div_mul_eq_mul_div, hscale, div_mul_eq_mul_div]
  rw [← hhalf]
  refine hL R (fun q => ∑ w ∈ B q, cost q w) (D * W) central middle
    (fun q hq => le_trans (le_max_right _ _) (hR q hq)) (mul_nonneg hD.le hW)
    (by rw [hscale]; exact hcentral) hmiddle ?_
  intro q hq
  have hq₁ : 1 ≤ q := le_trans (le_max_left _ _) (hR q hq)
  have hp : 0 ≤ (q : ℝ)^k * r^q * A := by positivity
  refine le_trans (shell_sum (B q) U w₀ (f q) q C (cost q) weight _
    (fun w h => (hf q hq w h).1) (fun w h => (hf q hq w h).2) hp hw (hpoint q hq)) ?_
  refine le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (box_pow_le q C n hq₁) hp) hW) ?_
  dsimp only [D,W,n]
  rw [pow_add]
  exact le_of_eq (by ring)

end FixedRank
