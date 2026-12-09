import FixedRank.SlotBase
import FixedRank.TailAlt

/-! Separate a compressed Weyl sum by the number of maximal-degree
slots. The stratum with no such slot recovers the preceding degree. -/

namespace FixedRank
variable {d : ℕ}

private theorem slot_shift (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2)))
    (s : Multiset (Shape d)) :
    Shift l σ s ↔ ∀ i, (s.sum i : ℤ) = tailArg (shifted (tail l)) σ i := by
  unfold Shift tailArg shifted tail
  exact forall_congr' fun i => by rw [Fin.val_succ]; omega

private def configSlots (a b : ℕ) (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) :
    Config a b l σ ≃
      Σ k : Fin (a+1), SlotFiber a b k.val (tailArg (shifted (tail l)) σ) := by
  let f : Config a b l σ → Fin (a+1) := fun x =>
    ⟨slotDegreeCount b x.val, Nat.lt_succ_of_le
      ((Multiset.countP_le_card _ _).trans x.property.1.1)⟩
  refine (Equiv.sigmaFiberEquiv f).symm.trans (Equiv.sigmaCongrRight fun k => ?_)
  exact {
    toFun := fun x => ⟨x.val.val, x.val.property.1, congrArg Fin.val x.property,
      (slot_shift l σ _).mp x.val.property.2⟩
    invFun := fun y => ⟨⟨y.val,y.property.1,(slot_shift l σ _).mpr y.property.2.2⟩,
      Fin.ext y.property.2.1⟩
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }

theorem coeff_by_slot_count (a b : ℕ) (l : Shape (d+1)) :
    coeff a b l = ∑ k : Fin (a+1), tailAlt (slotWeight a b k.val) (shifted (tail l)) := by
  unfold coeff tailAlt slotWeight
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr (configSlots a b l σ), Nat.card_sigma, Nat.cast_sum, Finset.mul_sum]

private def configNoMax (a b : ℕ) (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) :
    Config a b l σ ≃ SlotFiber a (b+1) 0 (tailArg (shifted (tail l)) σ) where
  toFun x := ⟨x.val,by
    refine ⟨⟨x.property.1.1,fun v hv => ?_⟩,?_,(slot_shift l σ _).mp x.property.2⟩
    · obtain ⟨hp,hb⟩ := x.property.1.2 v hv
      exact ⟨hp,Nat.le_succ_of_le hb⟩
    · unfold slotDegreeCount
      rw [Multiset.countP_eq_zero]
      intro v hv
      have hb := (x.property.1.2 v hv).2
      omega⟩
  invFun y := ⟨y.val,by
    refine ⟨⟨y.property.1.1,fun v hv => ?_⟩,(slot_shift l σ _).mpr y.property.2.2⟩
    obtain ⟨hp,hb⟩ := y.property.1.2 v hv
    have hn := y.property.2.1
    unfold slotDegreeCount at hn
    rw [Multiset.countP_eq_zero] at hn
    have hne := hn v hv
    exact ⟨hp,by omega⟩⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem coeff_zero_slot (a b : ℕ) (l : Shape (d+1)) :
    coeff a b l = tailAlt (slotWeight a (b+1) 0) (shifted (tail l)) := by
  unfold coeff tailAlt slotWeight
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr (configNoMax a b l σ)]

end FixedRank
