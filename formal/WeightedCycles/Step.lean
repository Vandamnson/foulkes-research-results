import Mathlib.Analysis.Complex.Basic
import TiltGain.Marks
import Cycles.Marks
import Mathlib.Tactic.Linarith
namespace FixedRank.WeightedCycles
open Finset Concentration Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
def err (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) (k : ℕ) :=
  cChar w k - z^k * (charSum r k : ℂ)
def markedErr (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) (k : ℕ) (v : ι) :=
  Cycles.marked w k v - z^k * (TiltGain.marked r k v : ℂ)
def totalErr (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) (k : ℕ) :=
  ∑ v, ‖markedErr r w z k v‖

theorem markedErr_succ (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) (k : ℕ) (v : ι) :
    markedErr r w z (k+1) v = w v * (err r w z k + markedErr r w z k v) +
      (w v - z * (r v : ℂ)) * z^k * ((charSum r k : ℂ) + (TiltGain.marked r k v : ℂ)) := by
  unfold markedErr err
  rw [Cycles.marked_succ, TiltGain.marked_succ, Complex.ofReal_mul, Complex.ofReal_add]
  ring

theorem sum_markedErr (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) (k : ℕ) :
    ∑ v, markedErr r w z k v = (k : ℂ) * err r w z k := by
  have h2 : (∑ v, (TiltGain.marked r k v : ℂ)) = (k : ℂ) * (charSum r k : ℂ) := by
    rw [← Complex.ofReal_sum, TiltGain.marked_sum, Complex.ofReal_mul,
      Complex.ofReal_natCast]
  unfold markedErr err
  rw [sum_sub_distrib, ← mul_sum, Cycles.marked_sum, h2]
  ring

