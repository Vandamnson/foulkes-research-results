import FixedRank.SlotBase
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Mark one occurrence of a degree-b slot. A slot w of multiplicity t
admits exactly t marks, indexed by the integers m from 1 to t. A marked
configuration is recovered uniquely by adding m copies of w to a smaller
configuration. The remaining multiset may itself contain w. -/

namespace FixedRank
noncomputable section
open Finset
variable {d a b k m : ℕ} {w : Shape d} {y : Exponent d}

theorem slotDegreeCount_eq_sum (b : ℕ) (s : Multiset (Shape d)) :
    slotDegreeCount b s = ∑ w ∈ monomials d b, s.count w := by
  unfold slotDegreeCount
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih =>
    simp only [Multiset.countP_cons, Multiset.count_cons, sum_add_distrib, ih]
    simp [mem_monomials]

private theorem slotDegreeCount_replicate (hw : mass w = b) (m : ℕ) :
    slotDegreeCount b (Multiset.replicate m w) = m := by
  unfold slotDegreeCount
  have h : ∀ v ∈ Multiset.replicate m w, mass v = b := by
    intro v hv
    rw [Multiset.eq_of_mem_replicate hv,hw]
  exact (Multiset.countP_eq_card.mpr h).trans (Multiset.card_replicate _ _)

private abbrev slotConditions (a b k : ℕ) (y : Exponent d) (s : Multiset (Shape d)) : Prop :=
  Fits a b s ∧ slotDegreeCount b s = k ∧ ∀ i, (s.sum i : ℤ) = y i

private theorem add_copies_iff (hb : 0 < b) (hk : k ≤ a) (hm : m ≤ k)
    (hw : mass w = b) (s : Multiset (Shape d)) :
    slotConditions a b k y (Multiset.replicate m w + s) ↔
      slotConditions (a-m) b (k-m) (removeWeight y m w) s := by
  have hdeg : slotDegreeCount b (Multiset.replicate m w + s) = m + slotDegreeCount b s := by
    exact (Multiset.countP_add _ _ _).trans
      (congrArg (· + slotDegreeCount b s) (slotDegreeCount_replicate hw m))
  have hfit : Fits a b (Multiset.replicate m w + s) ↔ Fits (a-m) b s := by
    unfold Fits
    rw [Multiset.card_add,Multiset.card_replicate]
    constructor
    · rintro ⟨hc,hv⟩
      exact ⟨by omega,fun v h => hv v (Multiset.mem_add.mpr (.inr h))⟩
    · rintro ⟨hc,hv⟩
      refine ⟨by omega,fun v h => ?_⟩
      rcases Multiset.mem_add.mp h with h | h
      · rw [Multiset.eq_of_mem_replicate h,hw]
        exact ⟨hb,le_rfl⟩
      · exact hv v h
  unfold slotConditions
  rw [hfit,hdeg]
  refine and_congr Iff.rfl (and_congr (by omega) (forall_congr' fun i => ?_))
  simp only [Multiset.sum_add,Multiset.sum_replicate,Pi.add_apply,Pi.smul_apply,
    nsmul_eq_mul,Nat.cast_add,Nat.cast_mul,removeWeight]
  rw [eq_sub_iff_add_eq',Nat.cast_id]

/-- The m-th copy of w is present precisely on the image of this bijection. -/
def slotCopiesEquiv (hb : 0 < b) (hk : k ≤ a) (hm : m ≤ k) (hw : mass w = b) :
    SlotFiber (a-m) b (k-m) (removeWeight y m w) ≃
      {x : SlotFiber a b k y // m ≤ x.val.count w} := by
  let f : SlotFiber (a-m) b (k-m) (removeWeight y m w) →
      {x : SlotFiber a b k y // m ≤ x.val.count w} := fun x =>
    ⟨⟨Multiset.replicate m w + x.val, (add_copies_iff hb hk hm hw _).mpr x.property⟩,by
      change m ≤ (Multiset.replicate m w + x.val).count w
      rw [Multiset.count_add,Multiset.count_replicate_self]
      exact Nat.le_add_right _ _⟩
  apply Equiv.ofBijective f
  constructor
  · intro x x' h
    have he := congrArg (fun z => z.val.val) h
    exact Subtype.ext (Multiset.add_right_inj.mp he)
  · rintro ⟨⟨s,hs⟩,hw'⟩
    obtain ⟨t,rfl⟩ := Multiset.le_iff_exists_add.mp
      (Multiset.le_count_iff_replicate_le.mp (show m ≤ s.count w from hw'))
    exact ⟨⟨t, (add_copies_iff hb hk hm hw _).mp hs⟩,rfl⟩

private theorem occurrence_marks {t k : ℕ} (ht : t ≤ k) :
    (∑ m ∈ Icc 1 k, if m ≤ t then 1 else 0) = t := by
  have he : (Icc 1 k).filter (fun m => m ≤ t) = Icc 1 t := by
    ext m
    simp only [mem_filter,mem_Icc]
    omega
  rw [sum_boole,he,Nat.card_Icc]
  simp

private theorem marks_per_slotFiber (x : SlotFiber a b k y) :
    (∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b, if m ≤ x.val.count w then 1 else 0) = k := by
  have ht : (∑ w ∈ monomials d b, x.val.count w) = k :=
    (slotDegreeCount_eq_sum b x.val).symm.trans x.property.2.1
  rw [sum_comm]
  refine Eq.trans ?_ ht
  apply sum_congr rfl
  intro w hw
  apply occurrence_marks
  exact (single_le_sum (f := fun v => x.val.count v) (fun _ _ => Nat.zero_le _) hw).trans_eq ht

/-- Newton's counting recurrence, within a fixed weight and with an
independent bound on the total number of nonempty slots. -/
theorem slot_recurrence (a b k : ℕ) (y : Exponent d) (hb : 0 < b) (hk : k ≤ a) :
    k * slotWeight a b k y =
      ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b,
        slotWeight (a-m) b (k-m) (removeWeight y m w) := by
  classical
  let _ := Fintype.ofFinite (SlotFiber a b k y)
  calc
    _ = ∑ _x : SlotFiber a b k y, k := by
      rw [sum_const,card_univ,smul_eq_mul,mul_comm]
      unfold slotWeight
      rw [Nat.card_eq_fintype_card]
    _ = ∑ x : SlotFiber a b k y, ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b,
        if m ≤ x.val.count w then 1 else 0 :=
      sum_congr rfl fun x _ => (marks_per_slotFiber x).symm
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl fun m hm => ?_
      rw [sum_comm]
      refine sum_congr rfl fun w hw => ?_
      have e := slotCopiesEquiv (y:=y) hb hk (mem_Icc.mp hm).2 ((mem_monomials w).mp hw)
      unfold slotWeight
      rw [Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_subtype, sum_boole]
      simp

end
end FixedRank
