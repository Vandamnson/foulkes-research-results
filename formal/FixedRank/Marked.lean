import Mathlib.Data.Nat.Sqrt
import Mathlib.Combinatorics.Enumerative.Partition.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat

/-! Growth of the coefficients of ∏_{i≥2} (1-q^i)⁻¹.

Append two parts of prescribed sizes. For each distinct size j present
in the image there are j marks, so any partition of N carries at most N
marks. This replaces the use of Hardy–Ramanujan in §6 of
short-row-expansion.tex for bounding ratios of scalar coefficients.
-/

namespace FixedRank
open Finset
noncomputable section

/-- Partitions into integers at least two, including the empty partition at zero. -/
def noOnes (n : ℕ) : Finset n.Partition := Nat.Partition.restricted n (fun i => 2 ≤ i)

def noOnesCount (n : ℕ) : ℕ := (noOnes n).card

private theorem mem_noOnes {n : ℕ} {p : n.Partition} :
    p ∈ noOnes n ↔ ∀ i ∈ p.parts, 2 ≤ i := by
  simp only [noOnes, Nat.Partition.restricted, mem_filter, mem_univ, true_and]

private theorem distinct_mass (s : Multiset ℕ) : (∑ j ∈ s.toFinset, j) ≤ s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons a s ih =>
    rw [Multiset.toFinset_cons, Multiset.sum_cons]
    by_cases ha : a ∈ s.toFinset
    · rw [insert_eq_of_mem ha]
      exact ih.trans (Nat.le_add_left _ _)
    · rw [sum_insert ha]
      exact Nat.add_le_add_left ih _

/-- For each fixed j the old partition can be recovered by deleting
one j and one N-n-j, even when those parts coincide. -/
private theorem append_two {n N j : ℕ} (hj : 2 ≤ j) (hd : n + j + 2 ≤ N) :
    noOnesCount n ≤ ((noOnes N).filter (fun p => j ∈ p.parts)).card := by
  let t := N - n - j
  have ht : 2 ≤ t := by unfold t; omega
  let f : n.Partition → N.Partition := fun p => {
    parts := j ::ₘ t ::ₘ p.parts
    parts_pos := by
      intro i hi
      simp only [Multiset.mem_cons] at hi
      rcases hi with rfl | rfl | h
      · omega
      · omega
      · exact p.parts_pos h
    parts_sum := by rw [Multiset.sum_cons,Multiset.sum_cons,p.parts_sum]; unfold t; omega }
  apply Finset.card_le_card_of_injOn f
  · intro p hp
    apply mem_filter.mpr
    refine ⟨mem_noOnes.mpr ?_, Multiset.mem_cons_self _ _⟩
    intro i hi
    change i ∈ j ::ₘ t ::ₘ p.parts at hi
    simp only [Multiset.mem_cons] at hi
    rcases hi with rfl | rfl | h
    · exact hj
    · exact ht
    · exact mem_noOnes.mp hp i h
  · intro p _ q _ he
    have h := congrArg Nat.Partition.parts he
    change j ::ₘ t ::ₘ p.parts = j ::ₘ t ::ₘ q.parts at h
    rw [Multiset.cons_inj_right,Multiset.cons_inj_right] at h
    exact Nat.Partition.ext h

/-- We may mark each distinct size once, using as many marks as its size. -/
theorem marked_size_bound (N : ℕ) (S : Finset ℕ) :
    (∑ j ∈ S, j * ((noOnes N).filter (fun p => j ∈ p.parts)).card) ≤ N * noOnesCount N := by
  calc
    _ = ∑ p ∈ noOnes N, ∑ j ∈ S, if j ∈ p.parts then j else 0 := by
      rw [sum_comm]
      refine sum_congr rfl fun j _ => ?_
      rw [← sum_filter, sum_const, smul_eq_mul, mul_comm]
    _ ≤ ∑ _p ∈ noOnes N, N := by
      refine sum_le_sum fun p _ => ?_
      rw [← sum_filter]
      have hsub : S.filter (fun j => j ∈ p.parts) ⊆ p.parts.toFinset :=
        fun j hj => Multiset.mem_toFinset.mpr (mem_filter.mp hj).2
      exact (sum_le_sum_of_subset hsub).trans ((distinct_mass p.parts).trans_eq p.parts_sum)
    _ = _ := by rw [sum_const, smul_eq_mul, mul_comm, noOnesCount]

