import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! The Gaussian recurrence in terms of geometric sums. The factors remain
positive at q = 1, where the factorial identity becomes the ordinary one. -/
namespace FixedRank.Tilt
open Finset
noncomputable section

def br (q : ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, q ^ i

def fac (q : ℝ) (n : ℕ) : ℝ := ∏ i ∈ range n, br q (i + 1)

theorem br_add (q : ℝ) (a b : ℕ) : br q (a + b) = br q a + q ^ a * br q b := by
  unfold br
  rw [sum_range_add, Finset.mul_sum]
  simp only [pow_add]

theorem br_mono {q : ℝ} (hq : 0 < q) : Monotone (br q) := by
  apply monotone_nat_of_le_succ
  intro n
  unfold br
  rw [sum_range_succ]
  exact le_add_of_nonneg_right (pow_nonneg hq.le n)

theorem br_pos {q : ℝ} (hq : 0 < q) {n : ℕ} (hn : 0 < n) : 0 < br q n := by
  calc
    0 < br q 1 := by simp [br]
    _ ≤ br q n := br_mono hq hn

theorem fac_zero (q : ℝ) : fac q 0 = 1 := by
  unfold fac
  rw [prod_range_zero]

theorem fac_succ (q : ℝ) (n : ℕ) : fac q (n + 1) = fac q n * br q (n + 1) := by
  unfold fac
  rw [prod_range_succ]

theorem fac_pos {q : ℝ} (hq : 0 < q) (n : ℕ) : 0 < fac q n := by
  induction n with
  | zero => rw [fac_zero]; exact zero_lt_one
  | succ n ih =>
    rw [fac_succ]
    exact mul_pos ih (br_pos hq (Nat.succ_pos n))

theorem gaussian_fac (q : ℝ) (G : ℕ → ℕ → ℝ) (h0 : ∀ a, G 0 a = 1)
    (h1 : ∀ b, G b 0 = 1)
    (hs : ∀ b a, G (b + 1) (a + 1) = G (b + 1) a + q ^ (a + 1) * G b (a + 1))
    (b a : ℕ) : G b a * fac q b * fac q a = fac q (b + a) := by
  induction b generalizing a with
  | zero =>
    rw [h0, fac_zero, zero_add, one_mul, one_mul]
  | succ b ihb =>
    induction a with
    | zero =>
      rw [h1, fac_zero, add_zero, one_mul, mul_one]
    | succ a iha =>
      rw [hs]
      calc
        (G (b + 1) a + q ^ (a + 1) * G b (a + 1)) * fac q (b + 1) * fac q (a + 1)
            = (G (b + 1) a * fac q (b + 1) * fac q a) * br q (a + 1)
              + q ^ (a + 1) * ((G b (a + 1) * fac q b * fac q (a + 1)) * br q (b + 1)) := by
                rw [fac_succ q b, fac_succ q a]
                ring
        _ = fac q (b + 1 + a) * (br q (a + 1) + q ^ (a + 1) * br q (b + 1)) := by
              rw [iha, ihb (a + 1), show b + (a + 1) = b + 1 + a by omega]
              ring
        _ = fac q (b + 1 + (a + 1)) := by
              rw [← br_add, show (a + 1) + (b + 1) = b + 1 + a + 1 by omega,
                ← fac_succ, Nat.add_assoc (b + 1) a 1]

theorem adjacent {q : ℝ} (hq : 0 < q) (G : ℕ → ℕ → ℝ) (h0 : ∀ a, G 0 a = 1)
    (h1 : ∀ b, G b 0 = 1)
    (hs : ∀ b a, G (b + 1) (a + 1) = G (b + 1) a + q ^ (a + 1) * G b (a + 1))
    (b a : ℕ) : G (b + 1) a * br q (b + 1) = G b (a + 1) * br q (a + 1) := by
  apply mul_right_cancel₀ (mul_pos (fac_pos hq b) (fac_pos hq a)).ne'
  calc
    G (b + 1) a * br q (b + 1) * (fac q b * fac q a)
        = G (b + 1) a * fac q (b + 1) * fac q a := by rw [fac_succ]; ring
    _ = fac q (b + 1 + a) := gaussian_fac q G h0 h1 hs _ _
    _ = fac q (b + (a + 1)) := by rw [show b + 1 + a = b + (a + 1) by omega]
    _ = G b (a + 1) * fac q b * fac q (a + 1) := (gaussian_fac q G h0 h1 hs _ _).symm
    _ = G b (a + 1) * br q (a + 1) * (fac q b * fac q a) := by rw [fac_succ]; ring

end
end FixedRank.Tilt
