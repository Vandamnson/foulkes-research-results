import TiltIntegral.Quadratic
import Conditioned.Relabel
import Mathlib.Analysis.Calculus.Deriv.Pow
import Moments.Covariance

/-! Covariance of the centered one-letter exponents, multiplied by
the outer count. Its indices include the anchored coordinate. -/
namespace FixedRank.Contrast
open Finset WeightedCycles TiltIntegral
open Extraction (basisWeight expandLetter)
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

def offset (w : Fin (d+2) → ℝ) (v : Letters d g) (i : Fin (d+2)) : ℝ :=
  (expandLetter v i : ℝ) - w i

def cov (a g : ℕ) (x w : Fin (d+2) → ℝ) (i j : Fin (d+2)) : ℝ :=
  (a:ℝ) * (∑ v : Letters d g, basisWeight x v * (offset w v i * offset w v j)) /
    total (@basisWeight d g x)

def lin {n : ℕ} (k θ : Fin n → ℝ) : ℝ := ∑ i, k i * θ i

def grad (a g : ℕ) (x w : Fin (d+2) → ℝ) (i : Fin (d+1)) (θ : Fin (d+1) → ℝ) : ℝ :=
  ∑ j, cov a g x w i.succ j.succ * θ j

theorem symmetric (a g : ℕ) (x w : Fin (d+2) → ℝ) (i j : Fin (d+2)) :
    cov a g x w i j = cov a g x w j i := by
  unfold cov
  simp_rw [mul_comm (offset w _ i) (offset w _ j)]

theorem offset_sum (w : Fin (d+2) → ℝ) (hw : ∑ i, w i = g) (v : Letters d g) :
    ∑ i, offset w v i = 0 := by
  simp only [offset, sum_sub_distrib, ← Nat.cast_sum, hw]
  have h : (∑ i, expandLetter v i) = g := Extraction.expandLetter_mass v
  rw [h, sub_self]

theorem cov_sum (a g : ℕ) (x w : Fin (d+2) → ℝ) (hw : ∑ i, w i = g) (i : Fin (d+2)) :
    ∑ j, cov a g x w i j = 0 := by
  unfold cov
  rw [← sum_div, ← mul_sum, sum_comm]
  simp_rw [← mul_sum, offset_sum w hw]
  simp

end
end FixedRank.Contrast

/-! Partial derivatives of the tilted quadratic form in the free angles.
The covariance matrix arises by differentiating a finite sum of squares. -/
namespace FixedRank.Contrast
open Finset WeightedCycles TiltIntegral TiltGaussian
open Extraction (basisWeight)
open Concentration (Letters)
noncomputable section
variable {n d g : ℕ}

theorem lin_cont (k : Fin n → ℝ) : Continuous (lin k) := by
  unfold lin
  exact continuous_finsetSum _ fun j _ => continuous_const.mul (continuous_apply j)

