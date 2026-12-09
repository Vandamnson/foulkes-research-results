import Tilt.Mode
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Insert one geometric series into a sequence of complete
homogeneous coefficients. The initial alphabet consists of one
letter of weight one, as in the two-letter line at exponent zero. -/
namespace FixedRank.SourceMode
noncomputable section

def insertWeight (x : ℝ) (f : ℕ → ℝ) : ℕ → ℝ
  | 0 => f 0
  | n+1 => f (n+1) + x * insertWeight x f n

def coeffs : List ℝ → ℕ → ℝ
  | [] => fun _ => 1
  | x :: xs => insertWeight x (coeffs xs)

def Good (xs : List ℝ) : Prop := ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1

def total (xs : List ℝ) := 1 + xs.sum

def LC (f : ℕ → ℝ) := ∀ n : ℕ, f n * f (n+2) ≤ f (n+1)^2

theorem insert_pos {x : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (hf : ∀ i, 0 < f i)
    (n : ℕ) : 0 < insertWeight x f n := by
  induction n with
  | zero => exact hf 0
  | succ n ih =>
    rw [insertWeight]
    exact add_pos_of_pos_of_nonneg (hf _) (mul_nonneg hx ih.le)

theorem coeffs_pos {xs : List ℝ} (hg : Good xs) (n : ℕ) : 0 < coeffs xs n := by
  induction xs generalizing n with
  | nil => exact zero_lt_one
  | cons x xs ih =>
    exact insert_pos (hg x (by simp)).1 (ih (fun y hy => hg y (by simp [hy]))) n

end
end FixedRank.SourceMode
