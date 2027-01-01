import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.NormNum

/-!
# The numerical reduction for the ordinary Foulkes comparison

The predicate P is supplied by the caller. No plethysm estimate is
postulated as an axiom. The last theorem takes the three comparisons
as explicit hypotheses for shapes of height at most a.
-/

namespace FoulkesReduction

open Finset
noncomputable section

abbrev Row := ℕ → ℕ

structure Shape (a b : ℕ) (r : Row) : Prop where
  descending : Antitone r
  padded : ∀ i, a ≤ i → r i = 0
  area : (∑ i ∈ range a, (r i : ℝ)) = (a : ℝ) * b

def excess (a b : ℕ) (r : Row) : ℝ :=
  ∑ i ∈ range a, max ((r i : ℝ) - b) 0

def spread (n : ℕ) (r : Row) : ℝ :=
  ∑ i ∈ range n, ∑ j ∈ range n, max ((r i : ℝ) - r j) 0

def numerator (a b : ℕ) (r : Row) : ℝ :=
  (∑ i ∈ range b, ((r i : ℝ) - a)^2) + spread b r

theorem ordered_pair_sum {r : Row} (h : Antitone r) (n : ℕ) :
    spread n r =
    ∑ i ∈ range n, ∑ j ∈ range n, if i < j then (r i : ℝ) - r j else 0 := by
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  by_cases hlt : i < j
  · rw [ite_eq_left hlt, max_eq_left (sub_nonneg.mpr (Nat.cast_le.mpr (h hlt.le)))]
  · rw [ite_eq_right hlt, max_eq_right (sub_nonpos.mpr (Nat.cast_le.mpr (h (le_of_not_gt hlt))))]

theorem average_le_top {a b : ℕ} {r : Row}
    (ha : 0 < a) (s : Shape a b r) : b ≤ r 0 := by
  have aux : (a : ℝ) * b ≤ (a : ℝ) * r 0 := by
    rw [← s.area]
    calc
      _ ≤ ∑ _i ∈ range a, (r 0 : ℝ) :=
        Finset.sum_le_sum (fun i _ => Nat.cast_le.mpr (s.descending (Nat.zero_le i)))
      _ = _ := by simp
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  exact Nat.cast_le.mp (le_of_mul_le_mul_left aux ha')

theorem spread_ge_excess {a b : ℕ} {r : Row} (s : Shape a b r) :
    (a : ℝ) * excess a b r ≤ spread a r := by
  unfold excess spread
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : 0 ≤ (r i : ℝ) - b
  · rw [max_eq_left hi]
    calc
      _ = ∑ j ∈ range a, ((r i : ℝ) - r j) := by
        rw [Finset.sum_sub_distrib, s.area]
        simp [mul_sub]
      _ ≤ _ := Finset.sum_le_sum fun j _ => le_max_left _ _
  · rw [max_eq_right (le_of_not_ge hi), mul_zero]
    exact Finset.sum_nonneg fun _ _ => le_max_right _ _

theorem pad_spread {a b : ℕ} {r : Row} (s : Shape a b r) (g : ℕ) :
    spread (a+g) r = spread a r + (g : ℝ) * a * b := by
  have hz (j : ℕ) : r (a+j) = 0 := s.padded _ (by omega)
  have hrow (i : ℕ) :
      (∑ j ∈ range (a+g), max ((r i : ℝ) - r j) 0) =
        (∑ j ∈ range a, max ((r i : ℝ) - r j) 0) + (g : ℝ) * r i := by
    rw [Finset.sum_range_add]
    simp [hz]
  have hey (i : ℕ) : max (-(r i : ℝ)) 0 = 0 :=
    max_eq_right (neg_nonpos.mpr (Nat.cast_nonneg _))
  unfold spread
  rw [Finset.sum_range_add]
  simp only [hrow, hz, Nat.cast_zero, zero_sub, hey, sum_const_zero, add_zero]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, s.area, mul_assoc]

theorem lower_bound {a b g : ℕ} {r : Row} (s : Shape a b r)
    (hb : b = a + g) :
    (a : ℝ) * excess a b r + (g : ℝ) * a * b ≤ numerator a b r := by
  have hs : spread b r = spread a r + (g : ℝ) * a * b :=
    (congrArg (fun n => spread n r) hb).trans (pad_spread s g)
  unfold numerator
  rw [hs]
  have hsq : (0 : ℝ) ≤ ∑ i ∈ range b, ((r i : ℝ) - a)^2 :=
    Finset.sum_nonneg fun _ _ => sq_nonneg _
  linarith only [spread_ge_excess s, hsq]

