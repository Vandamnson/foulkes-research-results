import SourceMode.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Log concavity is preserved by inserting one geometric factor. -/
namespace FixedRank.SourceMode

theorem insertWeight_zero (x : ℝ) (f : ℕ → ℝ) :
    insertWeight x f 0 = f 0 := rfl

theorem insertWeight_succ (x : ℝ) (f : ℕ → ℝ) (n : ℕ) :
    insertWeight x f (n+1) = f (n+1) + x * insertWeight x f n := rfl

theorem insertWeight_succ_succ (x : ℝ) (f : ℕ → ℝ) (n : ℕ) :
    insertWeight x f (n+2) = f (n+2) + x * insertWeight x f (n+1) := rfl

/-- From the ratio inequality at `n`, derive the cross inequality at `n`. -/
theorem insert_cross_of_ratio {x : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (hf : ∀ i, 0 < f i)
    (hl : LC f) (n : ℕ)
    (h : insertWeight x f n * f (n+1) ≤ insertWeight x f (n+1) * f n) :
    insertWeight x f n * f (n+2) ≤ insertWeight x f (n+1) * f (n+1) := by
  have hHn : 0 < insertWeight x f n := insert_pos hx hf n
  have e1 : insertWeight x f n * (f n * f (n+2)) ≤ insertWeight x f n * f (n+1) ^ 2 :=
    mul_le_mul_of_nonneg_left (hl n) hHn.le
  have e2 : insertWeight x f n * f (n+1) * f (n+1) ≤
      insertWeight x f (n+1) * f n * f (n+1) :=
    mul_le_mul_of_nonneg_right h (hf (n+1)).le
  have h1 : f n * (insertWeight x f n * f (n+2)) ≤
      f n * (insertWeight x f (n+1) * f (n+1)) := by
    linarith only [e1, e2]
  exact (mul_le_mul_iff_right₀ (hf n)).mp h1

/-- Ratio inequality: `H n * f (n+1) ≤ H (n+1) * f n`. -/
theorem insert_ratio {x : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (hf : ∀ i, 0 < f i)
    (hl : LC f) (n : ℕ) :
    insertWeight x f n * f (n+1) ≤ insertWeight x f (n+1) * f n := by
  induction n with
  | zero =>
    show insertWeight x f 0 * f 1 ≤ insertWeight x f 1 * f 0
    have h1 : insertWeight x f 1 = f 1 + x * insertWeight x f 0 := rfl
    have h0 : insertWeight x f 0 = f 0 := rfl
    rw [h1, h0]
    have hp : 0 ≤ x * f 0 * f 0 := mul_nonneg (mul_nonneg hx (hf 0).le) (hf 0).le
    linarith only [hp]
  | succ n ih =>
    have hc := insert_cross_of_ratio hx hf hl n ih
    have hH : insertWeight x f (n+2) = f (n+2) + x * insertWeight x f (n+1) :=
      insertWeight_succ_succ x f n
    have hH1 : insertWeight x f (n+1) = f (n+1) + x * insertWeight x f n :=
      insertWeight_succ x f n
    show insertWeight x f (n+1) * f (n+2) ≤ insertWeight x f (n+2) * f (n+1)
    have hk : x * (insertWeight x f n * f (n+2)) ≤
        x * (insertWeight x f (n+1) * f (n+1)) :=
      mul_le_mul_of_nonneg_left hc hx
    have e : insertWeight x f (n+1) * f (n+2) =
        f (n+1) * f (n+2) + x * (insertWeight x f n * f (n+2)) := by
      linear_combination (f (n+2)) * hH1
    have e' : insertWeight x f (n+2) * f (n+1) =
        f (n+2) * f (n+1) + x * (insertWeight x f (n+1) * f (n+1)) := by
      linear_combination (f (n+1)) * hH
    linarith only [hk, e, e']

theorem insert_lc {x : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (hf : ∀ i, 0 < f i)
    (hl : LC f) : LC (insertWeight x f) := by
  intro n
  have hc := insert_cross_of_ratio hx hf hl n (insert_ratio hx hf hl n)
  have hH : insertWeight x f (n+2) = f (n+2) + x * insertWeight x f (n+1) :=
    insertWeight_succ_succ x f n
  have hH1 : insertWeight x f (n+1) = f (n+1) + x * insertWeight x f n :=
    insertWeight_succ x f n
  have e1 : insertWeight x f n * insertWeight x f (n+2) =
      insertWeight x f n * f (n+2) +
        x * (insertWeight x f n * insertWeight x f (n+1)) := by
    linear_combination (insertWeight x f n) * hH
  have e2 : insertWeight x f (n+1) ^ 2 =
      insertWeight x f (n+1) * f (n+1) +
        x * (insertWeight x f n * insertWeight x f (n+1)) := by
    linear_combination (insertWeight x f (n+1)) * hH1
  linarith only [e1, e2, hc]

theorem coeffs_lc {xs : List ℝ} (hg : Good xs) : LC (coeffs xs) := by
  induction xs with
  | nil =>
    intro n
    show (1 : ℝ) * 1 ≤ 1 ^ 2
    norm_num
  | cons x xs ih =>
    have hx : 0 ≤ x := (hg x (by simp)).1
    have hg' : Good xs := fun y hy => hg y (by simp [hy])
    show LC (insertWeight x (coeffs xs))
    exact insert_lc hx (coeffs_pos hg') (ih hg')

end FixedRank.SourceMode
