import FixedRank.RadialBase
import Mathlib.Order.Interval.Finset.Fin

/-! Decompose the Casimir trace into a diagonal contribution and twice
the sum over the negative roots ordered by a chosen Weyl permutation. -/

namespace FixedRank.Radial
open Finset
variable {d : ℕ}

/-- Completing the square leaves a sum that depends only on the multiset
of the entries of the permutation. -/
private theorem cas_reindex (x : Exponent d) (σ : Perm d) :
    cas (point x 1) =
      ∑ i, ((point x σ i : ℂ)^2 + ((d : ℂ) - 2 * ((σ i).val : ℂ)) * point x σ i) := by
  let f (i : Ix d) := (d : ℂ) * i.val - (i.val : ℂ)^2
  have h (τ : Perm d) :
      (∑ i, ((point x τ i : ℂ)^2 + ((d : ℂ) - 2 * ((τ i).val : ℂ)) * point x τ i)) =
        (∑ i, ((x i : ℂ)^2 + (d : ℂ) * x i)) + ∑ i, f i := by
    rw [← Equiv.sum_comp τ f, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp only [point, f, Int.cast_add, Int.cast_natCast]
    ring
  exact (h 1).trans (h σ).symm

/-- Each coordinate occurs positively once for every larger index and
negatively once for every smaller index. -/
private theorem sum_ordered_differences (u : Ix d → ℂ) :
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

/-- Reindex both indices by σ and group the two directions of each pair. -/
private theorem pair_sum (R : Ix d → Ix d → ℂ) (σ : Perm d) :
    (∑ i, ∑ j, if i = j then 0 else R i j) =
      ∑ a, ∑ b, if a < b then R (σ.symm a) (σ.symm b) + R (σ.symm b) (σ.symm a)
        else 0 := by
  let S (a b : Ix d) := R (σ.symm a) (σ.symm b)
  have hre : (∑ i, ∑ j, if i = j then 0 else R i j) =
      ∑ a, ∑ b, if a = b then 0 else S a b := by
    symm
    apply Fintype.sum_equiv σ.symm
    intro a
    apply Fintype.sum_equiv σ.symm
    intro b
    simp only [S, Equiv.apply_eq_iff_eq]
  have hsplit (a b : Ix d) : (if a = b then 0 else S a b) =
      (if a < b then S a b else 0) + (if b < a then S a b else 0) := by
    rcases lt_trichotomy a b with h | rfl | h
    · simp [h,h.ne,h.not_gt]
    · simp
    · simp [h,h.ne',h.not_gt]
  have hswap : (∑ a, ∑ b, if b < a then S a b else 0) =
      ∑ b, ∑ a, if b < a then S a b else 0 := sum_comm
  rw [hre]
  simp_rw [hsplit, sum_add_distrib]
  rw [hswap, ← sum_add_distrib]
  refine sum_congr rfl fun a _ => ?_
  rw [← sum_add_distrib]
  refine sum_congr rfl fun b _ => ?_
  by_cases h : a < b <;> simp [h,S]

private theorem offdiag (t : Traces d) (x : Exponent d) (σ : Perm d) :
    (∑ i, ∑ j, if i = j then 0 else t.R (point x σ) i j) =
      2 * (∑ a : Ix d, ∑ b : Ix d, if a < b then term t x a b σ else 0) +
      (∑ i, ((d : ℂ) - 2 * ((σ i).val : ℂ)) * point x σ i) * t.T (point x σ) := by
  let u (a : Ix d) := (point x σ (σ.symm a) : ℂ)
  have hre : (∑ i, ((d : ℂ) - 2 * ((σ i).val : ℂ)) * point x σ i) =
      ∑ a, ((d : ℂ) - 2 * (a.val : ℂ)) * u a := by
    apply Fintype.sum_equiv σ
    intro i
    simp [u]
  rw [pair_sum _ σ, hre, ← sum_ordered_differences, mul_sum, sum_mul, ← sum_add_distrib]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_sum, sum_mul, ← sum_add_distrib]
  refine sum_congr rfl fun b _ => ?_
  by_cases h : a < b
  · simp only [h, ↓reduceIte, u, term]
    rw [← t.comm]
    ring
  · simp [h]

/-- The commutator identities alone give the scalar decomposition. The
cyclic trace law is needed only for subsequent cancellation. -/
theorem total_split (t : Traces d) (x : Exponent d) (σ : Perm d) :
    total t (point x σ) - cas (point x 1) * t.T (point x σ) =
      2 * ∑ a : Ix d, ∑ b : Ix d, if a < b then term t x a b σ else 0 := by
  unfold total
  rw [offdiag, cas_reindex x σ, sum_add_distrib]
  ring

end FixedRank.Radial
