import Bulk.Box
import Bulk.Rates

/-! If the least transverse cost is large then the transverse first
moment is small, by a summable bound independent of the cutoff. -/
namespace FixedRank.BulkCheck
open Finset Real
variable {d a : ℕ} {w u v c : ℝ}

theorem transverse_cell {j i : ℕ} (hw : 2 ≤ w) (hu : 0 < u) (hv : 0 ≤ v)
    (hj : w*j ≤ u) :
    w * (j * cells u v i) ≤ 2 * (1/2:ℝ)^j := by
  let y := u+(i:ℝ)*v
  have hy : 0 < y := by unfold y; positivity
  have hwy : w*j ≤ y := hj.trans (le_add_of_nonneg_right (by positivity))
  have hjy : (j:ℝ) ≤ y/2 := by
    linarith [mul_le_mul_of_nonneg_right hw (Nat.cast_nonneg j)]
  have hpow : (2:ℝ)^j ≤ exp (y/2) := by
    calc
      _ ≤ exp 1 ^ j := pow_le_pow_left₀ zero_le_two (by linarith [Real.add_one_le_exp 1]) _
      _ = exp (j:ℝ) := by rw [← Real.exp_nat_mul, mul_one]
      _ ≤ _ := exp_le_exp.mpr hjy
  have hx : w*j ≤ 2*(exp (y/2)-1) := by linarith [Real.add_one_le_exp (y/2)]
  have hden := sub_pos.mpr (Real.one_lt_exp_iff.mpr hy)
  have hex : exp (y/2)*exp (y/2) = exp y := by
    rw [← exp_add, add_halves]
  change w * ((j:ℝ) * (1/(exp y-1))) ≤ _
  rw [← mul_assoc, mul_one_div, div_pow, one_pow, mul_one_div,
    div_le_div_iff₀ hden (by positivity : (0:ℝ) < 2^j)]
  have hwj : 0 ≤ w*j := mul_nonneg (by linarith) (Nat.cast_nonneg _)
  linarith only [mul_le_mul_of_nonneg_left hpow hwj,
    mul_le_mul_of_nonneg_right hx (exp_pos (y/2)).le, hex, one_le_exp_iff.mpr (by linarith : 0 ≤ y/2)]

theorem transverse_upper (S : Finset (Fin d → ℕ)) (m : (Fin d → ℕ) → ℕ)
    (U : (Fin d → ℕ) → ℝ) (ha : 1 ≤ a) (hw : 2 ≤ w) (hv : 0 ≤ v)
    (hm : ∀ t ∈ S, m t ≤ a) (hu : ∀ t ∈ S, 0 < U t)
    (ht : ∀ t ∈ S, w * (↑(∑ j, t j) : ℝ) ≤ U t)
    (hc : c*a ≤ ∑ t ∈ S, (↑(∑ j, t j) : ℝ) * countLine (m t) (U t) v) :
    w*c ≤ 4 * 2^d := by
  have har : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hw' : 0 ≤ w := by linarith
  have hcell (t : Fin d → ℕ) (h : t ∈ S) :
      w * ((↑(∑ j, t j) : ℝ) * countLine (m t) (U t) v) ≤
        (4*(a:ℝ)) * (1/2:ℝ)^(∑ j, t j) := by
    unfold countLine
    rw [mul_sum, mul_sum]
    calc
      _ ≤ ∑ _i ∈ range (m t+1), 2 * (1/2:ℝ)^(∑ j, t j) :=
        sum_le_sum fun _ _ => transverse_cell hw (hu t h) hv (ht t h)
      _ ≤ _ := by
        rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_add_one, ← mul_assoc]
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        linarith [show (m t:ℝ) ≤ a by exact_mod_cast hm t h]
  have hsum := sum_le_sum hcell
  rw [← mul_sum, ← mul_sum] at hsum
  apply (mul_le_mul_iff_left₀ (by linarith : 0 < (a:ℝ))).mp
  linarith only [mul_le_mul_of_nonneg_left hc hw', hsum,
    mul_le_mul_of_nonneg_left (box_bound S) (by positivity : 0 ≤ 4*(a:ℝ))]

end FixedRank.BulkCheck
