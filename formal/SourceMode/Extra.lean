import SourceMode.Prefix
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Adding a set of sufficiently small source cells changes the
fixed-count coefficient by a polynomial times an exponential in the
total added weight. No local limit estimate is needed here. -/
namespace FixedRank.SourceMode
open Real Finset
variable {x z : ℝ} {a : ℕ} {xs ys : List ℝ}

theorem geom_succ (x : ℝ) (n : ℕ) : geom (n+1) x = 1+x*geom n x := by
  unfold geom
  rw [sum_range_succ', pow_zero, add_comm, mul_sum]
  exact congrArg (1 + ·) (sum_congr rfl fun i _ => pow_succ' _ i)

theorem geom_le_two (hx : 0 ≤ x) (hu : x ≤ 1/2) (n : ℕ) : geom n x ≤ 2 := by
  induction n with
  | zero => norm_num [geom]
  | succ n ih =>
    rw [geom_succ]
    linarith [mul_le_mul_of_nonneg_left ih hx]

theorem geom_le_exp (hx : 0 ≤ x) (hu : x ≤ 1/2) (n : ℕ) :
    geom n x ≤ exp (2*x) := by
  apply le_trans _ (add_one_le_exp _)
  cases n with
  | zero => simp [geom,hx]
  | succ n =>
    rw [geom_succ]
    linarith [mul_le_mul_of_nonneg_left (geom_le_two hx hu n) hx]

theorem small_product (hz : 0 < z) (hg : Good ys)
    (hs : ∀ y ∈ ys, z*y ≤ 1/2) (a : ℕ) :
    (ys.map fun y => geom a (z*y)).prod ≤ exp (2*z*ys.sum) := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    have hx := mul_nonneg hz.le (hg y (by simp)).1
    have hi := ih (fun t ht => hg t (by simp [ht])) (fun t ht => hs t (by simp [ht]))
    rw [List.map_cons, List.prod_cons, List.sum_cons, mul_add, exp_add, mul_assoc 2 z y]
    exact mul_le_mul_of_nonneg_left hi (sum_nonneg fun _ _ => pow_nonneg hx _) |>.trans
      (mul_le_mul_of_nonneg_right (geom_le_exp hx (hs y (by simp)) a) (exp_pos _).le)

theorem extra_bound (hg : Good xs) (hy : Good ys) (ha : 0 < a)
    (hs : ∀ y ∈ ys, radius xs a*y ≤ 1/2) :
    coeffs (xs ++ ys) a ≤ ((((xs.length+1)*a:ℕ):ℝ)+1) *
      exp (2 * radius xs a * ys.sum) * coeffs xs a := by
  let z := radius xs a
  have hz : 0 < z := (radius_spec hg ha).1
  have hg' : Good (xs ++ ys) := by
    intro y h
    rcases List.mem_append.mp h with h | h
    · exact hg y h
    · exact hy y h
  have hp : 0 ≤ partition a z xs :=
    (mul_pos (pow_pos hz a) (coeffs_pos hg a)).le.trans (coefficient_upper hz hg a)
  have he : partition a z (xs ++ ys) = partition a z xs *
      (ys.map fun y => geom a (z*y)).prod := by
    rw [partition,partition,List.map_append,List.prod_append,mul_assoc]
  apply (mul_le_mul_iff_right₀ (pow_pos hz a)).mp
  apply le_trans (coefficient_upper hz hg' a)
  rw [he]
  refine (mul_le_mul_of_nonneg_left (small_product hz hy hs a) hp).trans ?_
  apply le_trans (mul_le_mul_of_nonneg_right (conditioning hg ha) (exp_pos (2*z*ys.sum)).le)
  unfold z
  exact le_of_eq (by ring)

end FixedRank.SourceMode
