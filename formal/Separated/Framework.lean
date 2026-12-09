import Separated.Weyl
import TiltIntegral.Error
import TiltMean.Calibration
import Weighted.Scale
import Extraction.Signed

/-! Uniform bounds on the normalized Weyl multiplier and its deviation
from one on the scale of the Fourier integral. -/
namespace FixedRank.Separated
open Finset Conditioned Decay Weighted TiltIntegral
open Extraction (phase)
noncomputable section
variable {d a g : ℕ}

def amp (d : ℕ) : ℝ := 2 ^ pairs (d+2)
def drift (d : ℕ) : ℝ := (pairs (d+2):ℝ) * amp d

theorem amp_pos (d : ℕ) : 0 < amp d := by unfold amp; positivity
theorem drift_nonneg (d : ℕ) : 0 ≤ drift d :=
  mul_nonneg (Nat.cast_nonneg _) (amp_pos d).le

def U (x : Fin (d+2) → ℝ) (l : Shape (d+1)) (θ : Fin (d+1) → ℝ) :=
  perturb x (Fin.cons 0 θ) * (phase (Fin.cons 0 θ) l)⁻¹

def V (x : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) :=
  perturb x (Fin.cons 0 θ) - 1

theorem controlled {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    {ε : ℝ} (he : 0 ≤ ε) (he1 : ε ≤ 1) (hg : Gap x (scale d a g) ε)
    (l : Shape (d+1)) :
    Controlled a g (pairs (d+2)) (amp d) (U x l) ∧
    Controlled a g (1+pairs (d+2)) (ε * drift d) (V x) := by
  have aux (θ : Fin (d+1) → ℝ) :
      ‖U x l θ‖ ≤ amp d * poly (pairs (d+2)) (scale d a g * radius θ) ∧
      ‖V x θ‖ ≤ ε * drift d * poly (1+pairs (d+2)) (scale d a g * radius θ) := by
    let y := scale d a g * radius θ
    have hs : 0 ≤ scale d a g := by unfold scale; positivity
    have hy : 0 ≤ y := mul_nonneg hs (radius_nonneg θ)
    have hφ (i : Fin (d+2)) : |(Fin.cons 0 θ : Fin (d+2) → ℝ) i| ≤ radius θ := by
      refine Fin.cases ?_ (fun j => ?_) i
      · simpa only [Fin.cons_zero, abs_zero] using radius_nonneg θ
      · simpa only [Fin.cons_succ] using radius_le θ j
    obtain ⟨h₁,h₂⟩ := perturb_bounds hx ho hs he hg (radius_nonneg θ) _ hφ
    have hbase : 1 + ε*y ≤ 2 * (1+y^2) := by
      have ht := mul_le_of_le_one_left hy he1
      nlinarith [sq_nonneg (y-1)]
    have hp : (1 + ε*y)^pairs (d+2) ≤ amp d * poly (pairs (d+2)) y := by
      unfold amp poly
      rw [← mul_pow]
      exact pow_le_pow_left₀ (by positivity) hbase _
    constructor
    · rw [U, norm_mul, norm_inv, phase_norm, inv_one, mul_one]
      exact h₁.trans hp
    · refine h₂.trans ?_
      change (pairs (d+2):ℝ) * (ε*y) * (1 + ε*y)^pairs (d+2) ≤
        ε * drift d * poly (1+pairs (d+2)) y
      rw [poly_add, drift]
      refine (mul_le_mul (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
        (poly_one y) he) (Nat.cast_nonneg _)) hp (by positivity)
          (mul_nonneg (Nat.cast_nonneg _) (mul_nonneg he (poly_nonneg _ _)))).trans ?_
      exact le_of_eq (by ring)
  exact ⟨fun θ _ => (aux θ).1,fun θ _ => (aux θ).2⟩

end
end FixedRank.Separated

/-! Row separation implies separation of the calibrated radii on the
angular scale of the weighted integral. -/
namespace FixedRank.Separated
open Concentration Decay Weighted TiltIntegral
noncomputable section
variable {d a g : ℕ}

