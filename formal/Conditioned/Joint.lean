import Conditioned.Count
import Conditioned.Normalize
import Conditioned.Tilted
import Extraction.Signed

/-! The geometric product on all degree-g monomials. Extracting the outer
count recovers exactly the tilted ordinary character, with its normalization.
The choice of count parameter is free inside the open unit interval. -/
namespace FixedRank.Conditioned
open Finset Extraction Concentration
noncomputable section
variable {d g a : ℕ}

def weightParam (z : ℝ) (x : Fin (d+2) → ℝ) (v : Letters d g) := z * basisWeight x v

def prefactor (g : ℕ) (z : ℝ) (x : Fin (d+2) → ℝ) : ℝ :=
  ∏ v : Letters d g, (1 - weightParam z x v)

def joint (g : ℕ) (z : ℝ) (x φ : Fin (d+2) → ℝ) (t : ℝ) : ℂ :=
  ∏ v : Letters d g, rarePhi (weightParam z x v / (1-weightParam z x v))
    (wave t * phase φ (expandLetter v))

def countWave (a : ℕ) (t : ℝ) := Complex.exp (-(a:ℂ)*Complex.I*(t:ℂ))

def countSlice (a g : ℕ) (z : ℝ) (x φ : Fin (d+2) → ℝ) : ℂ :=
  mean (fun t => joint g z x φ t * countWave a t)

theorem weightParam_bounds {z : ℝ} {x : Fin (d+2) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (v : Letters d g) :
    0 < weightParam z x v ∧ weightParam z x v < 1 := by
  obtain ⟨hb,hb'⟩ := basis_bounds x hx v
  exact ⟨mul_pos hz hb, (mul_le_of_le_one_right hz.le hb').trans_lt hz'⟩

theorem prefactor_pos (g : ℕ) {z : ℝ} {x : Fin (d+2) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) : 0 < prefactor g z x :=
  prod_pos fun v _ => sub_pos.mpr (weightParam_bounds hz hz' hx v).2

def tiltedWeight (z : ℝ) (x φ : Fin (d+2) → ℝ) (v : Letters d g) : ℂ :=
  (z:ℂ)*(basisWeight x v:ℂ)*phase φ (expandLetter v)

theorem tiltedWeight_norm (φ : Fin (d+2) → ℝ) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (v : Letters d g) :
    ‖tiltedWeight z x φ v‖ < 1 := by
  have hp := weightParam_bounds hz hz' hx v
  unfold weightParam at hp
  rw [tiltedWeight, norm_mul, phase_norm, mul_one, ← Complex.ofReal_mul,
    Complex.norm_of_nonneg hp.1.le]
  exact hp.2

theorem joint_factor (g : ℕ) (φ : Fin (d+2) → ℝ) (t : ℝ) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    joint g z x φ t = (prefactor g z x : ℂ) *
      ∏ v : Letters d g, (1 - tiltedWeight z x φ v * wave t)⁻¹ := by
  rw [joint, prefactor, Complex.ofReal_prod, ← prod_mul_distrib]
  refine prod_congr rfl fun v _ => ?_
  rw [geometric_factor _ (weightParam_bounds hz hz' hx v).2]
  have he : (weightParam z x v : ℂ)*(wave t * phase φ (expandLetter v)) =
      tiltedWeight z x φ v * wave t := by
    rw [weightParam, Complex.ofReal_mul, tiltedWeight]
    ring
  rw [he]

theorem count_slice_eq (a g : ℕ) (φ : Fin (d+2) → ℝ) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    countSlice a g z x φ = ((prefactor g z x * z^a : ℝ) : ℂ) * tiltedCharacter a g x φ := by
  let w := @tiltedWeight d g z x φ
  let : Nonempty (Letters d g) := ⟨⟨fun _ => 0,by simp⟩⟩
  have h := mean_product w (tiltedWeight_norm φ hz hz' hx) a
  have ht : cChar w a = (z : ℂ)^a * tiltedCharacter a g x φ := cChar_tilted z x φ a g
  have hm (c : ℂ) (f : ℝ → ℂ) : mean (fun t => c*f t) = c*mean f := by
    rw [mean, mean, intervalIntegral.integral_const_mul, mul_div_assoc]
  unfold countSlice countWave
  simp_rw [fun t => joint_factor g φ t hz hz' hx, mul_assoc (prefactor g z x : ℂ)]
  rw [hm]
  change (prefactor g z x : ℂ) * mean (fun t => (∏ i, (1 - w i * wave t)⁻¹) *
    Complex.exp (-(a:ℂ)*Complex.I*(t:ℂ))) = _
  rw [h, ht, Complex.ofReal_mul, Complex.ofReal_pow, mul_assoc]

theorem tilted_zero (a g : ℕ) (x : Fin (d+2) → ℝ) :
    tiltedCharacter a g x 0 = (H a g x : ℂ) := by
  simp only [tiltedCharacter, phase_zero, mul_one, H, charSum, Complex.ofReal_sum]

def countMass (a g : ℕ) (z : ℝ) (x : Fin (d+2) → ℝ) : ℝ := (countSlice a g z x 0).re

theorem count_mass_eq (a g : ℕ) {z : ℝ} {x : Fin (d+2) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    countMass a g z x = prefactor g z x * z^a * H a g x := by
  rw [countMass, count_slice_eq a g 0 hz hz' hx, tilted_zero, ← Complex.ofReal_mul, Complex.ofReal_re]

theorem count_mass_pos (a g : ℕ) {z : ℝ} {x : Fin (d+2) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) : 0 < countMass a g z x := by
  rw [count_mass_eq a g hz hz' hx]
  exact mul_pos (mul_pos (prefactor_pos g hz hz' hx) (pow_pos hz a)) (H_pos a g x (fun i => (hx i).1))

end
end FixedRank.Conditioned
