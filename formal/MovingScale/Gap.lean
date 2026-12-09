import MovingScale.Weight

/-! Comparing the two transverse means forces the two radii apart
on the scale of the finite geometric sum. -/
namespace FixedRank.MovingScale
open CompactEdge Tilt Finset
noncomputable section

theorem difference {q t : ℝ} (ht : 0 < t) (htq : t ≤ q) (hq1 : q ≤ 1) (n : ℕ) :
    q^n-t^n ≤ (q-t)*br t n := by
  induction n with
  | zero => simp [br]
  | succ n ih =>
    have h : br t (n+1) = 1+t*br t n := by
      rw [Nat.add_comm,br_add]
      simp [br]
    rw [h,pow_succ q,pow_succ t]
    have hx := mul_le_of_le_one_right (sub_nonneg.mpr htq)
      (pow_le_one₀ (ht.trans_le htq).le hq1 (n:=n))
    linarith only [hx, mul_le_mul_of_nonneg_left ih ht.le]

theorem gap {ε z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (ht : 0 < t) (htq : t ≤ q) (hq1 : q ≤ 1) {a : ℕ}
    (he : ε ≤ q^(a+1))
    (hi : 0 < tri a (fun i j => (i:ℝ)*weight z q t i j))
    (hs : 4*tri a (fun i j => (j:ℝ)*weight z q t i j) ≤
      ε*tri a (fun i j => (i:ℝ)*weight z q t i j)) :
    ε/2 ≤ (q-t)*br t (a+1) := by
  have h := swap_moment hz hz2 ht htq hq1 a
  have hu : t^a ≤ ε/2 := by
    apply le_of_mul_le_mul_right _ hi
    linarith only [h,hs]
  have hu' : t^(a+1) ≤ ε/2 := (pow_le_pow_of_le_one ht.le (htq.trans hq1) (Nat.le_succ a)).trans hu
  linarith only [difference ht htq hq1 (a+1),he,hu']

theorem deficit {t : ℝ} (ht : 0 < t) (a : ℕ) :
    (1-t)*br t (a+1) ≤ 1 := by
  rw [mul_comm,br,geom_sum_mul_neg]
  exact sub_le_self _ (pow_nonneg ht.le _)

end
end FixedRank.MovingScale
