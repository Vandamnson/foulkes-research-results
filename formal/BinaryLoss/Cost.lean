import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace FixedRank.BinaryLoss
variable {a h m : ℕ} {X Y Z W ε P Q : ℝ}

theorem polynomial (he : 0 < ε) (hx : 0 ≤ X) (hX : X ≤ 3*(a:ℝ)^2)
    (ha : 3 ≤ ε^3*a) : X^16 ≤ Real.exp (48*ε*a) := by
  have h : X ≤ Real.exp (3*(ε*a)) := by
    calc
      _ ≤ 3*(a:ℝ)^2 := hX
      _ ≤ ε^3*a*(a:ℝ)^2 := mul_le_mul_of_nonneg_right ha (sq_nonneg _)
      _ = (ε*a)^3 := by ring
      _ ≤ Real.exp (ε*a)^3 := pow_le_pow_left₀ (by positivity)
        ((le_add_of_nonneg_right zero_le_one).trans (Real.add_one_le_exp _)) _
      _ = _ := by rw [← Real.exp_nat_mul]; norm_num
  refine (pow_le_pow_left₀ hx h 16).trans_eq ?_
  rw [← Real.exp_nat_mul]
  congr 1
  push_cast
  ring

theorem raise (hx : 0 ≤ X) (hy : 0 < Y) (h : X ≤ Y+W)
    (he : m*(W/Y) ≤ ε*a) : X^m ≤ Y^m * Real.exp (ε*a) := by
  have h1 : X ≤ Y*Real.exp (W/Y) := by
    refine h.trans (le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left
      (Real.add_one_le_exp (W/Y)) hy.le))
    rw [mul_add,mul_div_cancel₀ _ hy.ne',mul_one,add_comm]
  refine (pow_le_pow_left₀ hx h1 m).trans ?_
  rw [mul_pow,← Real.exp_nat_mul]
  exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr he) (by positivity)

theorem bound (he : 0 < ε) (hh : h ≤ a) (ha : 3 ≤ ε^3*a)
    (hx : 0 ≤ X) (hX : X ≤ 3*(a:ℝ)^2) (hy : 0 < Y) (hz : 0 < Z) (hw : 0 ≤ W)
    (hxy : X ≤ Y+ε*Y) (hwz : W ≤ Z+a) (hm : (m:ℝ) ≤ ε*Z)
    (hq : 0 ≤ Q) (hc : Y^h * Z^m * P ≤ X^16 * W^m * X^h * Q) :
    P ≤ Real.exp (50*ε*a) * Q := by
  have h1 : X^h ≤ Y^h * Real.exp (ε*a) := by
    apply raise hx hy hxy
    rw [mul_div_cancel_right₀ _ hy.ne',mul_comm (h:ℝ)]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast hh) he.le
  have h2 : W^m ≤ Z^m * Real.exp (ε*a) := by
    apply raise hw hz hwz
    rw [← mul_div_assoc,div_le_iff₀ hz]
    calc
      _ ≤ ε*Z*a := mul_le_mul_of_nonneg_right hm (by positivity)
      _ = _ := by ring
  have h3 := polynomial he hx hX ha
  apply le_of_mul_le_mul_left _ (by positivity : 0 < Y^h * Z^m)
  refine hc.trans ?_
  calc
    _ ≤ Real.exp (48*ε*a) * (Z^m * Real.exp (ε*a)) * (Y^h * Real.exp (ε*a)) * Q := by
      gcongr
    _ = Y^h * Z^m * (Real.exp (50*ε*a) * Q) := by
      rw [show 50*ε*(a:ℝ) = 48*ε*a + ε*a + ε*a by ring, Real.exp_add,Real.exp_add]
      ring

end FixedRank.BinaryLoss
