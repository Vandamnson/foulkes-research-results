import FixedRank.WeightMaps
import FixedRank.CasGap
import Mathlib.Order.Interval.Finset.Fin

/-! Evaluating the Casimir on a weight vector separates the scalar
contribution from the sum of lowering operators after raising operators. -/

namespace FixedRank.Radial.Action
open Finset
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]

/-- Each coordinate occurs positively once for every larger index and
negatively once for every smaller index. -/
private theorem weight_differences (u : Ix d → ℂ) :
    (∑ a, ∑ b, if a < b then u a - u b else 0) =
      ∑ a, ((d : ℂ) - 2 * (a.val : ℂ)) * u a := by
  have hdiff (a b : Ix d) : (if a < b then u a - u b else 0) =
      (if a < b then u a else 0) - (if a < b then u b else 0) := by
    by_cases h : a < b <;> simp [h]
  have hswap : (∑ a, ∑ b, if a < b then u b else 0) =
      ∑ b, ∑ a, if a < b then u b else 0 := sum_comm
  simp_rw [hdiff, sum_sub_distrib]
  rw [hswap, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  have hi : (univ.filter fun j => i < j) = Ioi i := by ext; simp
  have hj : (univ.filter fun j => j < i) = Iio i := by ext; simp
  have hle : i.val ≤ d := Nat.le_of_lt_succ i.isLt
  rw [← sum_filter, ← sum_filter, hi, hj, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul,
    Fin.card_Ioi, Fin.card_Iio, Nat.add_sub_cancel, Nat.cast_sub hle]
  ring

omit [Module ℂ V] in
private theorem diag_and_pairs (R : Ix d → Ix d → V) :
    (∑ i, ∑ j, R i j) = (∑ i, R i i) +
      ∑ i, ∑ j, if i < j then R i j + R j i else 0 := by
  have htri (i j : Ix d) : R i j = (if i = j then R i i else 0) +
      ((if i < j then R i j else 0) + (if j < i then R i j else 0)) := by
    rcases lt_trichotomy i j with h | rfl | h
    · simp [h,h.ne,h.not_gt]
    · simp
    · simp [h,h.ne',h.not_gt]
  have hswap : (∑ i, ∑ j, if j < i then R i j else 0) =
      ∑ j, ∑ i, if j < i then R i j else 0 := sum_comm
  have hdiag : (∑ i, ∑ j, if i = j then R i i else 0) = ∑ i, R i i := by simp
  calc
    _ = ∑ i, ∑ j, ((if i = j then R i i else 0) +
        ((if i < j then R i j else 0) + (if j < i then R i j else 0))) :=
      sum_congr rfl fun i _ => sum_congr rfl fun j _ => htri i j
    _ = _ := by
      simp only [sum_add_distrib]
      rw [hdiag,hswap,← sum_add_distrib]
      refine congrArg ((∑ i, R i i) + ·) (sum_congr rfl fun i _ => ?_)
      rw [← sum_add_distrib]
      refine sum_congr rfl fun j _ => ?_
      by_cases h : i < j <;> simp [h]

theorem C_apply (A : Action d V) (p : Exponent d) (v : A.weight p) :
    A.C (v : V) = (casInt p : ℂ) • (v : V) +
      (2:ℂ) • (∑ i : Ix d, ∑ j : Ix d, if i < j then A.E j i (A.E i j (v : V)) else 0) := by
  let R (i j : Ix d) := A.E i j (A.E j i (v : V))
  have hdiag : (∑ i, R i i) = (∑ i, (p i : ℂ)^2) • (v : V) := by
    rw [sum_smul]
    refine sum_congr rfl fun i _ => ?_
    unfold R
    rw [(A.mem_weight.mp v.property) i,map_smul,(A.mem_weight.mp v.property) i,smul_smul,sq]
  have hcomm (i j : Ix d) : R i j - R j i = ((p i : ℂ) - p j) • (v : V) := by
    unfold R
    rw [A.bracket_apply]
    simp only [ite_true,(A.mem_weight.mp v.property) i,(A.mem_weight.mp v.property) j,sub_smul]
  have hoff : (∑ i, ∑ j, if i < j then R i j + R j i else 0) =
      (∑ i : Ix d, ∑ j : Ix d, if i < j then (p i : ℂ) - p j else 0) • (v : V) +
        (2:ℂ) • (∑ i, ∑ j, if i < j then R j i else 0) := by
    rw [sum_smul,smul_sum,← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_smul,smul_sum,← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    by_cases h : i < j
    · simp only [h,↓reduceIte]
      rw [← hcomm,two_smul]
      abel
    · simp [h]
  simp only [C,LinearMap.sum_apply,Module.End.mul_apply]
  rw [diag_and_pairs R,hdiag,hoff,weight_differences (fun i => (p i : ℂ)),
    cas_cast,cas,sum_add_distrib,add_smul,add_assoc]

end FixedRank.Radial.Action
