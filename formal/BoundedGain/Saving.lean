import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! With the third row between two fixed multiples of the inner degree,
the count constraint forces the radius close enough to one that the
quadratic factor saves an exponential even after paying for all marks. -/
namespace FixedRank.BoundedGain

theorem near_one {C η z : ℝ} {J a m s : ℕ}
    (hη : 0 < η) (hη1 : η ≤ 1) (hJ : C + 2*(1/η) ≤ (J:ℝ))
    (ha : 2 ≤ a) (hm : J*a ≤ m) (hs : (s:ℝ) ≤ C*a) (hz : 0 < z) (hz1 : z < 1)
    (hcount : (m:ℝ) ≤ ((a:ℝ)+1)*(z/(1-z)) + s) :
    1/2 ≤ z ∧ Real.exp (-(s:ℝ)*η) ≤ z^s := by
  have ha2 : (2:ℝ) ≤ a := by exact_mod_cast ha
  have ha0 : 0 < (a:ℝ) := by linarith
  have hr : 1/η ≤ z/(1-z) := by
    apply le_of_mul_le_mul_left _ (show 0 < 2*(a:ℝ) by positivity)
    have h1 := mul_le_mul_of_nonneg_right hJ ha0.le
    have h2 : (J:ℝ)*a ≤ m := by exact_mod_cast hm
    have h3 := mul_le_mul_of_nonneg_right
      (show (a:ℝ)+1 ≤ 2*a by linarith) (div_nonneg hz.le (sub_pos.mpr hz1).le)
    linarith only [h1,h2,h3,hcount,hs]
  have h := (div_le_div_iff₀ hη (sub_pos.mpr hz1)).mp hr
  constructor
  · linarith [mul_le_of_le_one_right hz.le hη1]
  · have hinv : z⁻¹ ≤ Real.exp η := by
      refine le_trans ?_ (Real.add_one_le_exp η)
      rw [← one_div,div_le_iff₀ hz]
      linarith only [h]
    have hpow := pow_le_pow_left₀ (inv_nonneg.mpr hz.le) hinv s
    rw [inv_pow,← Real.exp_nat_mul] at hpow
    rw [neg_mul,Real.exp_neg]
    exact (inv_le_comm₀ (Real.exp_pos _) (pow_pos hz _)).mpr hpow

theorem quadratic {C η κ z t : ℝ} {a s : ℕ}
    (hη : 0 < η) (hηC : η*C ≤ κ^2/8) (hκ : 0 < κ)
    (ha : 2 ≤ a) (hs : (s:ℝ) ≤ C*a) (hz : 1/2 ≤ z) (hz1 : z < 1)
    (ht : κ ≤ t) (ht1 : t ≤ 1) :
    Real.exp (2*(κ^2/16)*a) * (1-z*t^2)^(a-1) ≤ Real.exp (-(s:ℝ)*η) := by
  have hbase : 0 ≤ 1-z*t^2 := by
    have hsq : t^2 ≤ 1 := by nlinarith [hκ.trans_le ht]
    exact sub_nonneg.mpr ((mul_le_of_le_one_left (sq_nonneg _) hz1.le).trans hsq)
  have hup : 1-z*t^2 ≤ Real.exp (-(κ^2/2)) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    have hsq := pow_le_pow_left₀ hκ.le ht 2
    linarith only [hsq,mul_le_mul_of_nonneg_right hz (sq_nonneg t)]
  refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hbase hup (a-1)) (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_nat_mul,← Real.exp_add,Real.exp_le_exp,Nat.cast_sub (by omega : 1 ≤ a),Nat.cast_one]
  have ha2 : (2:ℝ) ≤ a := by exact_mod_cast ha
  linarith only [mul_le_mul_of_nonneg_left hs hη.le,
    mul_le_mul_of_nonneg_right hηC (Nat.cast_nonneg a),
    mul_le_mul_of_nonneg_right ha2 (sq_nonneg κ)]

theorem saving {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ J : ℕ, 3 ≤ J ∧ ∃ δ : ℝ, 0 < δ ∧
      ∀ a m s : ℕ, 2 ≤ a → J*a ≤ m → c*a ≤ (s:ℝ) → (s:ℝ) ≤ C*a →
      ∀ z t : ℝ, 0 < z → z < 1 → 0 < t → t ≤ 1 →
      (m:ℝ) ≤ ((a:ℝ)+1)*(z/(1-z)) + s →
      min (1/2) ((s:ℝ)/(8*a)) ≤ t →
      Real.exp (2*δ*a) * (1-z*t^2)^(a-1) ≤ z^s := by
  let κ := min (1/2) (c/8)
  have hκ : 0 < κ := lt_min (by norm_num) (by positivity)
  let η := min 1 (κ^2/8/C)
  have hη : 0 < η := lt_min zero_lt_one (by positivity)
  have hηC : η*C ≤ κ^2/8 := (le_div_iff₀ hC).mp (min_le_right _ _)
  obtain ⟨J,hJ⟩ := exists_nat_gt (max 3 (C+2*(1/η)))
  have hJ3 : (3:ℝ) ≤ J := (le_max_left _ _).trans hJ.le
  refine ⟨J,by exact_mod_cast hJ3,κ^2/16,by positivity,?_⟩
  intro a m s ha hm hsc hs z t hz hz1 _ ht1 hcount hmin
  obtain ⟨hz2,hmark⟩ := near_one hη (min_le_left _ _) ((le_max_right _ _).trans hJ.le)
    ha hm hs hz hz1 hcount
  have ht : κ ≤ t := by
    refine le_trans (min_le_min_left _ ?_) hmin
    rw [le_div_iff₀ (by positivity : 0 < 8*(a:ℝ))]
    linarith only [hsc]
  exact (quadratic hη hηC hκ ha hs hz2 hz1 ht ht1).trans hmark

end FixedRank.BoundedGain
