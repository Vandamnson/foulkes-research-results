import Decay.Scale
import Mathlib.Tactic.Linarith

/-! Explicit degree thresholds for a bounded outer-to-inner ratio.
A quadratic lower bound for the alphabet size suffices in every rank
at least three, including the borderline rank three case. -/
namespace FixedRank.Decay
open Concentration (Letters)
noncomputable section
variable {d g a A : ℕ}

def threshold (d A : ℕ) := (4 * (A * factor d) + 1) * (d+2)

def cost (d A : ℕ) : ℝ := 4 * ((A * factor d : ℕ) : ℝ)^2

theorem cost_nonneg (d A : ℕ) : 0 ≤ cost d A := by unfold cost; positivity

theorem ratio_bounds (hd : 1 ≤ d) (hg : threshold d A ≤ g) (ha : a ≤ A*g) :
    d+2 ≤ g ∧ 4 * (a:ℝ) ≤ (Fintype.card (Letters d g):ℝ) ∧
      4 * (a:ℝ)^2 ≤ cost d A * (Fintype.card (Letters d g):ℝ) := by
  have hw : 4 * (A * factor d) + 1 ≤ width d g :=
    (Nat.le_div_iff_mul_le (by omega : 0 < d+2)).mpr hg
  have hg' : d+2 ≤ g := by
    refine le_trans ?_ hg
    unfold threshold
    exact Nat.le_mul_of_pos_left _ (by omega)
  have hsize := letters_quadratic hd hg'
  have h : a ≤ (A * factor d) * width d g := by
    rw [Nat.mul_assoc]
    exact ha.trans (Nat.mul_le_mul_left A ((Nat.le_succ _).trans (width_cover hg')))
  have hb : 4 * a ≤ Fintype.card (Letters d g) := by
    refine le_trans ?_ hsize
    rw [sq]
    exact (Nat.mul_le_mul_left 4 h).trans (by
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (by omega))
  have hc : 4 * a^2 ≤ (4 * (A * factor d)^2) * Fintype.card (Letters d g) := by
    refine (Nat.mul_le_mul_left 4 (Nat.pow_le_pow_left h 2)).trans ?_
    rw [Nat.mul_pow, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ hsize
  refine ⟨hg', by exact_mod_cast hb, ?_⟩
  unfold cost
  exact_mod_cast hc

end
end FixedRank.Decay
