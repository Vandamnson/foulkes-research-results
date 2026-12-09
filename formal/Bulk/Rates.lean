import Bulk.Line

/-! Bounds before averaging the radii. The off-line cells may have
any number of transverse coordinates. Each transverse vector indexes
one truncated geometric line. Only the bound on their total expected
count and the second moment equation are used. -/
namespace FixedRank.BulkCheck
open Finset Real
noncomputable section
variable {ι : Type*} {a : ℕ} {K u v B D : ℝ}

def countLine (a : ℕ) (u v : ℝ) := ∑ i ∈ range (a+1), cells u v i

def firstLine (a : ℕ) (u v : ℝ) := ∑ i ∈ range (a+1), (i:ℝ) * cells u v i

theorem cell_cost (hu : 0 < u) (hv : 0 ≤ v) (i : ℕ) :
    (u + (i:ℝ)*v) * cells u v i ≤ 1 := by
  have hx : 0 < u + (i:ℝ)*v := by positivity
  rw [cells, mul_one_div]
  apply (div_le_one (sub_pos.mpr (one_lt_exp_iff.mpr hx))).mpr
  linarith [Real.add_one_le_exp (u + (i:ℝ)*v)]

theorem budget (hu : 0 < u) (hv : 0 ≤ v) (a : ℕ) :
    u * countLine a u v + v * firstLine a u v ≤ (a:ℝ) + 1 := by
  unfold countLine firstLine
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  calc
    _ ≤ ∑ _i ∈ range (a+1), (1:ℝ) := by
      refine sum_le_sum fun i _ => ?_
      convert cell_cost hu hv i using 1
      ring
    _ = _ := by simp

theorem rates (S : Finset ι) (m : ι → ℕ) (w : ι → ℝ)
    (ha : 1 ≤ a) (hK : 0 < K) (hu : 0 < u) (hv : 0 ≤ v)
    (hw : ∀ j ∈ S, 0 < w j) (hB : 8*(2*K+1) ≤ B*K) (hD : 2*D ≤ B*K)
    (hcount : B*K*a ≤ countLine a u v + ∑ j ∈ S, countLine (m j) (w j) v)
    (hoff : (∑ j ∈ S, countLine (m j) (w j) v) ≤ D*a)
    (heq : firstLine a u v + (∑ j ∈ S, firstLine (m j) (w j) v) = K*(a:ℝ)^2) :
    B*K*u ≤ 4 ∧ 1/2 ≤ (2*K+1)*((a:ℝ)*v) ∧ K*((a:ℝ)*v) ≤ 2+D := by
  have har : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hap : (0:ℝ) < a := by linarith
  have nn {r : ℝ} (hr : 0 < r) (k : ℕ) : 0 ≤ firstLine k r v :=
    sum_nonneg fun i _ => mul_nonneg (Nat.cast_nonneg _) (cells_pos hr hv i).le
  have ho : 0 ≤ ∑ j ∈ S, firstLine (m j) (w j) v :=
    sum_nonneg fun j hj => nn (hw j hj) (m j)
  have hc : 0 ≤ countLine a u v := sum_nonneg fun i _ => (cells_pos hu hv i).le
  have hb := budget hu hv a
  have hc' : B*K*a ≤ 2*countLine a u v := by
    linarith [mul_le_mul_of_nonneg_right hD hap.le]
  have hub : B*K*u ≤ 4 := by
    apply (mul_le_mul_iff_left₀ hap).mp
    linarith [mul_le_mul_of_nonneg_left hc' hu.le, mul_nonneg hv (nn hu a)]
  refine ⟨hub, ?_, ?_⟩
  · have hlow := line_cost_lower ha hK hu hv
      (show firstLine a u v ≤ K*(a:ℝ)^2 by linarith)
    linarith [mul_le_mul_of_nonneg_right hB hu.le]
  · have hsum : v * (∑ j ∈ S, firstLine (m j) (w j) v) ≤ D*a := by
      rw [mul_sum]
      exact (sum_le_sum (fun j hj => off_moment (hw j hj) hv (m j))).trans hoff
    apply (mul_le_mul_iff_left₀ hap).mp
    linarith [congrArg (v * ·) heq, mul_nonneg hu.le hc]

end
end FixedRank.BulkCheck
