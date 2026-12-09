import Margin.Ternary

/-! A bound on the mean transverse index forces a positive fraction
of the count on finitely many initial lines. -/
namespace FixedRank.CompactEdge
open Finset Margin
noncomputable section

theorem low_lines {a L : ℕ} {p : ℕ → ℝ} {M : ℝ}
    (hL : L ≤ a+1) (hp : ∀ j, 0 ≤ p j)
    (hm : ∀ j, p j ≤ M) (hb : (a:ℝ) ≤ ∑ j ∈ range (a+1), p j)
    (hs : (∑ j ∈ range (a+1), (j:ℝ)*p j) ≤ ((L:ℝ)-1)*a) :
    (a:ℝ) ≤ (L:ℝ)^2*M := by
  have hf : ∑ j ∈ range (a+1), (if j < L then (L:ℝ)*M else 0) = (L:ℝ)^2*M := by
    rw [← sum_filter,show (range (a+1)).filter (fun j => j < L) = range L by
      ext j; simp only [mem_filter,mem_range]; omega]
    rw [sum_const,card_range,nsmul_eq_mul,pow_two,mul_assoc]
  have h : (L:ℝ)*a ≤ (L:ℝ)^2*M + ((L:ℝ)-1)*a := by
    refine (mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg L)).trans ?_
    rw [← hf, mul_sum]
    refine le_trans ?_ (add_le_add le_rfl hs)
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro j _
    split
    · exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left (hm j) (Nat.cast_nonneg L))
        (mul_nonneg (Nat.cast_nonneg _) (hp j))
    · next hj =>
      rw [zero_add]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (le_of_not_gt hj)) (hp j)
  linarith only [h]

theorem line_bounds {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (a j : ℕ) :
    0 ≤ total q (z*t^j) (a+1-j) ∧
      total q (z*t^j) (a+1-j) ≤ ((a:ℝ)+1)*occ z := by
  have hp (i : ℕ) : 0 ≤ q^i * (z*t^j) ∧ q^i * (z*t^j) ≤ z := by
    have hu := mul_nonneg hz.le (pow_nonneg ht.le j)
    exact ⟨mul_nonneg (pow_nonneg hq.le _) hu,
      (mul_le_of_le_one_left hu (pow_le_one₀ hq.le hq1)).trans
        (mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1))⟩
  have ho : 0 ≤ occ z := div_nonneg hz.le (sub_nonneg.mpr hz1.le)
  constructor
  · exact sum_nonneg fun i _ => div_nonneg (hp i).1 (sub_nonneg.mpr ((hp i).2.trans hz1.le))
  · calc
      _ ≤ ∑ _i ∈ range (a+1-j), occ z := sum_le_sum fun i _ =>
        div_le_div₀ hz.le (hp i).2 (sub_pos.mpr hz1) (sub_le_sub_left (hp i).2 _)
      _ ≤ _ := by
        rw [sum_const,card_range,nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast Nat.sub_le (a+1) j) ho

theorem base_lower {a L : ℕ} {z q t : ℝ} (ha : 0 < a) (hL : L ≤ a+1)
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hb : (a:ℝ) ≤ ∑ j ∈ range (a+1), total q (z*t^j) (a+1-j))
    (hs : (∑ j ∈ range (a+1), (j:ℝ)*total q (z*t^j) (a+1-j)) ≤ ((L:ℝ)-1)*a) :
    1/(1+2*(L:ℝ)^2) ≤ z := by
  have hp := line_bounds hz hz1 hq hq1 ht ht1 a
  have h := low_lines hL (fun j => (hp j).1) (fun j => (hp j).2) hb hs
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have h' : 1 ≤ 2*(L:ℝ)^2*occ z := by
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < a)
    rw [mul_one]
    refine h.trans ?_
    calc
      _ ≤ (L:ℝ)^2*(2*a*occ z) := mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right (by linarith only [ha1])
          (div_nonneg hz.le (sub_nonneg.mpr hz1.le))) (sq_nonneg _)
      _ = _ := by ring
  rw [occ,← mul_div_assoc, le_div_iff₀ (sub_pos.mpr hz1)] at h'
  rw [div_le_iff₀ (by positivity)]
  linarith only [h']

end
end FixedRank.CompactEdge
