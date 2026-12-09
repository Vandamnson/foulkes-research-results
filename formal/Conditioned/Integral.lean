import Conditioned.Joint
import Coupling.WeylIntegral

/-! Exact joint extraction of the outer count and every independent row.
The first angle in the iterated average is the count angle. Dividing by
the count mass gives the normalized ordinary Schur coefficient. -/
namespace FixedRank.Conditioned
open Finset Extraction Coupling
noncomputable section
variable {d a g : ℕ}

def integrand (a g : ℕ) (l : Shape (d+1)) (z : ℝ) (x : Fin (d+2) → ℝ)
    (ψ : Fin (d+2) → ℝ) : ℂ :=
  let φ : Fin (d+2) → ℝ := Fin.cons 0 (Fin.tail ψ)
  joint g z x φ (ψ 0) * countWave a (ψ 0) * weylFactor x φ * (phase φ l)⁻¹

def integral (a g : ℕ) (l : Shape (d+1)) (z : ℝ) (x : Fin (d+2) → ℝ) : ℂ :=
  average (d+2) (integrand a g l z x)

theorem integrate_count (a g : ℕ) (l : Shape (d+1)) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (θ : Fin (d+1) → ℝ) :
    mean (fun t => integrand a g l z x (Fin.cons t θ)) =
      ((prefactor g z x * z^a : ℝ) : ℂ) * signedFunction a g l x θ := by
  have hmul (F : ℝ → ℂ) (A : ℂ) : mean (fun t => F t * A) = mean F * A := by
    unfold mean
    rw [intervalIntegral.integral_mul_const, div_mul_eq_mul_div]
  simp only [integrand, Fin.tail_cons, Fin.cons_zero]
  rw [hmul, hmul]
  let φ : Fin (d+2) → ℝ := Fin.cons 0 θ
  change countSlice a g z x φ * weylFactor x φ * (phase φ l)⁻¹ = _
  rw [count_slice_eq a g φ hz hz' hx, mul_assoc, mul_assoc, ← mul_assoc (tiltedCharacter a g x φ)]
  rfl

theorem joint_integral {l : Shape (d+1)} (hl : IsShape a g l) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    integral a g l z x = ((prefactor g z x * z^a : ℝ) : ℂ) * ((mon x l : ℂ) * (coeff a g l : ℂ)) := by
  change average (d+1) (fun θ => mean (fun t => integrand a g l z x (Fin.cons t θ))) = _
  simp_rw [integrate_count a g l hz hz' hx]
  rw [average_const_mul, signed_integral hl x (fun i => (hx i).1)]

theorem normalized_joint {l : Shape (d+1)} (hl : IsShape a g l) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    (integral a g l z x).re / countMass a g z x = density a g l x := by
  have hc := mul_pos (prefactor_pos g hz hz' hx) (pow_pos hz a)
  rw [joint_integral hl hz hz' hx, ← Complex.ofReal_intCast, ← Complex.ofReal_mul,
    ← Complex.ofReal_mul, Complex.ofReal_re, count_mass_eq a g hz hz' hx,
    mul_div_mul_left _ _ hc.ne']
  rfl

theorem joint_compare {l : Shape (d+1)} (hl : IsShape a g l) {z w : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hw : 0 < w) (hw' : w < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) :
    Compare a g l ↔
      (integral a g l z x).re / countMass a g z x * H a g x ≤
      (integral g a l w x).re / countMass g a w x * H g a x := by
  have hlt : IsShape g a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [normalized_joint hl hz hz' hx, normalized_joint hlt hw hw' hx]
  exact compare_iff_scaled x (fun i => (hx i).1) l

end
end FixedRank.Conditioned
