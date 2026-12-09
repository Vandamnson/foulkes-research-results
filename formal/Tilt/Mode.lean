import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.SuccPred
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A modal term controls a finite sum. The recurrence criterion only
requires monotonicity on the indices where the recurrence is used. -/
namespace FixedRank.Tilt
open Finset

theorem mode_bound {n a : ℕ} (w : ℕ → ℝ) (ha : a ≤ n)
    (hleft : ∀ i : ℕ, i < a → w i ≤ w (i+1))
    (hright : ∀ i : ℕ, a ≤ i → i < n → w (i+1) ≤ w i) :
    (∑ i ∈ range (n+1), w i) ≤ ((n:ℝ)+1)*w a := by
  have up : MonotoneOn w (Set.Iic a) := by
    apply monotoneOn_of_le_succ Set.ordConnected_Iic
    intro i _ _ hi
    exact hleft i hi
  have down : AntitoneOn w (Set.Icc a n) := by
    apply antitoneOn_of_succ_le Set.ordConnected_Icc
    intro i _ hi hs
    exact hright i hi.1 hs.2
  calc
    _ ≤ ∑ _i ∈ range (n+1), w a := by
      refine sum_le_sum fun i hi => ?_
      have hin : i ≤ n := Nat.le_of_lt_succ (mem_range.mp hi)
      rcases le_total i a with h | h
      · exact up (Set.mem_Iic.mpr h) (Set.mem_Iic.mpr le_rfl) h
      · exact down (Set.mem_Icc.mpr ⟨le_rfl, ha⟩) (Set.mem_Icc.mpr ⟨h, hin⟩) h
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]

theorem mode_bound_recurrence {n a : ℕ} (w A B : ℕ → ℝ) (ha : a ≤ n)
    (hw : ∀ i, i < n → 0 ≤ w i) (hb : ∀ i, i < n → 0 < B i)
    (hrec : ∀ i, i < n → w (i+1) * B i = w i * A i)
    (hA : AntitoneOn A (Set.Iio n)) (hB : MonotoneOn B (Set.Iio n))
    (heq : A (a-1) = B (a-1)) :
    (∑ i ∈ range (n+1), w i) ≤ ((n:ℝ)+1)*w a := by
  apply mode_bound w ha
  · intro i hi
    have hin := hi.trans_le ha
    have hi' := Set.mem_Iio.mpr hin
    have hj : a-1 ∈ Set.Iio n := Set.mem_Iio.mpr (by omega)
    have hij : i ≤ a-1 := by omega
    apply (mul_le_mul_iff_left₀ (hb i hin)).mp
    rw [hrec i hin]
    exact mul_le_mul_of_nonneg_left
      ((hB hi' hj hij).trans (heq.symm.le.trans (hA hi' hj hij))) (hw i hin)
  · intro i hi hin
    have hi' := Set.mem_Iio.mpr hin
    have hj : a-1 ∈ Set.Iio n := Set.mem_Iio.mpr (by omega)
    have hji : a-1 ≤ i := by omega
    apply (mul_le_mul_iff_left₀ (hb i hin)).mp
    rw [hrec i hin]
    exact mul_le_mul_of_nonneg_left
      ((hA hj hi' hji).trans (heq.le.trans (hB hj hi' hji))) (hw i hin)

end FixedRank.Tilt
