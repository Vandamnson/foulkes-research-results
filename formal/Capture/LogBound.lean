import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace FixedRank.Capture

/-- The natural square root is bounded by the real square root. -/
private lemma natSqrt_le_realSqrt (r : ℕ) :
    ((Nat.sqrt r : ℕ) : ℝ) ≤ Real.sqrt (r : ℝ) := by
  have h1 : ((Nat.sqrt r : ℕ) : ℝ) * ((Nat.sqrt r : ℕ) : ℝ) ≤ (r : ℝ) := by
    exact_mod_cast Nat.sqrt_le r
  calc ((Nat.sqrt r : ℕ) : ℝ)
      = Real.sqrt (((Nat.sqrt r : ℕ) : ℝ) * ((Nat.sqrt r : ℕ) : ℝ)) :=
        (Real.sqrt_mul_self (Nat.cast_nonneg _)).symm
    _ ≤ Real.sqrt (r : ℝ) := Real.sqrt_le_sqrt h1

/-- For `r ≥ 1`, the real square root is at least `1`. -/
private lemma one_le_realSqrt {r : ℕ} (hr : 1 ≤ r) : (1 : ℝ) ≤ Real.sqrt (r : ℝ) := by
  have h1 : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr
  calc (1 : ℝ) = Real.sqrt 1 := Real.sqrt_one.symm
    _ ≤ Real.sqrt (r : ℝ) := Real.sqrt_le_sqrt h1

/-- `(⌊log₂ (a+2)⌋ + 1) * log 2 ≤ 2 * log (a+2)`. -/
private lemma natLog_succ_mul_log_two_le (a : ℕ) :
    (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * Real.log 2 ≤ 2 * Real.log ((a : ℝ) + 2) := by
  have hpow : (2 : ℝ) ^ (Nat.log 2 (a + 2)) ≤ (a : ℝ) + 2 := by
    have h0 : 2 ^ (Nat.log 2 (a + 2)) ≤ a + 2 := Nat.pow_log_le_self 2 (by omega)
    exact_mod_cast h0
  have hLlog : ((Nat.log 2 (a + 2) : ℕ) : ℝ) * Real.log 2 ≤ Real.log ((a : ℝ) + 2) := by
    rw [← Real.log_pow]
    exact Real.log_le_log (by positivity) hpow
  have ha : (0 : ℝ) ≤ (a : ℝ) := Nat.cast_nonneg a
  have h2le : Real.log 2 ≤ Real.log ((a : ℝ) + 2) := by
    apply Real.log_le_log (by norm_num)
    linarith
  have hexp : (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * Real.log 2
      = ((Nat.log 2 (a + 2) : ℕ) : ℝ) * Real.log 2 + Real.log 2 := by ring
  rw [hexp]
  linarith

theorem log_sep {a r : ℕ} (hr : 1 ≤ r)
    (h : (3180 : ℝ) * Real.sqrt (r : ℝ) * Real.log ((a : ℝ) + 2) ≤ (a : ℝ) * Real.log 2) :
    (Nat.sqrt r + 1) * (Nat.log 2 (a + 2) + 1) * 795 ≤ a := by
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hs := natSqrt_le_realSqrt r
  have hr1 := one_le_realSqrt hr
  have hS : ((Nat.sqrt r : ℕ) : ℝ) + 1 ≤ 2 * Real.sqrt (r : ℝ) := by linarith
  have hL := natLog_succ_mul_log_two_le a
  have hTnn : (0 : ℝ) ≤ (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * Real.log 2 :=
    mul_nonneg (by positivity) hlog2.le
  have hSqnn : (0 : ℝ) ≤ 2 * Real.sqrt (r : ℝ) :=
    mul_nonneg (by norm_num) (Real.sqrt_nonneg _)
  have key : (((Nat.sqrt r : ℕ) : ℝ) + 1) *
      ((((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * Real.log 2)
      ≤ (2 * Real.sqrt (r : ℝ)) * (2 * Real.log ((a : ℝ) + 2)) :=
    mul_le_mul hS hL hTnn hSqnn
  have hfin : ((((Nat.sqrt r : ℕ) : ℝ) + 1) * (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * 795)
      * Real.log 2 ≤ (a : ℝ) * Real.log 2 := by
    calc ((((Nat.sqrt r : ℕ) : ℝ) + 1) * (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * 795)
          * Real.log 2
        = 795 * ((((Nat.sqrt r : ℕ) : ℝ) + 1) *
            ((((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * Real.log 2)) := by ring
      _ ≤ 795 * ((2 * Real.sqrt (r : ℝ)) * (2 * Real.log ((a : ℝ) + 2))) :=
          mul_le_mul_of_nonneg_left key (by norm_num)
      _ = 3180 * Real.sqrt (r : ℝ) * Real.log ((a : ℝ) + 2) := by ring
      _ ≤ (a : ℝ) * Real.log 2 := h
  have hreal : (((Nat.sqrt r : ℕ) : ℝ) + 1) * (((Nat.log 2 (a + 2) : ℕ) : ℝ) + 1) * 795
      ≤ (a : ℝ) := by
    exact le_of_mul_le_mul_right hfin hlog2
  exact_mod_cast hreal

end FixedRank.Capture
