import SourceMode.Conditioning

/-! The complementary bound follows by allowing every inserted
geometric series a separate degree budget. -/
namespace FixedRank.SourceMode
open Finset
variable {z x : ℝ} {xs : List ℝ} {f : ℕ → ℝ}

theorem insert_upper (hx : 0 ≤ x) (hz : 0 < z)
    (hf : ∀ i, 0 < f i) (n : ℕ) :
    partialSum z (insertWeight x f) n ≤ geom n (z*x) * partialSum z f n := by
  induction n with
  | zero => simp [partialSum,geom,insertWeight]
  | succ n ih =>
    have he : geom (n+1) (z*x) = 1 + z*x*geom n (z*x) := by
      unfold geom
      rw [sum_range_succ', pow_zero, add_comm, mul_sum]
      exact congrArg (1 + ·) (sum_congr rfl fun i _ => pow_succ' _ i)
    have hn : 0 ≤ geom n (z*x) := sum_nonneg fun _ _ => pow_nonneg (mul_nonneg hz.le hx) _
    rw [partial_step, he, add_mul, one_mul, mul_assoc (z*x) (geom n (z*x))]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
      (ih.trans (mul_le_mul_of_nonneg_left (partial_mono hz hf (Nat.le_succ n)) hn))
      (mul_nonneg hz.le hx))

theorem prefix_upper (hz : 0 < z) (hg : Good xs) (a : ℕ) :
    partialSum z (coeffs xs) a ≤ partition a z xs := by
  induction xs with
  | nil => simp [partition,partialSum,geom,coeffs]
  | cons x xs ih =>
    have hx := (hg x (by simp)).1
    have hs : Good xs := fun y hy => hg y (by simp [hy])
    have hn : 0 ≤ geom a (z*x) :=
      sum_nonneg fun _ _ => pow_nonneg (mul_nonneg hz.le hx) _
    have he : partition a z (x::xs) = geom a (z*x) * partition a z xs := by
      simp only [partition, List.map_cons, List.prod_cons, mul_left_comm (geom a z)]
    rw [he,coeffs]
    exact (insert_upper hx hz (coeffs_pos hs) a).trans (mul_le_mul_of_nonneg_left (ih hs) hn)

theorem coefficient_upper (hz : 0 < z) (hg : Good xs) (a : ℕ) :
    z^a * coeffs xs a ≤ partition a z xs := by
  apply le_trans _ (prefix_upper hz hg a)
  exact single_le_sum (f := fun i => z^i * coeffs xs i)
    (fun i _ => mul_nonneg (pow_pos hz i).le (coeffs_pos hg i).le)
    (mem_range.mpr (Nat.lt_succ_self a))

end FixedRank.SourceMode
