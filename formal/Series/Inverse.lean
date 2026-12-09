import Series.Reciprocal
import Mathlib.Algebra.BigOperators.NatAntidiagonal

namespace FixedRank.Series

variable {R : Type*} [CommRing R]

theorem coeff_eq_reciprocal_sum (f g : PowerSeries R) (h : g * f = 1)
    (hf : PowerSeries.coeff 0 f = 1) (n : ℕ) :
    PowerSeries.coeff n g =
      ∑ c : Composition n, reciprocalTerm (fun k => PowerSeries.coeff k f) c := by
  have h0 : PowerSeries.coeff 0 g = 1 := by
    rw [PowerSeries.coeff_zero_eq_constantCoeff_apply] at hf ⊢
    have hc := congrArg PowerSeries.constantCoeff h
    rwa [map_mul, hf, mul_one, map_one] at hc
  have hr : ∀ m, PowerSeries.coeff (m + 1) g =
      ∑ i : Fin (m + 1), -PowerSeries.coeff (m + 1 - i.val) f * PowerSeries.coeff i.val g := by
    intro m
    have := congrArg (PowerSeries.coeff (m + 1)) h
    rw [PowerSeries.coeff_mul,
      Finset.Nat.sum_antidiagonal_eq_sum_range_succ
        (fun i j => PowerSeries.coeff i g * PowerSeries.coeff j f),
      Finset.sum_range_succ] at this
    simp only [Nat.sub_self, hf, mul_one, PowerSeries.coeff_one, ite_eq_right (Nat.succ_ne_zero m)] at this
    rw [Fin.sum_univ_eq_sum_range
      (fun i => -PowerSeries.coeff (m + 1 - i) f * PowerSeries.coeff i g)]
    simp only [neg_mul, Finset.sum_neg_distrib]
    have e : ∑ i ∈ Finset.range (m + 1), PowerSeries.coeff (m + 1 - i) f * PowerSeries.coeff i g =
        ∑ i ∈ Finset.range (m + 1), PowerSeries.coeff i g * PowerSeries.coeff (m + 1 - i) f :=
      Finset.sum_congr rfl fun i _ => mul_comm _ _
    rw [e]
    exact eq_neg_of_add_eq_zero_left ((add_comm _ _).trans this)
  exact reciprocal_formula (fun k => PowerSeries.coeff k f) (fun k => PowerSeries.coeff k g)
    h0 hr n

end FixedRank.Series

