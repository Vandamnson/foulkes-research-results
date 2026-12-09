import FirstStrip.Euler

namespace FixedRank.WiderStrip
open FirstStrip
open Finset

theorem partition_exp {D a b s : ℕ} (hD : 0 < D) (hb : D ≤ b)
    (hs : s ≤ 100*D^2) :
    (binaryCount a b s : ℝ) ≤ (Real.exp 104)^D := by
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
  apply le_of_mul_le_mul_right _ (pow_pos hq s)
  apply he.trans
  unfold q
  rw [← Real.exp_nat_mul,← Real.exp_nat_mul,← Real.exp_add,← Real.exp_add,Real.exp_le_exp]
  have hs' : (s:ℝ) ≤ 100*(D:ℝ)^2 := by exact_mod_cast hs
  field_simp
  nlinarith

theorem margin {n D t : ℕ} (hD : 302 ≤ D) (hR : (Real.exp 104)^2 ≤ D)
    (hn : n ≤ 300*D^2) (ht : 16*t ≤ D) :
    (t+1:ℝ) * ((Real.exp 104)^D * ((n:ℝ)+t)^t) ≤ (D:ℝ)^D := by
  have hD' : (1:ℝ) ≤ D := Nat.one_le_cast.mpr (by omega)
  have hlt : n+t ≤ D^3 := by
    have hh := Nat.mul_le_mul_right (D^2) hD
    have h1 : D ≤ D^2 := by nlinarith
    rw [pow_succ D 2,mul_comm]
    omega
  have hpow : (t+1:ℝ) * ((n:ℝ)+t)^t ≤ (D:ℝ)^(1+3*t) := by
    rw [pow_add,pow_one,pow_mul]
    exact mul_le_mul (by exact_mod_cast (show t+1 ≤ D by omega))
      (pow_le_pow_left₀ (by positivity) (by exact_mod_cast hlt) t) (by positivity) (by positivity)
  rw [mul_left_comm]
  apply le_trans (mul_le_mul_of_nonneg_left hpow (by positivity))
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow,← pow_mul, Nat.mul_comm D 2, pow_mul,← pow_mul (D:ℝ) (1+3*t) 2]
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hR D)
    (by positivity : (0:ℝ) ≤ (D:ℝ)^((1+3*t)*2))).trans ?_
  rw [← pow_add,← pow_mul]
  exact pow_le_pow_right₀ hD' (by omega)

end FixedRank.WiderStrip
