import EdgeEnergy.Global
import CompactEdge.Triangle

/-! Just two lines of the alphabet control all three Fourier directions. -/
namespace FixedRank.EdgeEnergy
open Real Finset CompactEdge

noncomputable def loss (z q t x y w : ℝ) (i j : ℕ) : ℝ :=
  q^i * (z*t^j) * (1-cos (x+(j:ℝ)*w+(i:ℝ)*y))

theorem two_lines {a : ℕ} (ha : 2 ≤ a) {z q t ε : ℝ}
    (hz : 0 < z) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hqA : ε ≤ q^(a+1)) (hzt : ε ≤ z*t) (x y w : ℝ) :
    ε^2*(e x y a + e (x+w) y a) ≤ tri a (loss z q t x y w) := by
  have hp (i j : ℕ) : 0 ≤ loss z q t x y w i j :=
    mul_nonneg (by positivity) (sub_nonneg.mpr (cos_le_one _))
  have hline (j : ℕ) (hj : j ≤ 1) :
      ε^2 * e (x+(j:ℝ)*w) y a ≤ ∑ i ∈ range (a+1-j), loss z q t x y w i j := by
    have htj : ε ≤ z*t^j := hzt.trans (mul_le_mul_of_nonneg_left
      (by simpa only [pow_one] using pow_le_pow_of_le_one ht.le ht1 hj) hz.le)
    rw [e,mul_sum]
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg
      (range_mono (by omega : a ≤ a+1-j)) (fun i _ _ => hp i j))
    refine sum_le_sum fun i hi => ?_
    have hqi := hqA.trans (pow_le_pow_of_le_one hq.le hq1
      (show i ≤ a+1 from (mem_range.mp hi).le.trans (Nat.le_succ a)))
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right
      (mul_le_mul hqi htj hε.le (pow_nonneg hq.le _)) (sub_nonneg.mpr (cos_le_one _))
  have h0 := hline 0 (by decide)
  have h1 := hline 1 (by decide)
  simp only [Nat.cast_zero,zero_mul,add_zero] at h0
  simp only [Nat.cast_one,one_mul] at h1
  rw [mul_add]
  let f := fun j => ∑ i ∈ range (a+1-j), loss z q t x y w i j
  have hsub : ({0,1} : Finset ℕ) ⊆ range (a+1) := by
    intro j hj
    simp only [mem_insert,mem_singleton] at hj
    exact mem_range.mpr (by omega)
  have h := sum_le_sum_of_subset_of_nonneg (f:=f) hsub
    (fun j _ _ => sum_nonneg (fun i _ => hp i j))
  rw [sum_pair (by decide : (0:ℕ) ≠ 1)] at h
  exact (add_le_add h0 h1).trans h

theorem loss_lower {a : ℕ} (ha : 2 ≤ a) {z q t ε : ℝ}
    (hz : 0 < z) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hqA : ε ≤ q^(a+1)) (hzt : ε ≤ z*t)
    {x y w : ℝ} (hx : |x| ≤ π) (hy : |y| ≤ π) (hw : |w| ≤ π) :
    ε^2/200000 * ((a:ℝ)*(x^2+w^2+min (((a:ℝ)*y)^2) 1)) ≤ tri a (loss z q t x y w) := by
  refine le_trans ?_ (two_lines ha hz hq hq1 ht ht1 hε hqA hzt x y w)
  have h := global_cosine_bound a ha x y w hx hy hw
  linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg ε)]

end FixedRank.EdgeEnergy
