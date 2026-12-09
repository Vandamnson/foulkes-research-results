import FirstStrip.Euler

namespace FixedRank.FirstStrip
open Finset

theorem partition_small {D a b s : ℕ} (hD : 0 < D) (hb : D ≤ b)
    (hs : s ≤ 100*D^2) (hr : Real.exp 104 ≤ D) :
    (binaryCount a b s : ℝ) ≤ (D:ℝ)^D := by
  have hd : 0 < (D:ℝ) := Nat.cast_pos.mpr hD
  let q := Real.exp (-1/(D:ℝ))
  have hq : 0 < q := Real.exp_pos _
  have hu : q < 1 := Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) hd)
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hb
  have h := partition_bound a (D+k) s hq hu
  rw [prod_range_add] at h
  have he := h.trans (mul_le_mul (head_bound hd rfl hu) (tail_bound hd rfl hu k)
    (prod_nonneg fun i _ => inv_nonneg.mpr
      (sub_nonneg.mpr (pow_le_one₀ hq.le hu.le))) (Real.exp_pos _).le)
  refine le_trans ?_ (pow_le_pow_left₀ (Real.exp_pos _).le hr D)
  apply le_of_mul_le_mul_right _ (pow_pos hq s)
  apply he.trans
  unfold q
  rw [← Real.exp_nat_mul,← Real.exp_nat_mul,← Real.exp_add,← Real.exp_add,Real.exp_le_exp]
  have hs' : (s:ℝ) ≤ 100*(D:ℝ)^2 := by exact_mod_cast hs
  field_simp
  nlinarith

end FixedRank.FirstStrip
