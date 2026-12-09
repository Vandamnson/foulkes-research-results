import EdgeEnergy.Cosine

open Real Finset

namespace FixedRank.EdgeEnergy

noncomputable def e (x y : ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ range n, (1 - cos (x + (i:ℝ) * y))

theorem global_cosine_bound (n : ℕ) (hn : 2 ≤ n) (x y z : ℝ)
    (hx : |x| ≤ π) (hy : |y| ≤ π) (hz : |z| ≤ π)
    : (n:ℝ) * (x^2+z^2+min (((n:ℝ)*y)^2) 1) ≤ 200000*(e x y n + e (x+z) y n) := by
  have hdef : ∀ η : ℝ, 0 < η → 2*η ≤ π → 3*η ≤ (n:ℝ)*|y| → (n:ℝ)*(1-cos η) ≤ 8*e x y n :=
    fun _ h hπ hs => Tilt.deficit hn h hπ hs hy x
  have hpair := Tilt.pair_cost
  have hlow := cosine_lower
  have hupp := cosine_upper
  have hn2 : (2:ℝ) ≤ (n:ℝ) := by exact_mod_cast hn
  have hn0 : (0:ℝ) ≤ (n:ℝ) := by linarith
  have hnpos : (0:ℝ) < (n:ℝ) := by linarith
  have hE1def : e x y n = ∑ i ∈ range n, (1 - cos (x + (i:ℝ) * y)) := rfl
  have hE2def : e (x+z) y n = ∑ i ∈ range n, (1 - cos (x + z + (i:ℝ) * y)) := rfl
  have hE1 : 0 ≤ e x y n := by
    rw [hE1def]
    apply Finset.sum_nonneg
    intro i _
    have := Real.cos_le_one (x + (i:ℝ) * y)
    linarith
  have hE2 : 0 ≤ e (x+z) y n := by
    rw [hE2def]
    apply Finset.sum_nonneg
    intro i _
    have := Real.cos_le_one (x + z + (i:ℝ) * y)
    linarith
  -- frequency cost
  have hfreq : (n:ℝ) * min (((n:ℝ)*y)^2) 1 ≤ 576 * e x y n := by
    rcases eq_or_ne y 0 with h0 | h0
    · have hsq0 : ((n:ℝ)*y)^2 = 0 := by rw [h0]; ring
      have hm0 : min (((n:ℝ)*y)^2) 1 = 0 := by
        rw [hsq0]; exact min_eq_left zero_le_one
      rw [hm0, mul_zero]
      linarith
    · have hya : 0 < |y| := abs_pos.mpr h0
      have hny : 0 < (n:ℝ)*|y| := mul_pos hnpos hya
      obtain ⟨t, ht⟩ : ∃ t : ℝ, t = min ((n:ℝ)*|y|) 1 := ⟨_, rfl⟩
      have ht0 : 0 < t := by rw [ht]; exact lt_min hny one_pos
      have ht1 : t ≤ 1 := by rw [ht]; exact min_le_right _ _
      have ht2 : t ≤ (n:ℝ)*|y| := by rw [ht]; exact min_le_left _ _
      have hη0 : 0 < t/3 := by linarith
      have hη2 : 2*(t/3) ≤ π := by linarith [Real.pi_gt_three]
      have hη3 : 3*(t/3) ≤ (n:ℝ)*|y| := by linarith
      have h1 := hdef (t/3) hη0 hη2 hη3
      have habs : |t/3| ≤ π := by
        rw [abs_of_pos hη0]; linarith [Real.pi_gt_three]
      have h2 := hlow (t/3) habs
      have hM : min (((n:ℝ)*y)^2) 1 ≤ t^2 := by
        rcases le_total ((n:ℝ)*|y|) 1 with h | h
        · have htt : t = (n:ℝ)*|y| := ht.trans (min_eq_left h)
          have hsq : ((n:ℝ)*y)^2 = t^2 := by
            rw [htt, mul_pow, mul_pow, sq_abs]
          rw [hsq]; exact min_le_left _ _
        · have htt : t = 1 := ht.trans (min_eq_right h)
          rw [htt, one_pow]; exact min_le_right _ _
      have hnM := mul_le_mul_of_nonneg_left hM hn0
      have h2' := mul_le_mul_of_nonneg_left h2 hn0
      have e1 : (n:ℝ)*t^2 = 9*((n:ℝ)*(t/3)^2) := by ring
      have e2 : (n:ℝ)*(8*(1 - cos (t/3))) = 8*((n:ℝ)*(1 - cos (t/3))) := by ring
      linarith
  -- x cost
  have hxi : ∀ i ∈ range n, 1 - cos x ≤
      4 * min (((n:ℝ)*y)^2) 1 + (1 - cos (x + (i:ℝ) * y)) + (1 - cos (x + (i:ℝ) * y)) := by
    intro i hi
    have hi' : (i:ℝ) < (n:ℝ) := by exact_mod_cast Finset.mem_range.mp hi
    have hi0 : (0:ℝ) ≤ (i:ℝ) := Nat.cast_nonneg i
    have hp := hpair ((i:ℝ) * y) x
    rw [add_comm ((i:ℝ) * y) x] at hp
    have hc := hupp ((i:ℝ) * y)
    have hcos := Real.neg_one_le_cos ((i:ℝ) * y)
    have hdiff : ((n:ℝ)*y)^2 - ((i:ℝ)*y)^2 = ((n:ℝ) - i) * ((n:ℝ) + i) * y^2 := by ring
    have hnn : 0 ≤ ((n:ℝ) - i) * ((n:ℝ) + i) * y^2 :=
      mul_nonneg (mul_nonneg (by linarith) (by linarith)) (sq_nonneg y)
    have hm : 1 - cos ((i:ℝ) * y) ≤ 2 * min (((n:ℝ)*y)^2) 1 := by
      rcases le_total (((n:ℝ)*y)^2) 1 with h | h
      · rw [min_eq_left h]; linarith [sq_nonneg ((n:ℝ)*y)]
      · rw [min_eq_right h]; linarith
    linarith
  have hxsum : (n:ℝ)*(1 - cos x) ≤
      4*((n:ℝ)*min (((n:ℝ)*y)^2) 1) + 2*e x y n := by
    have hs := Finset.sum_le_sum hxi
    simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul] at hs
    have e3 : (n:ℝ)*(4*min (((n:ℝ)*y)^2) 1) = 4*((n:ℝ)*min (((n:ℝ)*y)^2) 1) := by ring
    linarith [hE1def]
  -- z cost
  have hzi : ∀ i ∈ range n, 1 - cos z ≤
      (1 - cos (x + (i:ℝ) * y)) + (1 - cos (x + (i:ℝ) * y))
        + (1 - cos (x + z + (i:ℝ) * y)) + (1 - cos (x + z + (i:ℝ) * y)) := by
    intro i _
    have hp := hpair (x + (i:ℝ) * y) z
    have hr : x + (i:ℝ) * y + z = x + z + (i:ℝ) * y := by ring
    rw [hr] at hp
    linarith
  have hzsum : (n:ℝ)*(1 - cos z) ≤ 2*e x y n + 2*e (x+z) y n := by
    have hs := Finset.sum_le_sum hzi
    simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul] at hs
    linarith [hE1def, hE2def]
  -- combine
  have hx2 := mul_le_mul_of_nonneg_left (hlow x hx) hn0
  have hz2 := mul_le_mul_of_nonneg_left (hlow z hz) hn0
  have ex : (n:ℝ)*(8*(1 - cos x)) = 8*((n:ℝ)*(1 - cos x)) := by ring
  have ez : (n:ℝ)*(8*(1 - cos z)) = 8*((n:ℝ)*(1 - cos z)) := by ring
  have hexp : (n:ℝ) * (x^2+z^2+min (((n:ℝ)*y)^2) 1)
      = (n:ℝ)*x^2 + (n:ℝ)*z^2 + (n:ℝ)*min (((n:ℝ)*y)^2) 1 := by ring
  linarith

end FixedRank.EdgeEnergy