theorem err_le {r : ι → ℝ} {w : ι → ℂ} {z : ℂ} {D : ℝ} (hr : ∀ v, 0 ≤ r v)
    (hw : ∀ v, ‖w v‖ ≤ 1) (hz : (∑ v, w v) = z * ((∑ v, r v : ℝ) : ℂ))
    (hd : ∀ v, ‖w v - z * (r v : ℂ)‖ ≤ D) (k : ℕ) :
    ((k:ℝ)+1) * ‖err r w z (k+1)‖ ≤
      (∑ v, r v) * ‖z‖ * ‖err r w z k‖ + totalErr r w z k +
        D * ‖z‖^k * k * charSum r k := by
  have hS : 0 ≤ ∑ v, r v := sum_nonneg fun v _ => hr v
  have hm : ∀ v, 0 ≤ TiltGain.marked r k v := fun v => TiltGain.marked_nonneg hr k v
  have hz0 : (∑ v, (w v - z * (r v : ℂ))) = 0 := by
    rw [sum_sub_distrib, ← mul_sum, ← Complex.ofReal_sum, hz, sub_self]
  have h1 : ∑ v, markedErr r w z (k+1) v = ((k:ℂ)+1) * err r w z (k+1) := by
    rw [sum_markedErr, Nat.cast_succ]
  have h3 : ∑ v, markedErr r w z (k+1) v =
      err r w z k * ∑ v, w v + ∑ v, w v * markedErr r w z k v +
        z^k * (charSum r k : ℂ) * ∑ v, (w v - z * (r v : ℂ)) +
          z^k * ∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ) := by
    rw [mul_sum, mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun v _ => ?_
    simp only [markedErr_succ]
    ring
  have key : ((k:ℂ)+1) * err r w z (k+1) =
      z * ((∑ v, r v : ℝ) : ℂ) * err r w z k + ∑ v, w v * markedErr r w z k v +
        z^k * ∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ) := by
    rw [← h1, h3, hz, hz0]
    ring
  have hk0 : (0:ℝ) ≤ (k:ℝ) + 1 := add_nonneg (Nat.cast_nonneg k) zero_le_one
  have hk : ‖((k:ℂ)+1)‖ = (k:ℝ)+1 := by
    have e1 : ((k:ℂ)+1) = (((k:ℝ)+1 : ℝ) : ℂ) := by
      rw [Complex.ofReal_add, Complex.ofReal_natCast, Complex.ofReal_one]
    rw [e1, Complex.norm_of_nonneg hk0]
  have hA : ‖z * ((∑ v, r v : ℝ) : ℂ) * err r w z k‖ =
      (∑ v, r v) * ‖z‖ * ‖err r w z k‖ := by
    rw [norm_mul, norm_mul, Complex.norm_of_nonneg hS]
    ring
  have hB : ‖∑ v, w v * markedErr r w z k v‖ ≤ totalErr r w z k := by
    unfold totalErr
    refine (norm_sum_le _ _).trans (sum_le_sum fun v _ => ?_)
    show ‖w v * markedErr r w z k v‖ ≤ ‖markedErr r w z k v‖
    rw [norm_mul]
    exact mul_le_of_le_one_left (norm_nonneg _) (hw v)
  have hX : ‖∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖ ≤
      D * ((k:ℝ) * charSum r k) := by
    rw [← TiltGain.marked_sum, mul_sum]
    refine (norm_sum_le _ _).trans (sum_le_sum fun v _ => ?_)
    show ‖(w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖ ≤ D * TiltGain.marked r k v
    rw [norm_mul, Complex.norm_of_nonneg (hm v)]
    exact mul_le_mul_of_nonneg_right (hd v) (hm v)
  have hC : ‖z^k * ∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖ ≤
      D * ‖z‖^k * k * charSum r k := by
    rw [norm_mul, norm_pow]
    calc ‖z‖^k * ‖∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖
        ≤ ‖z‖^k * (D * ((k:ℝ) * charSum r k)) :=
          mul_le_mul_of_nonneg_left hX (pow_nonneg (norm_nonneg _) _)
      _ = D * ‖z‖^k * k * charSum r k := by ring
  calc ((k:ℝ)+1) * ‖err r w z (k+1)‖ = ‖((k:ℂ)+1) * err r w z (k+1)‖ := by
        rw [norm_mul, hk]
    _ = ‖z * ((∑ v, r v : ℝ) : ℂ) * err r w z k + ∑ v, w v * markedErr r w z k v +
        z^k * ∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖ := by
        rw [key]
    _ ≤ ‖z * ((∑ v, r v : ℝ) : ℂ) * err r w z k‖ + ‖∑ v, w v * markedErr r w z k v‖ +
        ‖z^k * ∑ v, (w v - z * (r v : ℂ)) * (TiltGain.marked r k v : ℂ)‖ :=
        (norm_add_le _ _).trans (add_le_add (norm_add_le _ _) le_rfl)
    _ ≤ _ := add_le_add (add_le_add hA.le hB) hC

theorem total_le {r : ι → ℝ} {w : ι → ℂ} {z : ℂ} {D : ℝ} (hr : ∀ v, 0 ≤ r v)
    (hw : ∀ v, ‖w v‖ ≤ r v) (hr1 : ∀ v, r v ≤ 1)
    (hd : ∀ v, ‖w v - z * (r v : ℂ)‖ ≤ D * r v) (k : ℕ) :
    totalErr r w z (k+1) ≤ (∑ v, r v) * ‖err r w z k‖ + totalErr r w z k +
      D * ‖z‖^k * ((k:ℝ)+1) * charSum r (k+1) := by
  have hR : 0 ≤ charSum r k := TiltGain.char_nonneg hr k
  have hm : ∀ v, 0 ≤ TiltGain.marked r k v := fun v => TiltGain.marked_nonneg hr k v
  have hzk : 0 ≤ ‖z‖^k := pow_nonneg (norm_nonneg _) _
  have hv : ∀ v, ‖markedErr r w z (k+1) v‖ ≤
      r v * ‖err r w z k‖ + ‖markedErr r w z k v‖ +
        D * ‖z‖^k * TiltGain.marked r (k+1) v := by
    intro v
    have hRm : ‖((charSum r k : ℂ) + (TiltGain.marked r k v : ℂ))‖ =
        charSum r k + TiltGain.marked r k v := by
      rw [← Complex.ofReal_add, Complex.norm_of_nonneg (add_nonneg hR (hm v))]
    have h1 : ‖w v * (err r w z k + markedErr r w z k v)‖ ≤
        r v * ‖err r w z k‖ + ‖markedErr r w z k v‖ := by
      rw [norm_mul]
      calc ‖w v‖ * ‖err r w z k + markedErr r w z k v‖
          ≤ r v * (‖err r w z k‖ + ‖markedErr r w z k v‖) :=
            (mul_le_mul_of_nonneg_right (hw v) (norm_nonneg _)).trans
              (mul_le_mul_of_nonneg_left (norm_add_le _ _) (hr v))
        _ = r v * ‖err r w z k‖ + r v * ‖markedErr r w z k v‖ := by ring
        _ ≤ r v * ‖err r w z k‖ + ‖markedErr r w z k v‖ :=
            add_le_add le_rfl (mul_le_of_le_one_left (norm_nonneg _) (hr1 v))
    have h2 : ‖(w v - z * (r v : ℂ)) * z^k *
        ((charSum r k : ℂ) + (TiltGain.marked r k v : ℂ))‖ ≤
        D * ‖z‖^k * TiltGain.marked r (k+1) v := by
      rw [norm_mul, norm_mul, norm_pow, hRm, TiltGain.marked_succ]
      calc ‖w v - z * (r v : ℂ)‖ * ‖z‖^k * (charSum r k + TiltGain.marked r k v)
          ≤ D * r v * ‖z‖^k * (charSum r k + TiltGain.marked r k v) :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (hd v) hzk)
              (add_nonneg hR (hm v))
        _ = D * ‖z‖^k * (r v * (charSum r k + TiltGain.marked r k v)) := by ring
    rw [markedErr_succ]
    exact (norm_add_le _ _).trans (add_le_add h1 h2)
  unfold totalErr
  calc ∑ v, ‖markedErr r w z (k+1) v‖
      ≤ ∑ v, (r v * ‖err r w z k‖ + ‖markedErr r w z k v‖ +
          D * ‖z‖^k * TiltGain.marked r (k+1) v) := sum_le_sum fun v _ => hv v
    _ = (∑ v, r v) * ‖err r w z k‖ + ∑ v, ‖markedErr r w z k v‖ +
          D * ‖z‖^k * ((k:ℝ)+1) * charSum r (k+1) := by
        rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, TiltGain.marked_sum,
          Nat.cast_succ]
        ring

end
end FixedRank.WeightedCycles