theorem lin_deriv (k : Fin n → ℝ) (i : Fin n) (θ : Fin n → ℝ) (t : ℝ) :
    HasDerivAt (fun u => lin k (Function.update θ i u)) (k i) t := by
  have h : HasDerivAt (fun u : ℝ => ∑ j, k j * Function.update θ i u j)
      (∑ j : Fin n, if j = i then k i else 0) t := by
    refine HasDerivAt.fun_sum fun j _ => ?_
    by_cases hj : j = i
    · subst j
      simp only [Function.update_self]
      exact hasDerivAt_const_mul _
    · simp only [Function.update_of_ne hj, ite_eq_right hj]
      exact hasDerivAt_const _ _
  simpa only [lin, sum_ite_eq', mem_univ, ite_true] using h

theorem grad_cont (a g : ℕ) (x w : Fin (d+2) → ℝ) (i : Fin (d+1)) :
    Continuous (grad a g x w i) :=
  lin_cont (fun j : Fin (d+1) => cov a g x w i.succ j.succ)

theorem residual_lin (w : Fin (d+2) → ℝ) (v : Letters d g) (θ : Fin (d+1) → ℝ) :
    residual w (Fin.cons 0 θ) v = lin (fun j => offset w v j.succ) θ := by
  unfold TiltGaussian.residual Moments.evaluation coord
  rw [Conditioned.power_cellEquiv, ← sum_sub_distrib, Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, mul_zero, sub_self, zero_add, lin, offset, sub_mul]

theorem grad_residual (a g : ℕ) (x w : Fin (d+2) → ℝ) (i : Fin (d+1))
    (θ : Fin (d+1) → ℝ) :
    grad a g x w i θ = (a:ℝ) *
      ((∑ v : Letters d g, basisWeight x v *
        (offset w v i.succ * residual w (Fin.cons 0 θ) v)) / total (@basisWeight d g x)) := by
  have ht (j : Fin (d+1)) : cov a g x w i.succ j.succ * θ j =
      (a:ℝ) * (∑ v : Letters d g,
        basisWeight x v * (offset w v i.succ * offset w v j.succ) * θ j) /
          total (@basisWeight d g x) := by
    rw [cov, div_mul_eq_mul_div, mul_assoc, sum_mul]
  unfold grad
  simp_rw [ht]
  rw [← sum_div, ← mul_sum, sum_comm, mul_div_assoc]
  apply congrArg (fun y : ℝ => (a:ℝ) * (y / total (@basisWeight d g x)))
  refine sum_congr rfl fun v _ => ?_
  rw [residual_lin, lin, mul_sum, mul_sum]
  exact sum_congr rfl fun j _ => by ring

theorem energy_deriv (a g : ℕ) (x w : Fin (d+2) → ℝ) (i : Fin (d+1))
    (θ : Fin (d+1) → ℝ) (t : ℝ) :
    HasDerivAt (fun u => (a:ℝ) * quadratic g x w (Function.update θ i u))
      (grad a g x w i (Function.update θ i t)) t := by
  let Y (v : Letters d g) (u : ℝ) := residual w (Fin.cons 0 (Function.update θ i u)) v
  have hY (v : Letters d g) : HasDerivAt (Y v) (offset w v i.succ) t := by
    change HasDerivAt (fun u => residual w (Fin.cons 0 (Function.update θ i u)) v) _ t
    simp_rw [residual_lin]
    exact lin_deriv (fun j => offset w v j.succ) i θ t
  have hd (v : Letters d g) : HasDerivAt
      (fun u => basisWeight x v * (Y v u ^ 2 / 2))
      (basisWeight x v * (offset w v i.succ * Y v t)) t := by
    refine ((((hY v).pow 2).div_const 2).const_mul (basisWeight x v)).congr_deriv ?_
    norm_num
    left
    ring
  have hs : HasDerivAt (fun u => ∑ v : Letters d g, basisWeight x v * (Y v u ^ 2 / 2))
      (∑ v : Letters d g, basisWeight x v * (offset w v i.succ * Y v t)) t :=
    HasDerivAt.fun_sum fun v _ => hd v
  rw [grad_residual]
  exact (hs.div_const (total (@basisWeight d g x))).const_mul (a:ℝ)

end
end FixedRank.Contrast

/-! Relabelling a degree-g letter permutes its exponent coordinates.
When the radii are preserved this leaves its weight unchanged, so the
calibrated means and the covariance inherit the same symmetry. -/
namespace FixedRank.Contrast
open Finset WeightedCycles TiltIntegral Conditioned
open Extraction (basisWeight expandLetter)
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

private theorem weight_relabel {x : Fin (d+2) → ℝ} (π : Equiv.Perm (Fin (d+2)))
    (hx : ∀ i, x (π i) = x i) (v : Letters d g) :
    basisWeight x (relabelLetter π v) = basisWeight x v := by
  unfold basisWeight Extraction.mon
  refine Eq.trans ?_ (Equiv.prod_comp π (fun i => x i ^ expandLetter v i))
  exact prod_congr rfl fun i _ => by rw [expandLetter_relabel, hx]

private theorem offset_relabel {w : Fin (d+2) → ℝ} (π : Equiv.Perm (Fin (d+2)))
    (hw : ∀ i, w (π i) = w i) (v : Letters d g) (i : Fin (d+2)) :
    offset w (relabelLetter π v) i = offset w v (π i) := by
  rw [offset, offset, expandLetter_relabel, hw]

theorem cov_permute (a g : ℕ) {x w : Fin (d+2) → ℝ} (π : Equiv.Perm (Fin (d+2)))
    (hx : ∀ i, x (π i) = x i) (hw : ∀ i, w (π i) = w i) (i j : Fin (d+2)) :
    cov a g x w (π i) (π j) = cov a g x w i j := by
  unfold cov
  apply congrArg (fun y : ℝ => (a : ℝ) * y / total (@basisWeight d g x))
  apply Fintype.sum_equiv (relabelLetter π)
  intro v
  rw [weight_relabel π hx, offset_relabel π hw, offset_relabel π hw]

theorem mean_permute {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (h : Regular a g x c K) (hw : Calibrated g x w)
    (π : Equiv.Perm (Fin (d+2))) (hx : ∀ i, x (π i) = x i) (i : Fin (d+2)) :
    w (π i) = w i := by
  have hp : 0 < Concentration.charSum x g := by
    let v₀ : Letters d g := ⟨fun _ => 0, by simp⟩
    let _ : Nonempty (Letters d g) := ⟨v₀⟩
    rw [← TiltGaussian.total_mass]
    exact sum_pos (fun v _ => hc.trans_le (h.weights v).1) univ_nonempty
  apply mul_right_cancel₀ hp.ne'
  rw [← hw.marks, ← hw.marks, ← TiltGaussian.letter_mark, ← TiltGaussian.letter_mark]
  apply Fintype.sum_equiv (relabelLetter π)
  intro v
  rw [weight_relabel π hx, expandLetter_relabel]

private theorem swap_preserves {x : Fin (d+2) → ℝ} {i j : Fin (d+2)}
    (he : x i = x j) (k : Fin (d+2)) : x (Equiv.swap i j k) = x k := by
  by_cases hi : k = i
  · rw [hi, Equiv.swap_apply_left, he]
  by_cases hj : k = j
  · rw [hj, Equiv.swap_apply_right, he]
  rw [Equiv.swap_apply_of_ne_of_ne hi hj]

theorem equal_mean {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (h : Regular a g x c K) (hw : Calibrated g x w)
    {i j : Fin (d+2)} (he : x i = x j) : w i = w j := by
  simpa only [Equiv.swap_apply_right] using
    mean_permute hc h hw (Equiv.swap i j) (swap_preserves he) j

theorem swap_invariant {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (h : Regular a g x c K) (hw : Calibrated g x w)
    {i j : Fin (d+2)} (he : x i = x j) (k l : Fin (d+2)) :
    cov a g x w (Equiv.swap i j k) (Equiv.swap i j l) = cov a g x w k l :=
  cov_permute a g (Equiv.swap i j) (swap_preserves he)
    (swap_preserves (equal_mean hc h hw he)) k l

end
end FixedRank.Contrast

/-! When the two coordinate means and diagonal covariances coincide,
the difference of the diagonal and mixed entries is half the second
moment of their exponent difference. -/
namespace FixedRank.Contrast
open Finset WeightedCycles Conditioned
open Extraction (basisWeight expandLetter)
open Concentration (Letters)
open Saddle (Cell power)
noncomputable section
variable {d a g : ℕ}

private theorem uniform_square (g : ℕ) {i j : Fin (d+2)} (hij : i ≠ j) :
    (∑ v : Letters d g, ((expandLetter v i : ℝ) - (expandLetter v j : ℝ))^2) =
      2 * (Fintype.card (Letters d g) : ℝ) * Moments.variance (d+2) g := by
  have hn : 2 ≤ d+2 := by omega
  calc
    _ = ∑ k : Cell (d+2) g, ((power k i : ℝ) - (power k j : ℝ))^2 := by
      apply Fintype.sum_equiv (cellEquiv d g)
      intro v
      rw [power_cellEquiv]
    _ = Moments.second g i i - 2 * Moments.second g i j + Moments.second g j j := by
      unfold Moments.second
      rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun k _ => ?_
      ring
    _ = _ := by
      rw [Fintype.card_congr (cellEquiv d g)]
      rw [Moments.second_formula g hn i i, Moments.second_formula g hn i j,
        Moments.second_formula g hn j j, ite_eq_left (rfl : i = i), ite_eq_right hij,
        ite_eq_left (rfl : j = j)]
      ring

private theorem pair_square {x w : Fin (d+2) → ℝ} {i j : Fin (d+2)}
    (ht : total (@basisWeight d g x) ≠ 0) (hw : w i = w j)
    (he : cov a g x w i i = cov a g x w j j) :
    2 * (cov a g x w i i - cov a g x w i j) * total (@basisWeight d g x) =
      (a:ℝ) * ∑ v : Letters d g, basisWeight x v *
        ((expandLetter v i : ℝ) - (expandLetter v j : ℝ))^2 := by
  have h (k l : Fin (d+2)) :
      cov a g x w k l * total (@basisWeight d g x) =
        (a:ℝ) * ∑ v : Letters d g, basisWeight x v * (offset w v k * offset w v l) := by
    rw [cov, div_mul_cancel₀ _ ht]
  rw [show 2 * (cov a g x w i i - cov a g x w i j) =
      cov a g x w i i + cov a g x w j j - 2 * cov a g x w i j by rw [← he]; ring]
  rw [sub_mul, add_mul, mul_assoc (2:ℝ), h, h, h, mul_left_comm (2:ℝ) (a:ℝ),
    ← mul_add, ← mul_sub]
  apply congrArg ((a:ℝ) * ·)
  rw [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  refine sum_congr rfl fun v _ => ?_
  unfold offset
  rw [hw]
  ring

theorem pair_bounds {x w : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (h : TiltIntegral.Regular a g x c K) {i j : Fin (d+2)} (hij : i ≠ j)
    (hw : w i = w j) (he : cov a g x w i i = cov a g x w j j) :
    c * (a:ℝ) * Moments.variance (d+2) g ≤ cov a g x w i i - cov a g x w i j ∧
    cov a g x w i i - cov a g x w i j ≤ (a:ℝ) * (g:ℝ)^2 := by
  let r := @basisWeight d g x
  let D (v : Letters d g) := ((expandLetter v i : ℝ) - (expandLetter v j : ℝ))^2
  let _ : Nonempty (Letters d g) := ⟨⟨fun _ => 0, by simp⟩⟩
  have ht : 0 < total r := sum_pos (fun v _ => hc.trans_le (h.weights v).1) univ_nonempty
  have hN : total r ≤ (Fintype.card (Letters d g) : ℝ) := by
    simpa only [total, r, sum_const, card_univ, nsmul_eq_mul, mul_one] using
      (sum_le_sum (s := univ) fun v _ => (h.weights v).2)
  have hv : 0 ≤ Moments.variance (d+2) g := by unfold Moments.variance; positivity
  have hsq : 2 * (cov a g x w i i - cov a g x w i j) * total r =
      (a:ℝ) * ∑ v, r v * D v := pair_square ht.ne' hw he
  constructor
  · have hl : c * (2 * (Fintype.card (Letters d g) : ℝ) * Moments.variance (d+2) g) ≤
        ∑ v, r v * D v := by
      rw [← uniform_square g hij, mul_sum]
      exact sum_le_sum fun v _ => mul_le_mul_of_nonneg_right (h.weights v).1 (sq_nonneg _)
    have h₁ := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg a : (0:ℝ) ≤ a)
    have h₂ := mul_le_mul_of_nonneg_right hN
      (show 0 ≤ c * (a:ℝ) * Moments.variance (d+2) g by positivity)
    apply (mul_le_mul_iff_left₀ ht).mp
    linarith only [h₁, h₂, hsq]
  · have hu : (∑ v, r v * D v) ≤ total r * (g:ℝ)^2 := by
      rw [total, sum_mul]
      refine sum_le_sum fun v _ => mul_le_mul_of_nonneg_left ?_ (hc.le.trans (h.weights v).1)
      have hb (k : Fin (d+2)) : (expandLetter v k : ℝ) ≤ g :=
        Nat.cast_le.mpr ((slot_le_mass _ k).trans_eq (Extraction.expandLetter_mass v))
      unfold D
      rw [← sq_abs]
      apply pow_le_pow_left₀ (abs_nonneg _)
      exact abs_le.mpr ⟨by linarith only [hb j, Nat.cast_nonneg (α := ℝ) (expandLetter v i)],
        by linarith only [hb i, Nat.cast_nonneg (α := ℝ) (expandLetter v j)]⟩
    have h₁ := mul_le_mul_of_nonneg_left hu (Nat.cast_nonneg a : (0:ℝ) ≤ a)
    have h₂ : 0 ≤ (a:ℝ) * (g:ℝ)^2 * total r := by positivity
    apply (mul_le_mul_iff_left₀ ht).mp
    linarith only [h₁, h₂, hsq]

end
end FixedRank.Contrast
