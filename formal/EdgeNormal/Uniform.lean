import EdgeNormal.Product

/-! The sum of the cubic errors on the triangle grows at most
linearly in its side length at compact transverse radii. -/
namespace FixedRank.EdgeNormal
open Finset CompactEdge Margin
noncomputable section

def angle (α y w : ℝ) (i j : ℕ) := α+(j:ℝ)*w+(i:ℝ)*y
def distance (a : ℕ) (α y w : ℝ) := |α|+(a:ℝ)*|y|+|w|

theorem angle_size {a i : ℕ} (hi : i ≤ a) (j : ℕ) (α y w : ℝ) :
    |angle α y w i j| ≤ (1+(j:ℝ))*distance a α y w := by
  have hd : |w| ≤ distance a α y w := le_add_of_nonneg_left (by positivity)
  have h := (abs_add_le (α+(j:ℝ)*w) ((i:ℝ)*y)).trans
    (add_le_add (abs_add_le _ _) le_rfl)
  rw [abs_mul,abs_mul,Nat.abs_cast,Nat.abs_cast] at h
  have hj := mul_le_mul_of_nonneg_left hd (Nat.cast_nonneg j)
  have hi' := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hi : (i:ℝ) ≤ a) (abs_nonneg y)
  unfold angle distance
  unfold distance at hj
  linarith only [h,hj,hi',abs_nonneg w]

theorem triangle_error {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ (a : ℕ) (z q t α y w : ℝ), 0 < z → z ≤ ρ →
      0 < q → q ≤ 1 → 0 ≤ t → t ≤ ρ →
      tri a (fun i j => cubic (weight z q t i j) * |angle α y w i j|^3) ≤
        ((a:ℝ)+1)*K*(distance a α y w)^3 := by
  obtain ⟨K,hK,h⟩ := uniform hr hr1
  refine ⟨K,hK,?_⟩
  intro a z q t α y w hz hzr hq hq1 ht htr
  have hD : 0 ≤ distance a α y w := by unfold distance; positivity
  rw [tri_swap,tri]
  calc
    _ ≤ ∑ _i ∈ range (a+1), K*(distance a α y w)^3 := by
      apply sum_le_sum
      intro i hi
      have hp (j : ℕ) : 0 ≤ q^i*(z*t^j) ∧ q^i*(z*t^j) ≤ ρ ∧ q^i*(z*t^j) ≤ ρ^j := by
        have hle := mul_le_of_le_one_left (mul_nonneg hz.le (pow_nonneg ht j))
          (pow_le_one₀ hq.le hq1 (n:=i))
        exact ⟨mul_nonneg (pow_nonneg hq.le _) (mul_nonneg hz.le (pow_nonneg ht _)),
          hle.trans ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht
            (htr.trans hr1.le))).trans hzr),
          hle.trans ((mul_le_of_le_one_left (pow_nonneg ht j) (hzr.trans hr1.le)).trans
            (pow_le_pow_left₀ ht htr j))⟩
      refine le_trans ?_ (mul_le_mul_of_nonneg_right (h (a+1-i) _ hp) (pow_nonneg hD 3))
      rw [sum_mul]
      apply sum_le_sum
      intro j _
      have hm : 0 ≤ weight z q t i j :=
        div_nonneg (hp j).1 (sub_nonneg.mpr ((hp j).2.1.trans hr1.le))
      have hc : 0 ≤ cubic (weight z q t i j) := by unfold cubic; positivity
      have ha := angle_size (Nat.le_of_lt_succ (mem_range.mp hi)) j α y w
      have hb := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) ha 3) hc
      rw [mul_pow,← mul_assoc] at hb
      exact hb
    _ = _ := by rw [sum_const,card_range,nsmul_eq_mul, Nat.cast_add_one,mul_assoc]

end
end FixedRank.EdgeNormal
