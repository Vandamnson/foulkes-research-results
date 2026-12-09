import LongEdge.Diagonal

namespace FixedRank.BoundedGain
open CompactEdge Conditioned Finset
noncomputable section

theorem first_three {a : ℕ} (ha : 2 ≤ a) (f : ℕ → ℝ) (hf : ∀ i, 0 ≤ f i) :
    (a:ℝ)*f 0+a*f 1+((a-1:ℕ):ℝ)*f 2 ≤ tri a (fun _ j => f j) := by
  let g := fun j : ℕ => ((a+1-j:ℕ):ℝ)*f j
  have hg : ∀ j, 0 ≤ g j := fun j => mul_nonneg (Nat.cast_nonneg _) (hf j)
  have hs : ∑ j ∈ range 3, g j ≤ ∑ j ∈ range (a+1), g j :=
    sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) (fun j _ _ => hg j)
  have he : tri a (fun _ j => f j) = ∑ j ∈ range (a+1), g j := by
    simp only [tri,sum_const,card_range,nsmul_eq_mul,g]
  rw [he]
  refine le_trans ?_ hs
  rw [sum_range_succ,sum_range_succ,sum_range_succ,sum_range_zero,zero_add]
  simp only [g,Nat.sub_zero,Nat.add_sub_cancel,show a+1-2 = a-1 by omega,Nat.cast_add,Nat.cast_one]
  linarith only [hf 0]

theorem prefactor_bound {a : ℕ} (ha : 2 ≤ a) {z : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (hx0 : x 0 = 1) (hx1 : x 1 = 1) :
    prefactor a z x ≤ (1-z)^a * (1-z*x 2)^a * (1-z*x 2^2)^(a-1) := by
  have ht := (hx 2).1
  have hp (j : ℕ) : 0 < 1-z*x 2^j :=
    sub_pos.mpr ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le (hx 2).2)).trans_lt hz1)
  let f := fun j : ℕ => -Real.log (1-z*x 2^j)
  have hn (j : ℕ) : 0 ≤ f j := neg_nonneg.mpr
    (Real.log_nonpos (hp j).le (sub_le_self _ (by positivity)))
  have h := first_three ha f hn
  have he : -Real.log (prefactor a z x) = tri a (fun _ j => f j) := by
    rw [LongEdge.log_eq a hz hz1 hx hx0,hx1]
    simp only [one_pow,one_mul,f]
  rw [← he] at h
  simp only [f,pow_zero,mul_one,pow_one] at h
  have h1 : 0 < 1-z*x 2 := by simpa using hp 1
  have h0 := sub_pos.mpr hz1
  have h2 := hp 2
  rw [← Real.log_le_log_iff (prefactor_pos a hz hz1 hx) (by positivity),
    Real.log_mul (by positivity) (by positivity),Real.log_mul (by positivity) (by positivity),
    Real.log_pow,Real.log_pow,Real.log_pow]
  linarith only [h]

end
end FixedRank.BoundedGain
