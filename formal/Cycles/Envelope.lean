import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Elementary exponential envelope bounds: a power of a quantity bounded by
`1 - c + ρ` is controlled by `exp K * exp (-(a * c))` whenever `a * ρ ≤ K`,
together with the arithmetic scale estimate used to supply such a `K`. -/

namespace FixedRank.Cycles

theorem envelope_pow (a : ℕ) {q c K ρ : ℝ} (hq : 0 ≤ q) (h : q ≤ 1 - c + ρ)
    (hK : (a : ℝ) * ρ ≤ K) : q ^ a ≤ Real.exp K * Real.exp (-((a : ℝ) * c)) := by
  have h1 : q ≤ Real.exp (ρ - c) := by
    have hexp := Real.add_one_le_exp (ρ - c)
    linarith
  have h2 : q ^ a ≤ Real.exp (ρ - c) ^ a := pow_le_pow_left₀ hq h1 a
  rw [← Real.exp_nat_mul] at h2
  rw [← Real.exp_add]
  refine h2.trans (Real.exp_le_exp.mpr ?_)
  rw [mul_sub]
  linarith

theorem geometric_scale (a : ℕ) {M K : ℝ} (hM : 0 < M) (h : 4 * (a : ℝ) ^ 2 ≤ K * M) :
    (a : ℝ) * (4 * (a : ℝ) / M) ≤ K := by
  have hrw : (a : ℝ) * (4 * (a : ℝ) / M) = 4 * (a : ℝ) ^ 2 / M := by ring
  rw [hrw, div_le_iff₀ hM]
  exact h

end FixedRank.Cycles

