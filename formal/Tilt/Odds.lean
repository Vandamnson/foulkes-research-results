import Tilt.Weights
import Tilt.Product
import Tilt.Scale

/-! Explicit variance on the window starting at a-1. The length L
is the integer part of min(b,1/θ), with L=b in the untilted case. -/
namespace FixedRank.Tilt
open Finset Real
noncomputable section

theorem prob_variance {z : ℝ} (hz : 0 ≤ z) (hz' : z ≤ 1) :
    z/4 ≤ prob z * (1-prob z) := by
  have hd : 0 < 1+z := by positivity
  have hp : z/2 ≤ prob z := by
    apply (le_div_iff₀ hd).mpr
    nlinarith
  have hq : prob z ≤ 1/2 := by
    apply (div_le_iff₀ hd).mpr
    linarith
  linarith [mul_le_mul hp (show 1/2 ≤ 1-prob z by linarith) (by norm_num)
    (prob_mem hz).1]

theorem window_variance {a b L : ℕ} {θ : ℝ} (ha : 0 < a) (hab : a ≤ b)
    (hL : 2 ≤ L) (ht : 0 ≤ θ) (hl : θ*(L:ℝ) ≤ 1)
    (hcut : b = L ∨ 1 ≤ θ * ((L:ℝ)+1)) (i : ℕ) (hi : i ∈ range L) :
    let ρ := exp (-θ)
    let z := tilt ρ a b * ρ^(a-1+i+1)
    (min a L:ℕ) * exp (-2) / (12*(L:ℝ)) ≤ prob z * (1-prob z) := by
  let ρ := exp (-θ)
  have hp : 0 < ρ := exp_pos _
  have hu : ρ ≤ 1 := exp_le_one_iff.mpr (neg_nonpos.mpr ht)
  have hb := br_pos hp (Nat.succ_pos b)
  have hbr := br_upper ht hL hcut
  have hL' : (0:ℝ) < L := by exact_mod_cast (show 0 < L by omega)
  have he : tilt ρ a b * ρ^(a-1+i+1) = br ρ a / br ρ (b+1) * ρ^i := by
    rw [show a-1+i+1 = a+i by omega, pow_add, tilt]
    field_simp
  have ha' := br_pos hp ha
  have hr : br ρ a / br ρ (b+1) ≤ 1 :=
    (div_le_one hb).mpr (br_mono hp (by omega))
  have hz : br ρ a / br ρ (b+1) * ρ^i ≤ 1 :=
    (mul_le_of_le_one_left (pow_nonneg hp.le i) hr).trans (pow_le_one₀ hp.le hu)
  have hpow : exp (-2) ≤ ρ^(min a L) * ρ^i := by
    have hsum : ((min a L + i:ℕ):ℝ) ≤ 2*(L:ℝ) := by
      have := mem_range.mp hi
      exact_mod_cast (show min a L + i ≤ 2*L by omega)
    unfold ρ
    rw [← pow_add, ← exp_nat_mul]
    apply exp_le_exp.mpr
    linarith [mul_le_mul_of_nonneg_right hsum ht]
  have hm := (br_lower hp hu (min a L)).trans (br_mono hp (min_le_left _ _))
  change _ ≤ prob (tilt ρ a b * _) * (1 - prob (tilt ρ a b * _))
  rw [he]
  apply le_trans _ (prob_variance (by positivity) hz)
  rw [div_mul_eq_mul_div, div_div]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  have hbr' : br ρ (b+1) ≤ 3*(L:ℝ) := hbr
  have hbase : (min a L:ℕ) * exp (-2) ≤ br ρ a * ρ^i := by
    apply (mul_le_mul_of_nonneg_left hpow (Nat.cast_nonneg _)).trans
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right hm (pow_nonneg hp.le _)
  linarith only [mul_le_mul hbase hbr' hb.le (by positivity)]

end
end FixedRank.Tilt
