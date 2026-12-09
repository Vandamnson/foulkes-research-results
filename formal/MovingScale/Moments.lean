import MovingScale.Geometric
import Mathlib.Analysis.Real.Sqrt

/-! A cubic moment bound for the truncated transverse distribution.
The argument also works when the common ratio equals one. -/
namespace FixedRank.MovingScale
open Finset Tilt
noncomputable section

theorem blocks_four {u : ℝ} (hu : 0 < u) (hu1 : u ≤ 1) (n : ℕ) :
    br u n ≤ 4 * br (u^4) n := by
  refine (br_mono hu (show n ≤ 4*n by omega)).trans ?_
  induction n with
  | zero => simp [br]
  | succ n ih =>
    have h4 : br u 4 ≤ 4 := by
      unfold br
      simpa using (sum_le_sum (s:=range 4) (f:=fun j => u^j) (g:=fun _ => (1:ℝ))
        fun _ _ => pow_le_one₀ hu.le hu1)
    rw [Nat.mul_succ,br_add,br_add,show br (u^4) 1 = 1 by simp [br],mul_one,
      mul_add, pow_mul, mul_comm 4 ((u^4)^n)]
    exact add_le_add ih (mul_le_mul_of_nonneg_left h4 (by positivity))

theorem term_le {u : ℝ} (hu : 0 < u) (hu1 : u ≤ 1) {j n : ℕ} (hj : j ≤ n) :
    (j:ℝ)*u^j ≤ br u n :=
  (BinaryTilt.br_floor hu hu1 (le_refl j)).trans (br_mono hu hj)

theorem cubic_root_bound (u : ℝ) (hu0 : 0 < u) (hu1 : u ≤ 1) (n : ℕ) :
    ∑ j ∈ range n, (j : ℝ) ^ 3 * (u ^ 4) ^ j ≤ (4 * br (u ^ 4) n) ^ 4 := by
  have hS0 : 0 ≤ br u n := by
    unfold br
    exact sum_nonneg fun i _ => pow_nonneg hu0.le i
  calc ∑ j ∈ range n, (j : ℝ) ^ 3 * (u ^ 4) ^ j
      = ∑ j ∈ range n, ((j : ℝ) * u ^ j) ^ 3 * u ^ j := by
        refine sum_congr rfl fun j _ => ?_
        rw [← pow_mul, Nat.mul_comm 4 j, pow_mul]
        ring
    _ ≤ ∑ j ∈ range n, (br u n) ^ 3 * u ^ j := by
        refine sum_le_sum fun j hj => ?_
        exact mul_le_mul_of_nonneg_right
          (pow_le_pow_left₀
            (mul_nonneg (Nat.cast_nonneg j) (pow_nonneg hu0.le j))
            (term_le hu0 hu1 (mem_range.mp hj).le) 3)
          (pow_nonneg hu0.le j)
    _ = (br u n) ^ 4 := by
        rw [← mul_sum]
        show br u n ^ 3 * br u n = br u n ^ 4
        ring
    _ ≤ (4 * br (u ^ 4) n) ^ 4 := pow_le_pow_left₀ hS0 (blocks_four hu0 hu1 n) 4

theorem cubic {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (n : ℕ) :
    ∑ j ∈ range n, (j : ℝ) ^ 3 * t ^ j ≤ (4 * br t n) ^ 4 := by
  have h1 : Real.sqrt (Real.sqrt t) ^ 2 = Real.sqrt t :=
    Real.sq_sqrt (Real.sqrt_nonneg t)
  have h2 : Real.sqrt t ^ 2 = t := Real.sq_sqrt ht.le
  have hu4 : Real.sqrt (Real.sqrt t) ^ 4 = t := by
    calc Real.sqrt (Real.sqrt t) ^ 4 = (Real.sqrt (Real.sqrt t) ^ 2) ^ 2 := by ring
      _ = t := by rw [h1, h2]
  have hu0 : 0 < Real.sqrt (Real.sqrt t) :=
    Real.sqrt_pos.mpr (Real.sqrt_pos.mpr ht)
  have hs1 : Real.sqrt t ≤ 1 :=
    calc Real.sqrt t ≤ Real.sqrt 1 := Real.sqrt_le_sqrt ht1
      _ = 1 := Real.sqrt_one
  have hu1 : Real.sqrt (Real.sqrt t) ≤ 1 :=
    calc Real.sqrt (Real.sqrt t) ≤ Real.sqrt 1 := Real.sqrt_le_sqrt hs1
      _ = 1 := Real.sqrt_one
  have := cubic_root_bound (Real.sqrt (Real.sqrt t)) hu0 hu1 n
  rwa [hu4] at this

end

end FixedRank.MovingScale
