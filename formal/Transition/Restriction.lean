import Capture.Eventual
import FixedRank.WideReduction

/-! Any sequence of failures in the thin branch eventually satisfies
the lower scale bound of the transition argument. The constant is
absolute. The threshold can depend on the fixed rank. -/
namespace FixedRank.Transition
open Sample Allocation Capture Filter
variable {d : ℕ}

def LargeSecond (x : Sample d) : Prop :=
  (x.a:ℝ) * Real.log 2 < 3180 * Real.sqrt (x.r:ℝ) * Real.log ((x.a:ℝ)+2)

theorem residual (d : ℕ) : ∃ N : ℕ, ∀ x : Sample d,
    x.Admissible → N ≤ x.a → ¬ x.Gain →
    x.belowTwo * (3 * (width d + 5)) ≤ x.a → LargeSecond x := by
  obtain ⟨N,hN⟩ := short_comparison d
  refine ⟨max N (3 * (width d * width d)),?_⟩
  intro x hx ha bad hv
  have hsh := hx.2.2.1
  have hab := hx.2.1
  have hg : ¬ coeff x.a x.b x.l ≤ coeff x.b x.a x.l :=
    fun h => bad ((compare_iff_increment hab.le x.l).mp h)
  have hu : 2 ≤ x.l 2 := by
    by_contra! h
    exact hg (le_of_eq (third_le_one hsh (by omega)))
  have hpos : 1 ≤ x.r := by
    have h12 : x.l 2 ≤ x.l 1 := hsh.1 (by
      change (1 : Fin (d+3)).val ≤ (2 : Fin (d+3)).val
      simp [Nat.mod_eq_of_lt (show 2 < d+3 by omega)])
    unfold r
    omega
  unfold LargeSecond
  apply lt_of_not_ge
  intro hs
  have hb := log_sep hpos hs
  have hr : x.r ≤ x.a^2 := by
    apply le_of_lt
    apply Nat.sqrt_lt'.mp
    have h₁ := Nat.le_mul_of_pos_right (x.r.sqrt+1)
      (show 0 < Nat.log 2 (x.a+2) + 1 by omega)
    omega
  exact hg (hN _ _ _ (le_of_max_le_left ha) hab hsh.1 hu hr
    (separation (le_of_max_le_right ha) hv hb))

theorem thin_failure (x : ℕ → Sample d)
    (hx : ∀ n, (x n).Admissible ∧ n ≤ (x n).a ∧ ¬ (x n).Gain)
    (hv : ∀ k n : ℕ, k * (d+1) ≤ n → k * (x n).belowTwo < (x n).a) :
    ∀ᶠ n in atTop, LargeSecond (x n) := by
  obtain ⟨N,hN⟩ := residual d
  let k := 3 * (width d + 5)
  filter_upwards [eventually_ge_atTop N, eventually_ge_atTop (k*(d+1))] with n hn hk
  apply hN _ (hx n).1 (hn.trans (hx n).2.1) (hx n).2.2
  rw [mul_comm]
  exact (hv k n hk).le

end FixedRank.Transition