theorem rows_gap {ε : ℝ} {x w : Fin (d+2) → ℝ} {l : Shape (d+1)}
    (ha : 1 ≤ a) (hg : d+2 ≤ g) (he : 0 < ε)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (hw : Calibrated g x w) (hwl : ∀ i, (a:ℝ) * w i = (l i:ℝ))
    (hl : StrictAnti l)
    (hrows : ∀ i j, i < j →
      2 * (factor d:ℝ) * (g:ℝ) * Real.sqrt a ≤ ε * ((l i:ℝ) - l j)) :
    Gap x (scale d a g) ε ∧ StrictAnti x := by
  have ha' : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hg' : 0 < (g:ℝ) := Nat.cast_pos.mpr (by omega)
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  have h0 : ∀ i, 0 ≤ x i := fun i => (hx i).1.le
  have hp : 0 < charSum x g := by
    have hm : Monotone (charSum x) := monotone_nat_of_le_succ (TiltMean.insert_unit h0 hx0)
    have h := hm (Nat.zero_le g)
    rw [charSum_zero] at h
    exact zero_lt_one.trans_le h
  have ho : StrictAnti x := by
    intro i j hij
    by_contra! h
    have hm := TiltMean.marked_order h0 h g
    rw [hw.marks, hw.marks] at hm
    have hle := mul_le_mul_of_nonneg_left (le_of_mul_le_mul_right hm hp) ha'.le
    rw [hwl i, hwl j] at hle
    exact (Nat.cast_lt.mpr (hl hij)).not_ge hle
  refine ⟨?_, ho⟩
  intro i j hij
  have hq := (div_lt_one (hx i).1).mpr (ho hij)
  have hmark := TiltMean.gap_control h0 (div_nonneg (h0 j) (h0 i)) hq.le
    (div_mul_cancel₀ (x j) (hx i).1.ne').symm g
  rw [hw.marks, hw.marks, ← sub_mul] at hmark
  have hd := mul_le_mul_of_nonneg_left (le_of_mul_le_mul_right hmark hp) ha'.le
  rw [mul_sub, hwl i, hwl j] at hd
  have hwidth : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg)
  have hδ := sub_nonneg.mpr hq.le
  apply le_of_mul_le_mul_right _ (show 0 < (factor d:ℝ) * g * Real.sqrt a by positivity)
  calc
    _ = 2 * (factor d:ℝ) * g * Real.sqrt a := by ring
    _ ≤ ε * ((l i:ℝ) - l j) := hrows i j hij
    _ ≤ ε * ((a:ℝ) * ((1 - x j / x i) * (g:ℝ)^2)) :=
      mul_le_mul_of_nonneg_left hd he.le
    _ = ε * (Real.sqrt a)^2 * (1 - x j / x i) * g * g := by
      rw [Real.sq_sqrt ha'.le]
      ring
    _ ≤ ε * (Real.sqrt a)^2 * (1 - x j / x i) * g * ((factor d:ℝ) * width d g) :=
      mul_le_mul_of_nonneg_left hwidth (by positivity)
    _ = _ := by unfold scale; ring

end
end FixedRank.Separated

/-! Comparing the angular scales in the two orders of plethysm allows
one separation hypothesis on the radii to be used on both sides. -/
namespace FixedRank.Separated
open Weighted Decay
variable {d a b A n : ℕ}

theorem scale_transfer (ha : 1 ≤ a) (hab : a ≤ b) (hd : d+2 ≤ a) (hba : b ≤ A*a) :
    scale d b a ≤ ((A:ℝ)+1) * scale d a b ∧
    scale d a b ≤ ((A:ℝ)+1) * (factor d:ℝ) * scale d b a := by
  have ha' : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hs : Real.sqrt b ≤ ((A:ℝ)+1) * Real.sqrt a := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    rw [mul_pow, Real.sq_sqrt ha'.le]
    have hb : (b:ℝ) ≤ (A:ℝ) * a := by exact_mod_cast hba
    refine hb.trans (mul_le_mul_of_nonneg_right ?_ ha'.le)
    nlinarith only [Nat.cast_nonneg (α := ℝ) A, sq_nonneg (A:ℝ)]
  have hw : (width d a:ℝ) ≤ width d b :=
    Nat.cast_le.mpr (Nat.div_le_div_right hab)
  have hw' : (width d b:ℝ) ≤ ((A:ℝ)+1) * (factor d:ℝ) * (width d a:ℝ) := by
    rw [mul_assoc]
    have hb : width d b ≤ (A+1) * (factor d * width d a) :=
      (Nat.div_le_self b (d+2)).trans (hba.trans
        (Nat.mul_le_mul (Nat.le_succ A) ((Nat.le_succ a).trans (width_cover hd))))
    exact_mod_cast hb
  unfold scale
  constructor
  · exact (mul_le_mul hw hs (Real.sqrt_nonneg _) (Nat.cast_nonneg _)).trans_eq
      (mul_left_comm _ _ _)
  · exact (mul_le_mul hw' (Real.sqrt_le_sqrt (Nat.cast_le.mpr hab))
      (Real.sqrt_nonneg _) (by positivity)).trans_eq (mul_assoc _ _ _)

theorem gap_transfer (ha : 1 ≤ a) (hab : a ≤ b) (hd : d+2 ≤ a) (hba : b ≤ A*a)
    {x : Fin n → ℝ} {ε : ℝ} (he : 0 < ε) (hg : Gap x (scale d b a) ε) :
    Gap x (scale d a b) (((A:ℝ)+1)*ε) := by
  intro i j hij
  have h := hg i j hij
  have hp : 0 < 1 - x j / x i :=
    pos_of_mul_pos_right (zero_lt_two.trans_le h) (mul_pos he (scale_pos (ha.trans hab) hd)).le
  refine h.trans (mul_le_mul_of_nonneg_right ?_ hp.le)
  exact (mul_le_mul_of_nonneg_left (scale_transfer ha hab hd hba).1 he.le).trans_eq
    (by ring)

end FixedRank.Separated

/-! Remove the common positive value of the Weyl denominator at zero
from the two signed coefficients. -/
namespace FixedRank.Separated
open Finset Coupling Extraction Conditioned TiltIntegral
noncomputable section
variable {d a g : ℕ}

def integrand (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  tiltedCharacter a g x (Fin.cons 0 θ) * U x l θ

def value (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ) : ℝ :=
  (average (d+1) (integrand a g l x)).re

theorem signed_eq {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    (a g : ℕ) (l : Shape (d+1)) :
    signedFunction a g l x = fun θ => (baseline x:ℂ) * integrand a g l x θ := by
  funext θ
  let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
  change tiltedCharacter a g x φ * weylFactor x φ * (phase φ l)⁻¹ = _
  rw [perturb_eq hx ho]
  unfold integrand U φ
  ring

theorem integrand_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    (a g : ℕ) (l : Shape (d+1)) : Continuous (integrand a g l x) := by
  have hn := Complex.ofReal_ne_zero.mpr (baseline_pos hx ho).ne'
  have e : integrand a g l x = fun θ => (baseline x:ℂ)⁻¹ * signedFunction a g l x θ := by
    rw [signed_eq hx ho]
    funext θ
    exact (inv_mul_cancel_left₀ hn _).symm
  rw [e]
  exact continuous_const.mul (signed_continuous a g l x hx)

theorem value_eq {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    {l : Shape (d+1)} (hl : IsShape a g l) :
    baseline x * value a g l x = mon x l * (coeff a g l:ℝ) := by
  have h := signed_integral hl x hx
  rw [signed_eq hx ho, average_const_mul] at h
  have he := congrArg Complex.re h
  simpa only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero,
    ← Complex.ofReal_intCast, value] using he

theorem compare_values {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    {l : Shape (d+1)} (hl : IsShape a g l)
    (h : value a g l x < value g a l x) : coeff a g l < coeff g a l := by
  have ht : IsShape g a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a g)⟩
  have hv := mul_lt_mul_of_pos_left h (baseline_pos hx ho)
  rw [value_eq hx ho hl, value_eq hx ho ht] at hv
  exact_mod_cast (mul_lt_mul_iff_right₀ (mon_pos x l hx)).mp hv

theorem perturb_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) :
    Continuous (fun θ : Fin (d+1) → ℝ => perturb x (Fin.cons 0 θ)) := by
  have h (i : Fin (d+2)) :
      Continuous (fun θ : Fin (d+1) → ℝ => torusPoint x (Fin.cons 0 θ) i) :=
    continuous_const.mul (wave_continuous.comp ((continuous_apply i).comp continuous_anchor))
  unfold perturb
  refine continuous_finsetProd _ fun p _ => ?_
  unfold multiplier
  refine (continuous_const.sub ((h p.1).div (h p.2) ?_)).div_const _
  intro θ
  exact mul_ne_zero (Complex.ofReal_ne_zero.mpr (hx _).ne') (Complex.exp_ne_zero _)

end
end FixedRank.Separated
