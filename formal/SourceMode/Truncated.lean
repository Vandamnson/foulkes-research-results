import SourceMode.Basic

/-! Truncation at a in each cell leaves the count-a coefficient intact.
The product at positive z is bounded by the complete homogeneous
series cut at the maximum possible total count. -/
namespace FixedRank.SourceMode
open Finset
noncomputable section

def partialSum (z : ℝ) (f : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ range (n+1), z^i * f i

def geom (a : ℕ) (x : ℝ) := ∑ j ∈ range (a+1), x^j

def partition (a : ℕ) (z : ℝ) (xs : List ℝ) :=
  geom a z * (xs.map fun x => geom a (z*x)).prod

theorem partial_mono {z : ℝ} {f : ℕ → ℝ} (hz : 0 < z) (hf : ∀ i, 0 < f i) :
    Monotone (partialSum z f) := by
  apply monotone_nat_of_le_succ
  intro n
  unfold partialSum
  rw [sum_range_succ _ (n+1)]
  exact le_add_of_nonneg_right (mul_nonneg (pow_pos hz _).le (hf _).le)

theorem partial_step (x z : ℝ) (f : ℕ → ℝ) (n : ℕ) :
    partialSum z (insertWeight x f) (n+1) = partialSum z f (n+1) +
      z*x * partialSum z (insertWeight x f) n := by
  unfold partialSum
  rw [sum_range_succ' _ (n+1), sum_range_succ' (fun i => z^i*f i) (n+1),
    mul_sum, add_right_comm _ (z^0*f 0), ← sum_add_distrib]
  apply congrArg₂ (· + ·) _ rfl
  refine sum_congr rfl fun i _ => ?_
  rw [insertWeight, pow_succ]
  ring

theorem truncate_one {x z : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (hz : 0 < z)
    (hf : ∀ i, 0 < f i) (n a : ℕ) :
    geom a (z*x) * partialSum z f n ≤ partialSum z (insertWeight x f) (n+a) := by
  induction a with
  | zero =>
    simp only [geom, Nat.zero_add, range_one, sum_singleton, pow_zero, one_mul, Nat.add_zero]
    refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (pow_pos hz _).le
    cases i with
    | zero => exact le_rfl
    | succ i =>
      rw [insertWeight]
      exact le_add_of_nonneg_right (mul_nonneg hx (insert_pos hx hf i).le)
  | succ a ih =>
    have he : geom (a+1) (z*x) = 1 + z*x*geom a (z*x) := by
      unfold geom
      rw [sum_range_succ', pow_zero, add_comm, mul_sum]
      exact congrArg (1 + ·) (sum_congr rfl fun i _ => pow_succ' _ i)
    rw [he, add_mul, one_mul, mul_assoc, Nat.add_succ, partial_step]
    exact add_le_add (partial_mono hz hf (by omega)) (mul_le_mul_of_nonneg_left ih
      (mul_nonneg hz.le hx))

theorem partition_le {z : ℝ} (hz : 0 < z) {xs : List ℝ} (hg : Good xs) (a : ℕ) :
    partition a z xs ≤ partialSum z (coeffs xs) ((xs.length+1)*a) := by
  induction xs with
  | nil => simp [partition, partialSum, coeffs, geom]
  | cons x xs ih =>
    have hx := (hg x (by simp)).1
    have hs : Good xs := fun y hy => hg y (by simp [hy])
    have hn : 0 ≤ geom a (z*x) :=
      sum_nonneg fun _ _ => pow_nonneg (mul_nonneg hz.le hx) _
    have he : partition a z (x::xs) = geom a (z*x) * partition a z xs := by
      simp only [partition, List.map_cons, List.prod_cons, mul_left_comm (geom a z)]
    rw [he, List.length_cons, Nat.succ_mul (xs.length+1), coeffs]
    exact (mul_le_mul_of_nonneg_left (ih hs) hn).trans
      (truncate_one hx hz (coeffs_pos hs) _ _)

end
end FixedRank.SourceMode