/-- A gain of two for any shift of at least 2K+1 degrees, including
when the old degree is zero. -/
theorem marked_doubling {K n N : ℕ} (hK : 2 ≤ K) (hd : 2*K+1 ≤ N-n)
    (hscale : 2*N ≤ K^2) : 2 * noOnesCount n ≤ noOnesCount N := by
  have hN : 0 < N := by omega
  apply Nat.le_of_mul_le_mul_left _ hN
  calc
    _ = (2*N) * noOnesCount n := by rw [← Nat.mul_assoc, Nat.mul_comm N 2]
    _ ≤ K^2 * noOnesCount n := Nat.mul_le_mul_right _ hscale
    _ = ∑ _j ∈ Ico K (2*K), K * noOnesCount n := by
      rw [sum_const,smul_eq_mul,Nat.card_Ico,show 2*K-K = K by omega,pow_two,Nat.mul_assoc]
    _ ≤ ∑ j ∈ Ico K (2*K), j * ((noOnes N).filter (fun p => j ∈ p.parts)).card := by
      refine sum_le_sum fun j hj => ?_
      obtain ⟨hj₁,hj₂⟩ := mem_Ico.mp hj
      exact Nat.mul_le_mul hj₁ (append_two (hK.trans hj₁) (by omega))
    _ ≤ _ := marked_size_bound N _

/-- Taking t = floor ((N-n)/(2K+1)) absorbs any remainder in one
of the shifts. We require a positive t to avoid the dip at degree one. -/
theorem marked_iterate {K n N t : ℕ} (hK : 2 ≤ K) (ht : 1 ≤ t)
    (hd : t*(2*K+1) ≤ N-n) (hscale : 2*N ≤ K^2) :
    2^t * noOnesCount n ≤ noOnesCount N := by
  induction t generalizing N with
  | zero => omega
  | succ t ih =>
    rw [Nat.succ_mul] at hd
    by_cases hz : t = 0
    · subst t
      rw [pow_one]
      exact marked_doubling hK (by omega) hscale
    let M := N - (2*K+1)
    have hmid : 2 * noOnesCount M ≤ noOnesCount N :=
      marked_doubling hK (by unfold M; omega) hscale
    have hprev := ih (N:=M) (by omega) (by unfold M; omega) (by unfold M; omega)
    rw [pow_succ', Nat.mul_assoc]
    exact (Nat.mul_le_mul_left 2 hprev).trans hmid

/-- Uniform geometric growth every 4 floor(sqrt r) + 5 degrees up to r. -/
theorem marked_geometric {n N r : ℕ} (hr : N ≤ r)
    (hd : 4 * r.sqrt + 5 ≤ N-n) :
    2^((N-n)/(4*r.sqrt+5)) * noOnesCount n ≤ noOnesCount N := by
  let J := 4 * r.sqrt + 5
  have hJ : 0 < J := by unfold J; omega
  apply marked_iterate (K:=2*(r.sqrt+1)) (by omega)
  · exact (Nat.le_div_iff_mul_le hJ).mpr (by rw [one_mul]; exact hd)
  · rw [show 2 * (2 * (r.sqrt + 1)) + 1 = 4 * r.sqrt + 5 by omega]
    exact Nat.div_mul_le_self _ _
  · rw [mul_pow]
    have hs : r < (r.sqrt+1)^2 := Nat.lt_succ_sqrt' r
    omega

end
end FixedRank
