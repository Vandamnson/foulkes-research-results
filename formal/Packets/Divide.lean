import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-! Partition a multiset of columns into bounded outer degrees.
Reserve a fixed number of columns at the distinguished height for
each outer slot. After removing the reserve, every packet except the
last can be filled from a single height because K is divisible by all
possible heights. The final packet absorbs all congruence remainders. -/
namespace FixedRank.Packets
open Finset
variable {n a b B K : ℕ}

private def boxes (D : Fin n → ℕ) := ∑ i : Fin n, (i.val+1) * D i

private def atHeight (m : Fin n) (z : ℕ) (i : Fin n) : ℕ := if i = m then z else 0

private theorem boxes_atHeight (m : Fin n) (z : ℕ) :
    boxes (atHeight m z) = (m.val+1)*z := by
  unfold boxes
  rw [sum_eq_single_of_mem m (mem_univ m)]
  · simp [atHeight]
  · intro i _ hi
    simp [atHeight,hi]

private theorem boxes_add (D E : Fin n → ℕ) :
    boxes (fun i => D i + E i) = boxes D + boxes E := by
  simp only [boxes, Nat.mul_add, sum_add_distrib]

private theorem remove (m : Fin n) (D : Fin n → ℕ) {z : ℕ} (hz : z ≤ D m) :
    ∃ E : Fin n → ℕ, (∀ i, atHeight m z i + E i = D i) ∧
      (m.val+1)*z + boxes E = boxes D := by
  let E := fun i => D i - atHeight m z i
  have he (i) : atHeight m z i + E i = D i := by
    apply Nat.add_sub_of_le
    by_cases hi : i = m
    · subst i
      simpa [atHeight] using hz
    · simp [atHeight, hi]
  refine ⟨E, he, ?_⟩
  rw [← boxes_atHeight, ← boxes_add, funext he]

private theorem large_height (m : Fin n) (D : Fin n → ℕ) (h : n*K ≤ b)
    (ht : boxes D = b*a) : ∃ i : Fin n, K*a ≤ (i.val+1) * D i := by
  by_contra hn
  have hlt : (∑ i : Fin n, (i.val+1) * D i) < ∑ _i : Fin n, K*a := by
    refine sum_lt_sum_of_nonempty ⟨m, mem_univ _⟩ fun i _ => ?_
    exact lt_of_not_ge fun hi => hn ⟨i,hi⟩
  rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul, ← Nat.mul_assoc] at hlt
  exact ((Nat.mul_le_mul_right a h).trans_eq ht.symm).not_gt hlt

private theorem free_packets (m : Fin n) (D : Fin n → ℕ)
    (hK : 0 < K) (hdiv : ∀ i : Fin n, i.val+1 ∣ K) (hb : K ≤ b)
    (ht : boxes D = b*a) :
    ∃ q : ℕ, 0 < q ∧ ∃ (k : Fin q → ℕ) (w : Fin q → Fin n → ℕ),
      (∑ j, k j) = b ∧ (∀ i, (∑ j, w j i) = D i) ∧
      ∀ j, K ≤ k j ∧ k j < (n+1)*K ∧ boxes (w j) = k j * a := by
  induction b using Nat.strong_induction_on generalizing D with
  | h b ih =>
    by_cases hsmall : b < (n+1)*K
    · refine ⟨1, by decide, fun _ => b, fun _ => D, ?_, ?_, fun _ => ⟨hb,hsmall,ht⟩⟩
      · simp
      · intro i
        simp
    have hbig : n*K + K ≤ b := by rw [← Nat.succ_mul]; exact le_of_not_gt hsmall
    have hn : 0 < n := (Nat.zero_le m.val).trans_lt m.isLt
    have hk : K ≤ n*K := Nat.le_mul_of_pos_left K hn
    obtain ⟨i,hi⟩ := large_height (a := a) (b := b) (K := K) m D (by omega) ht
    obtain ⟨t,ht'⟩ := hdiv i
    have hz : (i.val+1)*(t*a) = K*a := by rw [ht', Nat.mul_assoc]
    have hle : t*a ≤ D i := Nat.le_of_mul_le_mul_left (hz.trans_le hi) (Nat.succ_pos _)
    obtain ⟨E,hE,hsize⟩ := remove i D hle
    have hEt : boxes E = (b-K)*a := by
      rw [ht,hz] at hsize
      rw [Nat.sub_mul]
      omega
    obtain ⟨q,_,k,w,hk',hw,hpack⟩ := ih (b-K) (by omega) E (by omega) hEt
    refine ⟨q+1, Nat.succ_pos _, Fin.cons K k, Fin.cons (atHeight i (t*a)) w, ?_, ?_, ?_⟩
    · simp only [Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, hk']
      omega
    · intro j
      simp only [Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, hw, hE]
    · intro j
      cases j using Fin.cases with
      | zero =>
        simp only [Fin.cons_zero]
        exact ⟨le_rfl, by rw [Nat.succ_mul]; omega, (boxes_atHeight i (t*a)).trans hz⟩
      | succ j =>
        simpa only [Fin.cons_succ] using hpack j

theorem packets (m : Fin n) (D : Fin n → ℕ)
    (hK : 0 < K) (hdiv : ∀ i : Fin n, i.val+1 ∣ K) (hb : K ≤ b)
    (ht : (∑ i : Fin n, (i.val+1) * D i) = b*a) (hgap : b*B ≤ D m) :
    ∃ q : ℕ, 0 < q ∧ ∃ (k : Fin q → ℕ) (w : Fin q → Fin n → ℕ),
      (∑ j, k j) = b ∧ (∀ i, (∑ j, w j i) = D i) ∧
      ∀ j, K ≤ k j ∧ k j < (n+1)*K ∧
        (∑ i : Fin n, (i.val+1) * w j i) = k j * a ∧ k j * B ≤ w j m := by
  obtain ⟨E,hE,hsize⟩ := remove m D hgap
  change boxes D = b*a at ht
  rw [ht, Nat.mul_left_comm (m.val+1)] at hsize
  have hB : (m.val+1)*B ≤ a := by
    apply Nat.le_of_mul_le_mul_left _ (hK.trans_le hb)
    exact (Nat.le_add_right _ _).trans_eq hsize
  have hEt : boxes E = b*(a - (m.val+1)*B) := by
    rw [Nat.mul_sub]
    omega
  obtain ⟨q,hq,k,w,hk,hw,hpack⟩ := free_packets m E hK hdiv hb hEt
  refine ⟨q,hq,k,fun j i => atHeight m (k j * B) i + w j i,hk,?_,?_⟩
  · intro i
    rw [sum_add_distrib, hw, ← hE i]
    by_cases hi : i = m
    · subst i
      simp [atHeight, ← sum_mul, hk]
    · simp [atHeight,hi]
  · intro j
    refine ⟨(hpack j).1,(hpack j).2.1,?_,?_⟩
    · change boxes (fun i => atHeight m (k j * B) i + w j i) = k j * a
      rw [boxes_add, boxes_atHeight, (hpack j).2.2, Nat.mul_left_comm (m.val+1),
        ← Nat.mul_add, Nat.add_sub_of_le hB]
    · simp [atHeight]

end FixedRank.Packets
