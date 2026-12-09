import EdgeProfile.Split
import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform

/-! Complete the square in the two remaining variables. -/
namespace FixedRank.EdgeProfile
open CompactEdge EdgeNormal MeasureTheory Finset
noncomputable section

theorem plane (a : ℕ) (z t u v : ℝ) :
    quad a z 1 t u 0 v =
    quad a z 1 t 1 0 0 * u^2 +
      2 * tri a (fun i j => variance (weight z 1 t i j) * (j:ℝ)) * u * v +
      quad a z 1 t 0 0 1 * v^2 := by
  unfold quad tri angle
  simp only [mul_sum,sum_mul,← sum_add_distrib]
  refine sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => ?_
  ring

theorem marginal {Q : ℝ → ℝ → ℝ} {A B C : ℝ}
    (he : ∀ u v, Q u v = A*u^2+2*B*u*v+C*v^2)
    (ha : 0 < A) (hq : ∀ u, 0 < Q u 1) :
    0 < ∫ v : ℝ, ∫ u : ℝ, Real.exp (-Q u v/2) := by
  have hsplit (u v : ℝ) :
      -Q u v/2 = -(A/2)*(u+B/A*v)^2 + -(Q (-B/A) 1/2)*v^2 := by
    rw [he,he]
    field_simp
    ring
  have hinner (v : ℝ) :
      (∫ u : ℝ, Real.exp (-Q u v/2)) =
      Real.sqrt (Real.pi/(A/2))*Real.exp (-(Q (-B/A) 1/2)*v^2) := by
    simp_rw [hsplit,Real.exp_add]
    rw [integral_mul_const,integral_add_right_eq_self
      (fun x : ℝ => Real.exp (-(A/2)*x^2)),integral_gaussian]
  simp_rw [hinner]
  rw [integral_const_mul,integral_gaussian]
  have hp := hq (-B/A)
  positivity

theorem plane_pos {a : ℕ} (ha : 2 ≤ a) {z t ε : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) :
    0 < ∫ v : ℝ, ∫ u : ℝ, Real.exp (-quad a z 1 t u 0 v/2) := by
  have hε1 := hzt.trans ((mul_le_of_le_one_right hz.le ht1).trans hz1.le)
  have h := EdgeWall.lower ha hz hz1 zero_lt_one le_rfl ht ht1 hε
    (by simpa only [one_pow] using hε1) hzt
  have hap : 0 < a := by omega
  refine marginal (Q:=fun u v => quad a z 1 t u 0 v) (plane a z t) ?_ ?_
  · exact lt_of_lt_of_le (by positivity) (h 1 0 0)
  · intro u
    exact lt_of_lt_of_le (by positivity) (h u 0 1)

end
end FixedRank.EdgeProfile
