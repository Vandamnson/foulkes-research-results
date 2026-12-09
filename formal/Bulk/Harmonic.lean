import Bulk.Rates

/-! The lower bound on u is allowed to deteriorate with the cutoff.
A finite product estimate takes the place of the harmonic integral. -/
namespace FixedRank.BulkCheck
open Real Finset
variable {a : ℕ} {u v W L : ℝ}

theorem cell_inverse (hu : 0 < u) (hv : 0 ≤ v) (i : ℕ) :
    1 ≤ (u+i*v) * (cells u v i + 1) := by
  let x := u+(i:ℝ)*v
  have hx : 0 < x := by unfold x; positivity
  have hd : 0 < exp x - 1 := sub_pos.mpr (one_lt_exp_iff.mpr hx)
  have h := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (-x)) (exp_pos x).le
  rw [← exp_add, neg_add_cancel, exp_zero] at h
  change 1 ≤ x * (1 / (exp x - 1) + 1)
  rw [div_add_one hd.ne', show 1 + (exp x-1) = exp x by ring, ← mul_div_assoc]
  apply (le_div_iff₀ hd).mpr
  linarith only [h]

theorem harmonic (hu : 0 < u) (hv : 0 ≤ v) (h : v ≤ W) (k : ℕ) :
    u + k*W ≤ u * exp (W*((∑ i ∈ range k, cells u v i) + k)) := by
  have hW := hv.trans h
  induction k with
  | zero => simp
  | succ k ih =>
    have hcs := cells_pos hu hv k
    have hbase : 1 ≤ (u+k*W)*(cells u v k+1) :=
      (cell_inverse hu hv k).trans (mul_le_mul_of_nonneg_right
        (add_le_add_right (mul_le_mul_of_nonneg_left h (Nat.cast_nonneg k)) _) (by positivity))
    rw [sum_range_succ, Nat.cast_add_one,
      show (∑ i ∈ range k, cells u v i) + cells u v k + ((k:ℝ)+1) =
        ((∑ i ∈ range k, cells u v i) + k) + (cells u v k+1) by ring,
      mul_add, exp_add, ← mul_assoc]
    apply le_trans _ (mul_le_mul_of_nonneg_right ih (exp_pos _).le)
    apply le_trans _ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _)
      (by positivity : 0 ≤ u + (k:ℝ)*W))
    linarith only [mul_le_mul_of_nonneg_left hbase hW]

theorem line_floor (ha : 1 ≤ a) (hu : 0 < u) (hv : 0 ≤ v) (hW : 0 < W)
    (hcost : (a:ℝ)*v ≤ W) (hcount : countLine a u v ≤ L*a) :
    W ≤ u * Real.exp (W*(L+1)) := by
  have hap : (0:ℝ) < a := by exact_mod_cast ha
  have h : v ≤ W / a := (le_div_iff₀ hap).mpr (by rwa [mul_comm])
  have hs : (∑ i ∈ range a, cells u v i) ≤ L*a := by
    unfold countLine at hcount
    rw [sum_range_succ] at hcount
    exact (le_add_of_nonneg_right (cells_pos hu hv a).le).trans hcount
  refine le_trans ?_ ((harmonic hu hv h a).trans ?_)
  · rw [mul_div_cancel₀ _ hap.ne']
    exact le_add_of_nonneg_left hu.le
  · apply mul_le_mul_of_nonneg_left _ hu.le
    apply exp_le_exp.mpr
    rw [div_mul_eq_mul_div, div_le_iff₀ hap]
    linarith only [mul_le_mul_of_nonneg_left hs hW.le]

end FixedRank.BulkCheck
