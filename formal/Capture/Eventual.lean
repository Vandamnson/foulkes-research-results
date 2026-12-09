import Capture.Short
import Capture.LogBound
import Hooks.Finish
import FixedRank.Reduction
import Mathlib.Analysis.Asymptotics.Defs

/-! The short thin case of the ordinary comparison, in any fixed rank.
All shapes of depth at most one below the second row are allowed too. -/
namespace FixedRank.Capture
open Filter Asymptotics Allocation Sample
variable {d : ℕ}

theorem short_eventually (x : ℕ → Sample d) (ha : Tendsto (fun n => (x n).a) atTop atTop)
    (hx : ∀ᶠ n in atTop, (x n).a ≤ (x n).b ∧ IsShape (x n).a (x n).b (x n).l)
    (hv : (fun n => ((x n).belowTwo : ℝ)) =o[atTop] (fun n => ((x n).a : ℝ)))
    (hr : (fun n => Real.sqrt ((x n).r : ℝ) * Real.log (((x n).a : ℝ)+2))
      =o[atTop] (fun n => ((x n).a : ℝ))) :
    ∀ᶠ n in atTop, coeff (x n).a (x n).b (x n).l ≤ coeff (x n).b (x n).a (x n).l := by
  obtain ⟨N,hN⟩ := short_comparison d
  let D := 3 * (width d + 5)
  have hd : (0:ℝ) < D := Nat.cast_pos.mpr (by unfold D; omega)
  have hlog : (0:ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  filter_upwards [hx,ha.eventually (eventually_ge_atTop N),
    ha.eventually (eventually_ge_atTop (3 * (width d * width d))),
    hv.def (show (0:ℝ) < 1 / D by positivity),
    hr.def (show (0:ℝ) < Real.log 2 / 3180 by positivity)] with n hx' hn hfix hvar hs
  obtain ⟨hab,hl⟩ := hx'
  rcases hab.eq_or_lt with he | hab'
  · rw [he]
  by_cases h₂ : (x n).l 2 ≤ 1
  · exact le_of_eq (third_le_one hl h₂)
  have hpos : 1 ≤ (x n).r := by
    have h12 : (x n).l 2 ≤ (x n).l 1 := hl.1 (by
      change (1 : Fin (d+3)).val ≤ (2 : Fin (d+3)).val
      simp [Nat.mod_eq_of_lt (show 2 < d+3 by omega)])
    unfold r
    omega
  simp only [Real.norm_eq_abs] at hvar hs
  rw [abs_of_nonneg (Nat.cast_nonneg (x n).a : (0:ℝ) ≤ _)] at hs hvar
  rw [abs_of_nonneg (Nat.cast_nonneg (x n).belowTwo : (0:ℝ) ≤ _)] at hvar
  have hv' : (x n).belowTwo * D ≤ (x n).a := by
    rw [div_mul_eq_mul_div,one_mul] at hvar
    exact_mod_cast (le_div_iff₀ hd).mp hvar
  have hs' := (le_abs_self _).trans hs
  rw [div_mul_eq_mul_div] at hs'
  have hb := log_sep hpos (a:=(x n).a) (by
    have hle := (le_div_iff₀ (by norm_num : (0:ℝ) < 3180)).mp hs'
    linarith only [hle])
  have hr' : (x n).r ≤ (x n).a^2 := by
    apply le_of_lt
    apply Nat.sqrt_lt'.mp
    have h₁ := Nat.le_mul_of_pos_right ((x n).r.sqrt+1)
      (show 0 < Nat.log 2 ((x n).a+2) + 1 by omega)
    omega
  exact hN _ _ _ hn hab' hl.1 (by omega) hr' (separation hfix hv' hb)

theorem schur_short_eventually (x : ℕ → Sample d) (ha : Tendsto (fun n => (x n).a) atTop atTop)
    (hx : ∀ᶠ n in atTop, (x n).a ≤ (x n).b ∧ IsShape (x n).a (x n).b (x n).l)
    (hv : (fun n => ((x n).belowTwo : ℝ)) =o[atTop] (fun n => ((x n).a : ℝ)))
    (hr : (fun n => Real.sqrt ((x n).r : ℝ) * Real.log (((x n).a : ℝ)+2))
      =o[atTop] (fun n => ((x n).a : ℝ))) :
    ∀ᶠ n in atTop, ∀ (S T : Finset (Shape (d+2))) (c e : Shape (d+2) → ℤ),
      SchurExpansion (x n).a (x n).b S c → SchurExpansion (x n).b (x n).a T e →
      c (x n).l ≤ e (x n).l := by
  filter_upwards [hx,short_eventually x ha hx hv hr] with n hn h S T c e hc he
  have hl' : IsShape (x n).b (x n).a (x n).l :=
    ⟨hn.2.1, hn.2.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hn.2,← schur_extraction he hl']
  exact h

end FixedRank.Capture