/-- A fixed constant works for both cutoffs in the rectangle input. -/
theorem rectangle_window {a b g : ℕ} {r : Row} {A : ℝ}
    (ha : 2 ≤ a) (hb : b = a+g) (s : Shape a b r)
    (hr : r 0 < 2*a) (hA : 0 < A)
    (hv : numerator a b r < A * Real.log b * ((b : ℝ)^2 - 1)) :
    (g : ℝ) ≤ 4*A*Real.log a ∧ excess a b r ≤ 8*A*a*Real.log a := by
  have hba : b ≤ 2*a := (average_le_top (by omega) s).trans hr.le
  have ha' : (2 : ℝ) ≤ a := by exact_mod_cast ha
  have ha0 : (0 : ℝ) < a := by linarith
  have hab : (a : ℝ) ≤ b := by exact_mod_cast (show a ≤ b by omega)
  have hb0 : (0 : ℝ) < b := ha0.trans_le hab
  have hba' : (b : ℝ) ≤ 2*a := by exact_mod_cast hba
  have la : 0 ≤ Real.log a := Real.log_nonneg (by linarith)
  have lb : 0 ≤ Real.log b := Real.log_nonneg (by linarith)
  have ll : Real.log b ≤ 2 * Real.log a := by
    have h := Real.log_le_log hb0 hba'
    rw [Real.log_mul (by norm_num) (ne_of_gt ha0)] at h
    linarith only [h, Real.log_le_log (by norm_num : (0 : ℝ) < 2) ha']
  have h : (a : ℝ)*excess a b r + (g : ℝ)*a*b < 4*A*Real.log a*a*b := by
    calc
      _ ≤ numerator a b r := lower_bound s hb
      _ < A * Real.log b * ((b : ℝ)^2-1) := hv
      _ ≤ A * Real.log b * ((b : ℝ)*b) :=
        mul_le_mul_of_nonneg_left (by nlinarith) (by positivity)
      _ ≤ A * (2*Real.log a) * (2*(a : ℝ)*b) := by
        apply mul_le_mul
        · exact mul_le_mul_of_nonneg_left ll hA.le
        · exact mul_le_mul_of_nonneg_right hba' hb0.le
        · positivity
        · positivity
      _ = _ := by ring
  have hE : 0 ≤ excess a b r := Finset.sum_nonneg fun _ _ => le_max_right _ _
  constructor
  · apply le_of_mul_le_mul_right _ (mul_pos ha0 hb0)
    linarith only [h, mul_nonneg ha0.le hE]
  · have hu := mul_le_mul_of_nonneg_left hba' (show 0 ≤ 4*A*Real.log a*a by positivity)
    apply le_of_mul_le_mul_left _ ha0
    have hz : (0 : ℝ) ≤ (g : ℝ)*a*b := by positivity
    linarith only [hu, h, hz]

/-- The numerical implication. The diagonal and heights above a are separate. -/
theorem uniform_comparison (P : ℕ → ℕ → Row → Prop)
    (wide : ∃ n : ℕ, ∀ a b r, n ≤ a → a < b → Shape a b r →
      2*a ≤ r 0 → P a b r)
    (variation : ∃ A : ℝ, 0 < A ∧ ∃ n : ℕ, ∀ a b r, n ≤ b → a < b →
      Shape a b r → r 0 < 2*a →
      A * Real.log b * ((b : ℝ)^2 - 1) ≤ numerator a b r → P a b r)
    (rectangle : ∀ C : ℝ, 0 < C → ∃ n : ℕ, ∀ a b g r, n ≤ a → b = a+g →
      Shape a b r → (g : ℝ) ≤ C * Real.log a →
      excess a b r ≤ C * a * Real.log a → P a b r) :
    ∃ n : ℕ, ∀ a b r, n ≤ a → a < b → Shape a b r → P a b r := by
  obtain ⟨n₁, h₁⟩ := wide
  obtain ⟨A, hA, n₂, h₂⟩ := variation
  obtain ⟨n₃, h₃⟩ := rectangle (8*A) (by positivity)
  refine ⟨max 2 (max n₁ (max n₂ n₃)), ?_⟩
  intro a b r hn hab s
  by_cases ht : 2*a ≤ r 0
  · exact h₁ _ _ _ (by omega) hab s ht
  have hr := lt_of_not_ge ht
  by_cases hv : A * Real.log b * ((b : ℝ)^2 - 1) ≤ numerator a b r
  · exact h₂ _ _ _ (by omega) hab s hr hv
  have hb : b = a+(b-a) := by omega
  obtain ⟨hg, he⟩ := rectangle_window (by omega) hb s hr hA (lt_of_not_ge hv)
  apply h₃ _ _ _ _ (by omega) hb s _ he
  have ha : (1 : ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
  exact hg.trans (mul_le_mul_of_nonneg_right (by linarith) (Real.log_nonneg ha))

end
end FoulkesReduction

#print axioms FoulkesReduction.ordered_pair_sum
#print axioms FoulkesReduction.rectangle_window
#print axioms FoulkesReduction.uniform_comparison
