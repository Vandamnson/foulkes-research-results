import Hooks.MultiPoly
import Hooks.PaletteWeight
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Polynomial.BigOperators

/-! A product of nested multiset polynomials over the distinct tags of a
multiset of slots. At `-1` it evaluates to a sign when every tag has third
coordinate `0`, or has third coordinate `1` and occurs once. Otherwise it
evaluates to zero. -/

namespace FixedRank.Hooks
open Polynomial

/-- Every tag has third coordinate `0`, or has third coordinate `1` and occurs once. -/
def Clean (s : Multiset (Slot 3)) : Prop :=
  ∀ v ∈ s, v 2 = 0 ∨ (v 2 = 1 ∧ s.count v = 1)

instance instDecidableClean (s : Multiset (Slot 3)) : Decidable (Clean s) :=
  inferInstanceAs (Decidable (∀ v ∈ s, v 2 = 0 ∨ (v 2 = 1 ∧ s.count v = 1)))

/-- The product over the distinct tags `t` of `multiNest (t 2) (count t)`. -/
noncomputable def profilePoly (s : Multiset (Slot 3)) : ℚ[X] :=
  ∏ t : ↥s.toFinset, multiNest (t.val 2) (s.count t.val)

theorem profilePoly_eq (s : Multiset (Slot 3)) :
    profilePoly s = ∏ t ∈ s.toFinset, multiNest (t 2) (s.count t) :=
  Finset.prod_coe_sort (s := s.toFinset) (f := fun t => multiNest (t 2) (s.count t))

theorem profilePoly_nat (s : Multiset (Slot 3)) (n : ℕ) :
    (profilePoly s).eval (n : ℚ) =
      (((∏ t : ↥s.toFinset,
          Nat.multichoose (Nat.multichoose n (t.val 2)) (s.count t.val)) : ℕ) : ℚ) := by
  rw [profilePoly, eval_prod, Nat.cast_prod]
  exact Finset.prod_congr rfl (fun t _ => multiNest_nat _ _ _)

theorem profilePoly_sum_two (s : Multiset (Slot 3)) :
    s.sum 2 = ∑ t ∈ s.toFinset, s.count t * t 2 := by
  rw [Finset.sum_multiset_count s, Finset.sum_apply]
  simp only [Pi.smul_apply, smul_eq_mul]

theorem profilePoly_neg (s : Multiset (Slot 3)) :
    (profilePoly s).eval (-1) = if Clean s then (-1 : ℚ) ^ (s.sum 2) else 0 := by
  rw [profilePoly_eq, eval_prod]
  by_cases hc : Clean s
  · rw [ite_eq_left hc, profilePoly_sum_two s, ← Finset.prod_pow_eq_pow_sum]
    refine Finset.prod_congr rfl (fun t ht => ?_)
    have hts : t ∈ s := Multiset.mem_toFinset.mp ht
    have hcount : s.count t ≠ 0 := Multiset.count_ne_zero.mpr hts
    rw [multiNest_neg_one]
    rcases hc t hts with h0 | ⟨h1, hc1⟩
    · rw [ite_eq_left (Or.inl h0 : t 2 = 0 ∨ s.count t = 0), h0, mul_zero, pow_zero]
    · have hn : ¬ (t 2 = 0 ∨ s.count t = 0) := by
        rintro (h | h) <;> omega
      rw [ite_eq_right hn, ite_eq_left (⟨h1, hc1⟩ : t 2 = 1 ∧ s.count t = 1), h1, hc1,
        mul_one, pow_one]
  · rw [ite_eq_right hc]
    obtain ⟨v, hv, hbad⟩ : ∃ v ∈ s, ¬ (v 2 = 0 ∨ (v 2 = 1 ∧ s.count v = 1)) := by
      by_contra hne
      apply hc
      intro v hv
      by_contra hb
      exact hne ⟨v, hv, hb⟩
    have hcount : s.count v ≠ 0 := Multiset.count_ne_zero.mpr hv
    apply Finset.prod_eq_zero (Multiset.mem_toFinset.mpr hv)
    have hn0 : ¬ (v 2 = 0 ∨ s.count v = 0) := fun h =>
      h.elim (fun h0 => hbad (Or.inl h0)) hcount
    have hn1 : ¬ (v 2 = 1 ∧ s.count v = 1) := fun h => hbad (Or.inr h)
    rw [multiNest_neg_one, ite_eq_right hn0, ite_eq_right hn1]

end FixedRank.Hooks

