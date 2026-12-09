import CompactEdge.Triangle
import CompactEdge.Slopes
import CompactEdge.Lower

/-! The two moment inequalities at the same ordered radii. -/
namespace FixedRank.CompactEdge
open Finset Margin
noncomputable section

theorem first_moment {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (a : ℕ) :
    (1-q) * tri a (fun i j => (i:ℝ)*weight z q t i j) ≤ q * tri a (weight z q t) := by
  rw [tri,tri,mul_sum,mul_sum]
  apply sum_le_sum
  intro j _
  exact line_moment hq hq1 (mul_nonneg hz.le (pow_nonneg ht.le _))
    ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1)).trans_lt hz1) _

theorem last_moment {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (a : ℕ) :
    (1-t) * tri a (fun i j => (j:ℝ)*weight z q t i j) ≤ t * tri a (weight z q t) := by
  have hw : ∀ i j, weight z q t j i = weight z t q i j := by
    intro i j
    unfold weight
    congr 1
    ring
  rw [tri_swap,tri_swap a (weight z q t)]
  simp_rw [hw]
  exact first_moment hz hz1 ht ht1 hq hq1 a

theorem cap_at_zero {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (a : ℕ) :
    total q z (a+1) ≤ tri a (weight z q t) := by
  have hh := single_le_sum (f:=fun j => total q (z*t^j) (a+1-j))
    (fun j _ => (line_bounds hz hz1 hq hq1 ht ht1 a j).1)
    (show 0 ∈ range (a+1) by simp)
  simp only [pow_zero,mul_one,Nat.sub_zero] at hh
  exact hh

theorem lines_last (a : ℕ) (z q t : ℝ) :
    ∑ j ∈ range (a+1), (j:ℝ)*total q (z*t^j) (a+1-j) =
      tri a (fun i j => (j:ℝ)*weight z q t i j) := by
  unfold tri weight total
  simp_rw [mul_sum]

theorem padded_count {a b : ℕ} (hab : a ≤ b) (z q t : ℝ) :
    ∑ j ∈ range (b+1), total q (z*t^j) (a+1-j) = tri a (weight z q t) := by
  symm
  refine sum_subset (range_mono (Nat.succ_le_succ hab)) ?_
  intro j _ hj
  have he : a+1-j = 0 := Nat.sub_eq_zero_of_le (le_of_not_gt (mt mem_range.mpr hj))
  simp [he]

theorem slope_upper {a b : ℕ} {c q : ℝ} (ha : 0 < a) (hb : b ≤ 2*a)
    (hc : 0 < c) (hq : 0 < q) (hq1 : q ≤ 1)
    (hm : (1-q)*(c*(a:ℝ)^2) ≤ q*b) : (a:ℝ)*(1-q) ≤ 2/c := by
  have hb' : (b:ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast hb
  rw [le_div_iff₀ hc]
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr ha : (0:ℝ) < a)
  linarith only [hm,(mul_le_mul_of_nonneg_left hb' hq.le).trans
    (mul_le_of_le_one_left (by positivity : 0 ≤ 2*(a:ℝ)) hq1)]

theorem transverse_lower {a b : ℕ} {c t : ℝ} (ha : 0 < a) (hb : b ≤ 2*a)
    (hc : 0 < c) (ht : 0 < t) (hm : (1-t)*(c*(a:ℝ)) ≤ t*b) : c/(c+2) ≤ t := by
  have hb' : (b:ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast hb
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr ha : (0:ℝ) < a)
  linarith only [hm,mul_le_mul_of_nonneg_left hb' ht.le]

end
end FixedRank.CompactEdge
