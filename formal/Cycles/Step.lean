import Cycles.Marks
import Cycles.Mean
import Cycles.Size
import Mathlib.Tactic.Linarith

/-! Mark one occurrence. Removing it leaves the old multiset, with
one ordinary choice and one further choice for every matching letter. -/
namespace FixedRank.Cycles
open Finset Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

def residual (w : ι → ℂ) (k : ℕ) (z : ℂ) : ℂ :=
  ∑ v, (w v - z) * marked w k v

theorem character_step (w : ι → ℂ) (k : ℕ) (z : ℂ) :
    ((k : ℂ)+1) * cChar w (k+1) =
      ((Fintype.card ι : ℂ) * single w + (k : ℂ) * z) * cChar w k + residual w k z := by
  have h := marked_sum w (k+1)
  simp only [Nat.cast_succ, marked_succ, mul_add, sum_add_distrib, ← sum_mul] at h
  rw [← h, residual, ← sum_single]
  simp only [sub_mul, sum_sub_distrib, ← mul_sum, marked_sum]
  ring

omit [Nonempty ι] in
theorem residual_le (w : ι → ℂ) (k : ℕ) (z : ℂ) {B D : ℝ} (hd : 0 ≤ D)
    (hw : ∀ v, ‖w v - z‖ ≤ D) (hb : ∀ v, ‖marked w k v‖ ≤ B) :
    ‖residual w k z‖ ≤ (Fintype.card ι : ℝ) * (D * B) := by
  unfold residual
  refine (norm_sum_le _ _).trans ?_
  have h (v : ι) : ‖(w v - z) * marked w k v‖ ≤ D * B := by
    rw [norm_mul]
    exact mul_le_mul (hw v) (hb v) (norm_nonneg _) hd
  simpa only [sum_const, card_univ, nsmul_eq_mul] using
    sum_le_sum (s := univ) (fun v _ => h v)

def err (w : ι → ℂ) (k : ℕ) : ℂ :=
  cChar w k - (volume ι k : ℂ) * single w ^ k

theorem err_step (w : ι → ℂ) (k : ℕ) :
    ((k : ℂ)+1) * err w (k+1) =
      ((Fintype.card ι : ℂ) + k) * single w * err w k + residual w k (single w) := by
  have h := congrArg (fun x : ℝ => (x : ℂ)) (volume_succ ι k)
  simp only [Complex.ofReal_add, Complex.ofReal_one, Complex.ofReal_mul, Complex.ofReal_natCast] at h
  rw [err, err, mul_sub, character_step w k (single w), ← mul_assoc, h, pow_succ]
  ring

end
end FixedRank.Cycles
