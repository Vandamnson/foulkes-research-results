import RareCells.Reweight
import Extraction.Factor

/-! Convert the finite signed combination of shifted atoms into the Weyl
integral on the actual radius torus. All angles and all radii are retained. -/
namespace FixedRank.Coupling
open Finset Extraction
noncomputable section
variable {ι : Type*} {n : ℕ}

private theorem average_zero' : average n (fun _ => (0 : ℂ)) = 0 := by
  simpa only [zero_mul] using average_const_mul (r := n) 0 (fun _ => (0 : ℂ))

private theorem average_add' {F G : (Fin n → ℝ) → ℂ} (hF : Continuous F) (hG : Continuous G) :
    average n (fun θ => F θ + G θ) = average n F + average n G := by
  have h := average_sub hF (continuous_const.mul hG :
    Continuous (fun θ => (-1 : ℂ) * G θ))
  change average n (fun x => F x - (-1 : ℂ) * G x) =
    average n F - average n (fun x => (-1 : ℂ) * G x) at h
  rw [average_const_mul] at h
  simpa only [neg_one_mul, sub_neg_eq_add] using h

theorem average_finsetSum {κ : Type*} (s : Finset κ) (F : κ → (Fin n → ℝ) → ℂ)
    (hF : ∀ j, Continuous (F j)) :
    average n (fun θ => ∑ j ∈ s, F j θ) = ∑ j ∈ s, average n (F j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp only [sum_empty, average_zero']
  | insert j s hj ih =>
    simp only [sum_insert hj]
    rw [average_add' (hF j) (continuous_finsetSum s (fun i _ => hF i)), ih]

def weylFactor (r θ : Fin n → ℝ) : ℂ :=
  ∏ j : Fin n, ∏ i ∈ univ.filter (· < j), (1 - torusPoint r θ j / torusPoint r θ i)

theorem shiftMode_factor (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) (θ : Fin n → ℝ) :
    shiftMode (shiftedIndex ω σ) θ =
      (phase θ (fun i => i.val) / phase θ (fun i => (σ i).val)) * (phase θ ω)⁻¹ := by
  simp only [shiftMode, phase, div_eq_mul_inv, ← prod_inv_distrib, ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  simp only [shiftedIndex, Int.cast_sub, Int.cast_add, Int.cast_natCast,
    ← Complex.exp_nat_mul, ← Complex.exp_neg, ← Complex.exp_add]
  apply congrArg Complex.exp
  ring

private theorem radius_phase_ratio (r θ : Fin n → ℝ) (σ : Equiv.Perm (Fin n)) :
    (((∏ i, r i ^ i.val) / ∏ i, r i ^ (σ i).val : ℝ) : ℂ) *
        (phase θ (fun i => i.val) / phase θ (fun i => (σ i).val)) =
      (∏ i, torusPoint r θ i ^ i.val) / ∏ i, torusPoint r θ i ^ (σ i).val := by
  simp only [Complex.ofReal_div, Complex.ofReal_prod, Complex.ofReal_pow,
    phase, torusPoint, mul_pow, prod_mul_distrib, div_mul_div_comm]

private theorem weighted_shift (ω : Fin n → ℕ) (r θ : Fin n → ℝ) (σ : Equiv.Perm (Fin n)) :
    (weylRadius r σ : ℂ) * shiftMode (shiftedIndex ω σ) θ =
      (((Equiv.Perm.sign σ : ℤ) : ℂ) * (∏ i, torusPoint r θ i ^ i.val) /
        ∏ i, torusPoint r θ i ^ (σ i).val) * (phase θ ω)⁻¹ := by
  rw [weylRadius_eq_div, Complex.ofReal_mul, Complex.ofReal_intCast, shiftMode_factor]
  rw [← mul_assoc, mul_assoc (((Equiv.Perm.sign σ : ℤ) : ℂ)) _ _, radius_phase_ratio,
    mul_div_assoc]

theorem weyl_shift_sum (ω : Fin n → ℕ) (r : Fin n → ℝ) (hr : ∀ i, 0 < r i) (θ : Fin n → ℝ) :
    (∑ σ, (weylRadius r σ : ℂ) * shiftMode (shiftedIndex ω σ) θ) =
      weylFactor r θ * (phase θ ω)⁻¹ := by
  have hn (i) : torusPoint r θ i ≠ 0 :=
    mul_ne_zero (Complex.ofReal_ne_zero.mpr (hr i).ne') (Complex.exp_ne_zero _)
  simp_rw [weighted_shift]
  rw [← sum_mul]
  exact congrArg (fun D => D * (phase θ ω)⁻¹) (weyl_denominator (torusPoint r θ) hn)

theorem actualSigned_average (S : Finset ι) (m : ι → ℝ) (f : ι → (Fin n → ℝ) → ℂ)
    (ω : Fin n → ℕ) (r : Fin n → ℝ) (hr : ∀ i, 0 < r i) (hm : ∀ i ∈ S, 0 ≤ m i)
    (hf : ∀ i ∈ S, Continuous (f i)) (hd : ∀ i ∈ S, ∀ θ, ‖f i θ‖ ≤ 1) :
    actualSigned S m f ω r =
      (average n (fun θ => mixedGeom S m f θ * weylFactor r θ * (phase θ ω)⁻¹)).re := by
  let L (σ : Equiv.Perm (Fin n)) (θ : Fin n → ℝ) :=
    (weylRadius r σ : ℂ) * (mixedGeom S m f θ * shiftMode (shiftedIndex ω σ) θ)
  have hC (σ) : Continuous (L σ) := continuous_const.mul
    ((mixedGeom_continuous S m f hm hf hd).mul (shiftMode_continuous (shiftedIndex ω σ)))
  have hp (θ : Fin n → ℝ) : (∑ σ, L σ θ) = mixedGeom S m f θ * weylFactor r θ * (phase θ ω)⁻¹ := by
    calc
      _ = mixedGeom S m f θ * ∑ σ, (weylRadius r σ : ℂ) * shiftMode (shiftedIndex ω σ) θ := by
        rw [mul_sum]
        exact sum_congr rfl fun σ _ => by dsimp only [L]; ring
      _ = _ := by rw [weyl_shift_sum ω r hr θ, mul_assoc]
  calc
    _ = (∑ σ, (weylRadius r σ : ℂ) * mixedAtom S m f (shiftedIndex ω σ)).re := by
      simp only [actualSigned, Complex.re_sum, Complex.mul_re, Complex.ofReal_re,
        Complex.ofReal_im, zero_mul, sub_zero]
    _ = (average n (fun θ => ∑ σ, L σ θ)).re := by
      rw [average_finsetSum univ L hC]
      apply congrArg Complex.re
      exact sum_congr rfl fun σ _ => (average_const_mul (weylRadius r σ : ℂ)
        (fun θ => mixedGeom S m f θ * shiftMode (shiftedIndex ω σ) θ)).symm
    _ = _ := congrArg (fun F => (average n F).re) (funext hp)

end
end FixedRank.Coupling
